#!/usr/bin/env python3
"""
WomensTVChannel — Phase 01 content inventory generator.

Rebuilds docs/data/content_inventory.json from LIVE public sources only:
  * WordPress REST API   https://womenstvchannel.com/wp-json/wp/v2/...
  * YouTube oEmbed       https://www.youtube.com/oembed            (keyless)
  * YouTube channel RSS  https://www.youtube.com/feeds/videos.xml  (keyless, latest 15 only)
  * Thumbnail HEAD checks on i.ytimg.com

It never scrapes YouTube HTML pages, never needs an API key, and never writes
to the website. Standard library only.

Usage (from the repository root):
    python3 -I tools/audit/build_inventory.py [--out docs/data/content_inventory.json]
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

SITE = "https://womenstvchannel.com"
WP = f"{SITE}/wp-json/wp/v2"
UA = "WomensTVChannel-Audit/1.0 (+phase-01 content inventory)"

# Channel IDs were resolved once during the Phase 01 audit (canonical URL of each
# channel handle). They are configuration constants, not scraped at runtime.
CHANNELS = {
    "UC8ZbQ9zpqhOjYSzqBAIlFBw": "https://www.youtube.com/@womenstvchannel8017",
    "UCLn0CjE28xvfpy_w0KCbLPQ": "https://www.youtube.com/@WomensTvchannel-n1z",
}
HOME_PAGE_ID = 565
ALL_VIDEO_PAGE_ID = 1609
CATEGORY_PAGE_SLUGS = [
    "womens-tv-show", "fun-and-masti", "inspiring-life", "daily-drama",
    "blockbuster-of-india", "talk-show", "documentry", "education-for-all",
    "small-web-series", "short-stories",
]
YT_ID = r"[A-Za-z0-9_-]{11}"
NS = {
    "a": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
    "media": "http://search.yahoo.com/mrss/",
}


def fetch(url: str, method: str = "GET") -> tuple[int, bytes, dict]:
    req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read() if method == "GET" else b"", dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, b"", dict(e.headers or {})


def get_json(url: str):
    status, body, headers = fetch(url)
    if status != 200:
        raise RuntimeError(f"{url} -> HTTP {status}")
    return json.loads(body), headers


def text(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def parse_home_widget(rendered: str) -> dict:
    """Parse the hand-written JS in the homepage Elementor HTML widgets."""
    out: dict = {"hero_video_id": None, "rows": []}
    hero = re.search(rf'id="ytPlayer"\s+src="https://www\.youtube\.com/embed/({YT_ID})', rendered)
    if hero:
        out["hero_video_id"] = hero.group(1)
    cats = re.search(r"const categories = \[(.*?)\];", rendered, re.S)
    ids = re.search(r"const videoIdsByCategory = \{(.*?)\};", rendered, re.S)
    if cats and ids:
        titles = [html.unescape(t) for t in re.findall(r'"([^"]+)"', cats.group(1))]
        body = ids.group(1)
        for title in titles:
            m = re.search(re.escape(json.dumps(title)[1:-1]) + r'"\s*:\s*\[(.*?)\]', html.unescape(body), re.S)
            row_ids = re.findall(rf'"({YT_ID})"', m.group(1)) if m else []
            out["rows"].append({"title": title, "video_ids": row_ids})
    return out


def parse_all_video_widget(rendered: str) -> list[str]:
    block = re.search(r"const videoUrls = \[(.*?)\];", rendered, re.S)
    if not block:
        return []
    return re.findall(rf"youtu\.be/({YT_ID})", block.group(1))


def channel_rss(channel_id: str) -> dict:
    status, body, _ = fetch(f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}")
    if status != 200:
        return {"status": status, "entries": {}}
    root = ET.fromstring(body)
    entries = {}
    for e in root.findall("a:entry", NS):
        vid = e.findtext("yt:videoId", namespaces=NS)
        stats = e.find("media:group/media:community/media:statistics", NS)
        entries[vid] = {
            "published_at": e.findtext("a:published", namespaces=NS),
            "updated_at": e.findtext("a:updated", namespaces=NS),
            "title": e.findtext("a:title", namespaces=NS),
            "description": (e.findtext("media:group/media:description", namespaces=NS) or "").strip() or None,
            "view_count_snapshot": int(stats.get("views")) if stats is not None and stats.get("views") else None,
        }
    return {"status": status, "title": root.findtext("a:title", namespaces=NS), "entries": entries}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="docs/data/content_inventory.json")
    args = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()

    index, _ = get_json(f"{SITE}/wp-json/")
    pages, _ = get_json(f"{WP}/pages?per_page=100&_fields=id,slug,link,title,modified_gmt,date_gmt,content")
    posts, _ = get_json(f"{WP}/posts?per_page=100&_fields=id,slug,link,title,date_gmt,categories")
    categories, _ = get_json(f"{WP}/categories?per_page=100&_fields=id,slug,name,count,link")
    by_id = {p["id"]: p for p in pages}

    home = parse_home_widget(by_id[HOME_PAGE_ID]["content"]["rendered"])
    all_video_ids = parse_all_video_widget(by_id[ALL_VIDEO_PAGE_ID]["content"]["rendered"])

    placements: dict[str, list] = {}
    def place(vid, entry):
        placements.setdefault(vid, []).append(entry)
    if home["hero_video_id"]:
        place(home["hero_video_id"], {"page": f"{SITE}/", "section": "Homepage hero (muted autoplay loop)", "position": 1})
    for row in home["rows"]:
        for i, vid in enumerate(row["video_ids"], 1):
            badge = {1: "NEW", 2: "NEW SEASON", 3: "RECOMMENDED"}.get(i)
            place(vid, {"page": f"{SITE}/", "section": f"Homepage row: {row['title']}", "position": i, "badge": badge})
    for i, vid in enumerate(all_video_ids, 1):
        place(vid, {"page": f"{SITE}/all-video/", "section": "All Video grid", "position": i})

    ordered_ids = list(dict.fromkeys(all_video_ids + [v for r in home["rows"] for v in r["video_ids"]] +
                                     ([home["hero_video_id"]] if home["hero_video_id"] else [])))

    rss = {cid: channel_rss(cid) for cid in CHANNELS}

    videos = []
    for vid in ordered_ids:
        q = urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}", safe="")
        status, body, _ = fetch(f"https://www.youtube.com/oembed?url={q}&format=json")
        oe = json.loads(body) if status == 200 else {}
        channel_id = next((cid for cid, url in CHANNELS.items() if url.lower() == (oe.get("author_url") or "").lower()), None)
        feed = rss.get(channel_id, {}).get("entries", {}).get(vid) if channel_id else None
        thumbs = {}
        for name in ["default", "mqdefault", "hqdefault", "sddefault", "maxresdefault"]:
            url = f"https://i.ytimg.com/vi/{vid}/{name}.jpg"
            s, _, _ = fetch(url, method="HEAD")
            thumbs[name] = {"url": url, "available": s == 200}
        videos.append({
            "youtube_id": vid,
            "watch_url": f"https://www.youtube.com/watch?v={vid}",
            "embed_url": f"https://www.youtube.com/embed/{vid}",
            "title": oe.get("title"),
            "title_source": "youtube_oembed" if oe else None,
            "oembed_status": status,
            "embeddable_per_oembed": status == 200,
            "channel": {"name": oe.get("author_name"), "url": oe.get("author_url"), "channel_id": channel_id},
            "thumbnails": thumbs,
            "published_at": feed["published_at"] if feed else None,
            "description": feed["description"] if feed else None,
            "view_count_snapshot": feed["view_count_snapshot"] if feed else None,
            "metadata_source": "youtube_channel_rss" if feed else None,
            "duration_seconds": None,
            "duration_note": "Not available without YouTube Data API v3 (videos.list contentDetails).",
            "website_category": None,
            "website_category_note": "Website assigns categories only via homepage row titles (see website_placements).",
            "website_placements": placements.get(vid, []),
        })

    inventory = {
        "schema_version": 1,
        "generated_at": now,
        "generator": "tools/audit/build_inventory.py",
        "status_legend": {
            "verified": "Read directly from a live public source during generation.",
            "unavailable": "Not exposed by any keyless public source; value is null.",
            "inferred": "Derived by the auditor; never used as production data.",
        },
        "site": {
            "url": SITE,
            "name": index.get("name"),
            "tagline": index.get("description") or None,
            "cms": "WordPress (REST API at /wp-json/)",
            "rest_namespaces": index.get("namespaces"),
            "site_logo_media_id": index.get("site_logo"),
            "site_icon_media_id": index.get("site_icon") or None,
        },
        "sources": {
            "home_page_rest": f"{WP}/pages/{HOME_PAGE_ID}",
            "all_video_page_rest": f"{WP}/pages/{ALL_VIDEO_PAGE_ID}",
            "channel_rss": {cid: f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}" for cid in CHANNELS},
            "oembed": "https://www.youtube.com/oembed?url=<watch-url>&format=json",
        },
        "youtube_channels": [
            {
                "channel_id": cid,
                "url": url,
                "uploads_playlist_id": "UU" + cid[2:],
                "rss_title": rss[cid].get("title"),
                "rss_status": rss[cid].get("status"),
                "rss_entry_count": len(rss[cid].get("entries", {})),
                "rss_note": "YouTube RSS returns only the 15 most recent uploads.",
                "rss_video_ids_not_on_website": [v for v in rss[cid].get("entries", {}) if v not in ordered_ids],
            }
            for cid, url in CHANNELS.items()
        ],
        "homepage": {
            "hero_video_id": home["hero_video_id"],
            "rows": home["rows"],
            "see_more_url": f"{SITE}/all-video/",
        },
        "website_category_pages": [
            {
                "slug": p["slug"], "title": text(p["title"]["rendered"]), "url": p["link"],
                "page_id": p["id"], "modified_gmt": p["modified_gmt"],
                "has_content": bool(text(p["content"]["rendered"])),
                "video_ids": re.findall(rf"(?:youtu\.be/|youtube\.com/(?:embed/|watch\?v=))({YT_ID})", p["content"]["rendered"]),
            }
            for p in pages if p["slug"] in CATEGORY_PAGE_SLUGS
        ],
        "wordpress_post_categories": [
            {**c, "note": "Attached only to theme-demo (Lorem Ipsum) blog posts; not video categories."} for c in categories
        ],
        "wordpress_posts": [
            {"id": p["id"], "slug": p["slug"], "title": text(p["title"]["rendered"]), "date_gmt": p["date_gmt"],
             "link": p["link"], "note": "Theme-demo placeholder content (Lorem Ipsum)."} for p in posts
        ],
        "pages": [
            {"id": p["id"], "slug": p["slug"], "title": text(p["title"]["rendered"]), "url": p["link"],
             "date_gmt": p["date_gmt"], "modified_gmt": p["modified_gmt"]} for p in pages
        ],
        "videos": videos,
        "totals": {
            "unique_videos_on_website": len(ordered_ids),
            "all_video_page_entries": len(all_video_ids),
            "homepage_row_entries": sum(len(r["video_ids"]) for r in home["rows"]),
            "videos_with_publish_date": sum(1 for v in videos if v["published_at"]),
            "videos_embeddable_per_oembed": sum(1 for v in videos if v["embeddable_per_oembed"]),
            "playlists_used_by_website": 0,
            "live_streams_on_website": 0,
            "shorts_on_website": 0,
        },
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(inventory, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps(inventory["totals"], indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
