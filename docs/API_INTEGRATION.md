# API Integration & Content Synchronisation

**Goal:** the website stays the **single source of truth**. When a video or category is added, edited or removed on the website, the iOS app reflects it automatically, with no duplicate uploads.

**Legend:** ✅ verified · ⛔ unavailable · 🔶 inferred / proposed

---

## 1. Evaluation of every candidate source

| # | Source | Available? | What it gives | Problems | Verdict |
|---|---|---|---|---|---|
| 1 | **WordPress REST API (as it exists)** | ✅ public, uncached (`cache-control: no-store`, ~160 ms origin) | Pages, posts, categories, media, `modified_gmt` per page | Videos are **not WordPress data**. They are JS arrays inside Elementor HTML widgets, so the app would have to regex hand-written JavaScript. Categories have no videos. | Usable only as a **temporary bridge** (§4) |
| 2 | **WordPress REST API with a structured video model** | ⛔ not yet (needs a small site plugin; owner approval) | Typed video entries, categories, ordering, featured flags, series | Requires a one-time website change in a later phase | ✅ **Recommended target** (§3) |
| 3 | Public JSON endpoints (custom) | ⛔ none exist | — | — | Delivered by option 2 |
| 4 | Website RSS (`/feed/`) | ✅ | Demo Lorem Ipsum posts only | Contains no videos | ❌ Reject |
| 5 | YouTube channel RSS (`/feeds/videos.xml?channel_id=`) | ✅ keyless | Latest **15** uploads per channel: title, published date, description, views | Undocumented (not part of YouTube API Services); 15-item cap; no categories; doesn't reflect website curation | ❌ Not a source of truth. At most a dev diagnostic. |
| 6 | **YouTube oEmbed** (`/oembed?url=`) | ✅ keyless | Title, channel name/URL, thumbnail, embed HTML. HTTP 401 means embedding is disabled; 404 means removed or private. | One request per video; no duration or dates | ✅ Fallback enrichment / availability probe |
| 7 | **YouTube Data API v3** | ✅ (needs a Google Cloud API key) | Authoritative metadata: duration, publishedAt, all thumbnails, `liveBroadcastContent`, `embeddable`, `privacyStatus`, `madeForKids`, `defaultAudioLanguage`, captions flag, playlists | Key management; 10,000 units/day default quota; 30-day data-refresh rules | ✅ **Recommended enrichment**, called **server-side from WordPress** (§3.3) |
| 8 | YouTube playlists as categories | ✅ technically | Playlist = category; managed in YouTube Studio | Moves curation **away from the website** (contradicts the source-of-truth requirement); the website uses no playlists today | 🔶 Alternative only if the owner prefers YouTube Studio (§5) |
| 9 | Structured metadata (JSON-LD, Open Graph) | ⛔ none on any page | — | — | ❌ |
| 10 | Public HTML scraping | ✅ technically | Same data as option 1, but with theme markup | The most fragile option; breaks on any Elementor or theme edit | ❌ Last resort only; **never scrape YouTube pages** (YouTube Developer Policies III.E.6) |

## 2. Why the website, as it stands, can't drive the app

- The 32 video IDs are typed by hand into two `<script>` blocks.
- Categories exist only as homepage row titles, and 2 of the 4 rows are empty. The 10 category pages are empty.
- Badges ("NEW", "NEW SEASON", "RECOMMENDED") are assigned by position (1st/2nd/3rd card), not by editorial data.
- There is no ordering, series, language, or featured flag apart from the single hard-coded hero.
- Every change today means editing JavaScript inside Elementor. A typo silently breaks the site, and it would break any app parser too.

## 3. Recommended architecture (target)

```
 ┌──────────────────────── WordPress (existing Hostinger site) ────────────────────────┐
 │  Editor adds a video once: pastes YouTube URL, ticks categories, sets "Featured".  │
 │                                                                                     │
 │  CPT  wtv_video  (show_in_rest)        Taxonomy wtv_category (show_in_rest)        │
 │   • youtube_id* • featured • order      • the 10 existing category names           │
 │   • badge • series / season / episode   • row order on home                        │
 │   • language • audience rating                                                     │
 │                                                                                     │
 │  WP-Cron (hourly): YouTube Data API v3  videos.list (≤50 IDs = 1 quota unit)       │
 │     key in wp-config.php — never in the app                                        │
 │     → caches duration, publishedAt, thumbnails, live status, embeddable, privacy   │
 │                                                                                     │
 │  GET /wp-json/wtv/v1/catalog   ← one denormalised JSON document, ETag + 304        │
 │  Elementor widgets render from the SAME data (website and app can't drift)         │
 └───────────────────────────────────────────┬─────────────────────────────────────────┘
                                             │ HTTPS, conditional GET
                                             ▼
 ┌──────────────────────────────────── iOS app ────────────────────────────────────────┐
 │  ContentSyncService → CatalogDTO → diff → SwiftData store → Repositories → UI      │
 │  Triggers: launch, foreground, pull-to-refresh, BGAppRefreshTask, (later) push     │
 └─────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.1 Why this is the right choice

- **Single source of truth:** WordPress admin. The website and the app read the same records, so nothing is uploaded twice.
- **Uses existing infrastructure.** It adds one small, versioned plugin to the existing site and no new server.
- **No API key in the app binary.** The YouTube Data API quota stays independent of the number of app users: about 24–48 units/day for hourly refreshes of fewer than 100 videos, against a 10,000 default.
- **Policy-compliant:**
  - Metadata is refreshed at least every 30 days (Developer Policies III.E.4).
  - Deleted or private videos are dropped automatically (`privacyStatus`, or `items` missing from `videos.list`).
- **Familiar editing:** the editor works in normal WordPress screens instead of editing JavaScript.

### 3.2 Catalog contract (draft v1; final shape agreed in Phase 02)

```jsonc
{
  "schema_version": 1,
  "generated_at": "2026-12-03T12:00:00Z",
  "app_config": { "min_supported_app_version": "1.0.0", "feature_flags": { "shorts": false, "live": false } },
  "categories": [ { "id": 12, "slug": "talk-show", "name": "Talk Show", "order": 3, "artwork_url": null } ],
  "rails": [ { "id": "featured", "type": "hero", "video_ids": ["…"] },
             { "id": "cat-talk-show", "type": "category", "category_id": 12, "title": "Talk Show" } ],
  "videos": [ {
      "id": 2101, "youtube_id": "LucvPR9TwUc", "kind": "video|short|live|episode",
      "title": "…", "description": "…", "duration_seconds": 312, "published_at": "…",
      "thumbnails": { "hq": "…", "maxres": "…" }, "category_ids": [12], "featured": true,
      "badge": "new|null", "series": null, "language": "mr", "audience": "general",
      "embeddable": true, "updated_at": "…" } ],
  "pages": { "privacy": "https://womenstvchannel.com/privacy-policy-2/", "terms": "…", "about": "…" }
}
```

**Rules:**
- The app uses `youtube_id` as the stable natural key.
- Unknown fields are ignored.
- The app refuses a `schema_version` major version it doesn't know and keeps the last good catalog.

### 3.3 Server-side details (for the plugin phase)

- **Caching and freshness**
  - The catalog endpoint sends `ETag`/`Last-Modified` and honours `If-None-Match`, so unchanged polls return 304 with no body.
  - LiteSpeed/CDN must not cache it longer than about 5 minutes. Today, REST responses are `no-store`.
- **Change triggers**
  - `save_post_wtv_video` and term edits bump the catalog revision.
  - Optional later phase: send an FCM topic push ("New video") from the same hook.
- **YouTube failures:** if the YouTube API fails, the endpoint serves the last good enrichment and never blocks publishing.
- **Security**
  - The endpoint is read-only and public.
  - It must not expose user data, drafts, or editor names.
  - The key in `wp-config.php` is restricted in Google Cloud to the YouTube Data API v3 and to the server's IP.

### 3.4 App sync algorithm

1. **Load the cache.** Read the persisted catalog (SwiftData) and render immediately (offline-first).
2. **Conditional request.** Send `GET /catalog` with `If-None-Match: <etag>`.
   - 304: mark the cache fresh and stop.
   - 200: decode on a background actor, validate, then **diff by `youtube_id`**:
     - New IDs are inserted (and can drive a "Recently added" rail).
     - Changed `updated_at` values are updated.
     - Missing IDs are **removed** from the catalog. The user's history, My List and progress keep the ID but hide it while it is unavailable.
3. **Transaction.** Commit in one transaction, then publish a `CatalogDidChange` event.
4. **Schedule.** Sync runs on launch, on return to foreground (throttled to once per 15 minutes), on pull-to-refresh, and via `BGAppRefreshTask` (best effort).
5. **Retry.** Failures retry with exponential backoff and jitter. The UI keeps showing the last good data with a non-blocking banner.
6. **Media.** Thumbnails go into a bounded disk cache. **Video media is never cached or downloaded** (Developer Policies III.E.1).

## 4. Interim bridge (works today, no website change)

For the Phase 02 playback spike and internal builds only, behind a feature flag:

1. Read `GET /wp-json/wp/v2/pages/565` and `/pages/1609`.
2. Parse `content.rendered` for these blocks:
   - `const videoUrls = [...]` (All Video)
   - `const categories = [...]` and `const videoIdsByCategory = {...}` (home rows)
   - the `id="ytPlayer"` iframe `src` (hero)
3. Add titles from YouTube oEmbed and thumbnails from `https://i.ytimg.com/vi/<id>/hqdefault.jpg`.
4. Use the page's `modified_gmt` as a cheap change detector (`?_fields=id,modified_gmt`).

`tools/audit/build_inventory.py` implements exactly this logic and proves it works (32/32 videos resolved on 2026-12-03).

**Limits:**
- No duration, no categories for 25 of the 32 videos, and dates for only 16.
- **The bridge breaks if anyone renames those JS variables.**
- It must not ship to the App Store as the only source.

## 5. Alternative: YouTube-managed curation (only if the owner prefers it)

- The owner creates one YouTube playlist per category.
- WordPress stores only `{category → playlist_id}`.
- The server-side cron expands the playlists via `playlistItems.list`.
- **Pros:** curation happens in YouTube Studio, and uploads appear automatically.
- **Cons:** the website stops being the place where curation happens, and the playlists are public.
- The rest of the architecture stays identical: the app still reads `/wtv/v1/catalog`.

## 6. Is a separate backend required?

**No.**

- WordPress already hosts content, legal pages and HTTPS, and can run the scheduled YouTube enrichment.
- A separate backend (Firebase Functions, Vapor, Supabase, …) would duplicate the CMS and add cost and attack surface without adding capability.
- **Revisit only if** one of these happens:
  - Cross-device accounts or sync are required. Consider CloudKit first, which needs no backend.
  - Server-side recommendations across users are required. These would also need privacy-policy changes.
  - Push volume or segmentation outgrows FCM topics sent from WordPress.

## 7. Decisions needed from the owner (blocking the target design)

1. Approve installing a small custom **"WTV Content" WordPress plugin**. It would be built in a later phase, tested on a staging copy first, and never edited directly on the live site.
2. Approve creating a **Google Cloud project and YouTube Data API key**, stored server-side only.
3. Confirm the final **category list**: the 10 existing pages, the 4 homepage rows, or a new set.
4. Confirm whether **channel B** (`@WomensTvchannel-n1z`) is official and should be included going forward.
