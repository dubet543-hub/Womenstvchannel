# Website Audit — womenstvchannel.com

| | |
|---|---|
| Audit date | 2026-12-03 |
| Method | Read-only HTTP requests: HTML of every published page, theme CSS, WordPress REST API, sitemap, RSS, YouTube oEmbed and YouTube channel RSS. Nothing was written to the website. |
| Raw evidence | Regenerate with `python3 -I tools/audit/build_inventory.py` → `docs/data/content_inventory.json` |

**Legend.** ✅ **Verified**: read directly from a live source. ⛔ **Unavailable**: no public source exposes it. 🔶 **Inferred**: the auditor's interpretation. Do not treat it as fact.

---

## 1. Executive summary

1. ✅ The site is **WordPress** with the **Blocksy** theme and **Elementor**, hosted on **Hostinger** (LiteSpeed cache, Hostinger CDN).
2. ✅ The WordPress REST API is public, but **no video data is stored as WordPress content**. The website holds no posts, custom post types, taxonomies or custom fields for videos.
3. ✅ The website has **32 unique YouTube video IDs**. They are **hard-coded inside JavaScript** in two Elementor "HTML" widgets:
   - Homepage (page 565): a muted, looping hero video and four carousel rows.
   - "All Video" page (page 1609): a grid of 31 videos.
4. ✅ The **10 category pages** (Talk Show, Daily Drama, …) are **published but empty**. They have no body content and no videos, and no menu links to them.
5. ✅ The 10 blog posts and 4 blog categories (Guide, Health, Innovation, Blog) are **theme-demo Lorem Ipsum** placeholders from 2024. They are not real content.
6. ✅ The videos come from **two YouTube channels**: `@womenstvchannel8017` (31 videos) and `@WomensTvchannel-n1z` (1 video).
7. ✅ The website uses no YouTube playlists, live streams or Shorts.
8. ✅ The privacy policy and terms are **already written for a mobile app** called "Women's TV". They state no account, no personal data, Firebase Analytics and Crashlytics, and YouTube embedded players.
9. ⚠️ **Consequence for the app:** the website cannot serve as a structured content source as it stands. See [API_INTEGRATION.md](API_INTEGRATION.md) for the recommended fix.

---

## 2. Technology and CMS

| Item | Finding | Status |
|---|---|---|
| CMS | WordPress (REST discovery header `Link: </wp-json/>; rel="https://api.w.org/"`) | ✅ |
| Theme | Blocksy 2.1.44 with a `blocksy-child` child theme | ✅ |
| Page builder | Elementor 4.4.1 (frontend CSS), Elementor kit post 1474 | ✅ |
| Forms | Fluent Forms 6.2.17 (assets loaded; no form found on the Contact page) | ✅ |
| Other plugins (from REST namespaces) | LiteSpeed Cache, Hostinger Reach, Hostinger AI Assistant, Hostinger Easy Onboarding, Hostinger Tools, Hostinger Amplitude, Elementor AI, Elementor One, Elementor MCP Composer, WP Abilities / MCP adapter, `wc/v3` namespace (WooCommerce endpoints return 404, so the store is not active) | ✅ |
| Server | PHP 8.2.36, `server: hcdn`, `platform: hostinger`, `x-litespeed-cache: hit` | ✅ |
| Page caching | CDN and LiteSpeed. The homepage was served with `age: 504416` (about 5.8 days in cache). | ✅ |
| Timezone | `gmt_offset: 0`, `timezone_string` empty (site time = UTC) | ✅ |
| Site title / tagline | "Womenstvchannel" / empty | ✅ |
| Language | `<html lang="en-US">` | ✅ |

## 3. Public endpoints

| Endpoint | Status | Notes |
|---|---|---|
| `GET /wp-json/` | ✅ 200 | 21 namespaces |
| `GET /wp-json/wp/v2/pages` | ✅ 200 | 18 published pages (`X-WP-Total: 18`) |
| `GET /wp-json/wp/v2/pages/565` (Home) | ✅ 200 | `content.rendered` **includes the hero iframe and the carousel JavaScript** (video IDs can be parsed out of it) |
| `GET /wp-json/wp/v2/pages/1609` (All Video) | ✅ 200 | `content.rendered` **includes the `videoUrls` JavaScript array** |
| `GET /wp-json/wp/v2/posts` | ✅ 200 | 10 demo posts |
| `GET /wp-json/wp/v2/categories` | ✅ 200 | 5 post categories (demo) |
| `GET /wp-json/wp/v2/tags` | ✅ 200 | 0 |
| `GET /wp-json/wp/v2/media` | ✅ 200 | 68 items (2 brand logos; the rest are theme-demo assets) |
| `GET /wp-json/wp/v2/comments` | ✅ 200 | 0 |
| `GET /wp-json/wp/v2/menus`, `/menu-items` | 🔒 401 | Authentication required |
| `GET /wp-json/wp/v2/users` | 🔒 403 | Blocked (good) |
| `GET /wp-json/wp/v2/settings`, `/elementor/v1/globals`, `/fluentform/v1/forms`, `/mcp/...`, `/wp-abilities/v1/abilities` | 🔒 401 | Authentication required (good) |
| `GET /wp-json/oembed/1.0/embed?url=…` | ✅ 200 | WordPress oEmbed |
| `GET /feed/` | ✅ 200 | RSS of the demo posts only. It does not include video pages. |
| `GET /wp-sitemap.xml` | ✅ 200 | Sub-sitemaps for posts, pages, categories and users |
| `GET /robots.txt` | ✅ 200 | Disallows `/wp-admin/` and points to the sitemap |
| `GET /favicon.ico` | ⛔ 404 | No favicon. `site_icon` = 0. |
| Custom video API / JSON endpoint | ⛔ none | No custom post type, ACF, or video-plugin endpoint exists |

Response headers include `ETag` (`W/"…;gz"`) and `X-WP-Total`/`X-WP-TotalPages`. The app can use these for conditional requests and pagination.

## 4. Navigation structure

✅ **Header menu (desktop and off-canvas):** Home · Privacy Policy · Terms & Condition.
✅ **Header social icon:** Instagram → `https://www.instagram.com/women_stvchannel`.
✅ **Footer:** About Us blurb, phone, email, address, and "Copyright © 2026 - Created by Tushar Digital Solution". The footer contains no links.
✅ **Not in any menu:** All Video (reachable only through the homepage "See More" links), About Us, Contact, News, Categories, and the 10 category pages.

## 5. Page inventory (all 18 published pages)

| ID | Slug | Title | Content | Last modified (UTC) |
|---|---|---|---|---|
| 565 | `/` (home) | Home | Hero video plus 4 carousel rows (Elementor HTML widgets) | 2026-05-11 |
| 1609 | `all-video` | All Video | Grid of 31 videos (Elementor HTML widget) | 2026-02-10 |
| 1034 | `about-us` | About Us | Mission and contact text | 2026-02-10 |
| 1038 | `contact` | Contact | **Empty** body (header/footer only) | 2024-02-10 |
| 1604 | `privacy-policy-2` | Privacy Policy | App privacy policy, "Last updated: 17 April 2026" | 2026-04-17 |
| 1607 | `terms-condition` | Terms & Condition | App terms, "Last updated: 10 February 2026" | 2026-02-10 |
| 14 | `news` | News | Blog index of the demo posts | 2024-01-29 |
| 1539 | `categories` | Categories | **Empty** | 2025-10-07 |
| 1491 | `womens-tv-show` | Women's Tv Show | **Empty** | 2025-10-07 |
| 1494 | `fun-and-masti` | Fun and Masti | **Empty** | 2025-10-07 |
| 1497 | `inspiring-life` | Inspiring Life | **Empty** | 2025-10-07 |
| 1499 | `daily-drama` | Daily Drama | **Empty** | 2025-10-07 |
| 1501 | `blockbuster-of-india` | Blockbuster Of India | **Empty** | 2025-10-07 |
| 1503 | `talk-show` | Talk Show | **Empty** | 2025-10-07 |
| 1505 | `documentry` | Documentry *(sic)* | **Empty** | 2025-10-07 |
| 1507 | `education-for-all` | Education For All | **Empty** | 2025-10-07 |
| 1509 | `small-web-series` | Small Web Series | **Empty** | 2025-10-07 |
| 1511 | `short-stories` | Short Stories | **Empty** | 2025-10-07 |

## 6. Video content

The full list is in [CONTENT_INVENTORY.md](CONTENT_INVENTORY.md) and `docs/data/content_inventory.json`.

| Item | Finding | Status |
|---|---|---|
| Unique YouTube video IDs | **32** (31 on All Video; 1 more on the homepage only) | ✅ |
| Titles | 32/32 from YouTube oEmbed. The website fetches these live in the browser and does not store them. | ✅ |
| Thumbnails | 32/32 `hqdefault`/`sddefault`; 24/32 also have `maxresdefault` | ✅ |
| Publishing dates | 16/32 from channel RSS (the RSS returns only the latest 15 uploads per channel) | ✅ 16 / ⛔ 16 |
| Descriptions | 14/32 non-empty from RSS. The rest are empty or outside the RSS window. | ✅ partial |
| Duration | Not exposed by oEmbed or RSS. Needs YouTube Data API v3. | ⛔ |
| Embeddable | 32/32 return oEmbed HTTP 200 (YouTube returns 401 when embedding is disabled) | ✅ |
| Featured video | Homepage hero = `LucvPR9TwUc` ("SWAPNIL JOSHI"), muted looping autoplay | ✅ |
| Badges | Homepage rows give positions 1, 2 and 3 the hard-coded badges "NEW", "NEW SEASON" and "RECOMMENDED". These are positional, not editorial data. | ✅ |
| Playlist IDs used by the website | None | ✅ |
| Playlists on the channel | `PL0g15Jf2vnHMuOjzqDZZ3VBvgduSgNFMt` "Osho" (1 video, `9f3x_oyzcho`, **not on the website**) | ✅ |
| Live streams | None on the website | ✅ |
| Shorts | None on the website | ✅ |
| Series / episodes | No structured series data. 🔶 Titles suggest groupings, e.g. 6 "Tu Tithe Asaawe…" clips and 10 "Mrs. Nagpur 2018" clips. | 🔶 |
| Pagination / lazy loading | None server-side. All Video fetches oEmbed titles one by one in the browser. | ✅ |
| Content language | 🔶 Mostly Marathi/English event and celebrity interviews (Nagpur); 1 Hindi video (Devanagari title) | 🔶 |
| Content age | Dated videos: 2018 (10), 2019 (2), 2021 (3), 2026 (1) | ✅ |

## 7. Categories

| Source | Categories | Videos assigned |
|---|---|---|
| ✅ Category pages (published, empty) | Women's Tv Show, Fun and Masti, Inspiring Life, Daily Drama, Blockbuster Of India, Talk Show, Documentry, Education For All, Small Web Series, Short Stories | **0** |
| ✅ Homepage carousel rows (JavaScript) | "Ghar Ghar Mein Hai Kuch Khaas" (1), "20s Show" (6), "womens tv fun and masti" (0), "womens tv talk show" (0) | 7 |
| ✅ WordPress post categories (demo) | Blog, Guide, Health, Innovation, Uncategorized | 0 videos (demo posts only) |
| ✅ About Us copy | "entertainment, lifestyle, talk shows, short stories, and inspiring real-life journeys" | — |

25 of the 32 videos have **no category** anywhere on the site.

## 8. Branding (summary)

See [BRAND_GUIDELINES.md](BRAND_GUIDELINES.md). Logo: `wp-content/uploads/2025/10/womens_tv-removebg-preview.png` (640×390 PNG, orange cloud with a woman silhouette and "Women's TV" script). Theme palette: blue Blocksy palette (`#3a5da5` …). Logo palette: orange/amber (`#F48321`, `#FAA619`, `#C65827`). The two do not match.

## 9. Contact, About, legal, social

| Item | Value | Status |
|---|---|---|
| Phone | +91 8329026394 | ✅ (footer, About Us) |
| Email | sbeventmanagement81@gmail.com | ✅ (footer, About Us, Privacy, Terms) |
| Address | Block No 1, Nikita Apartment, Omkar Nagar (🔶 the city is not stated; videos suggest Nagpur) | ✅ / 🔶 |
| Contact person | Sandip Kamble | ✅ (About Us) |
| Mission | "To provide engaging, inspiring, and entertaining video content while supporting creators and voices that reflect real stories and real experiences." | ✅ |
| Privacy policy | https://womenstvchannel.com/privacy-policy-2/ (17 Apr 2026). See [SECURITY_AND_PRIVACY.md](SECURITY_AND_PRIVACY.md). | ✅ |
| Terms | https://womenstvchannel.com/terms-condition/ (10 Feb 2026). Governing law: India. | ✅ |
| App name in legal docs | "Women's TV" | ✅ |
| Instagram | https://www.instagram.com/women_stvchannel | ✅ |
| YouTube | https://www.youtube.com/@womenstvchannel8017 (`UC8ZbQ9zpqhOjYSzqBAIlFBw`), https://www.youtube.com/@WomensTvchannel-n1z (`UCLn0CjE28xvfpy_w0KCbLPQ`) | ✅ (from oEmbed `author_url`) |
| Facebook / X / others | None found | ✅ |
| Earlier Android app | A 2018 YouTube description links to `com.ionicframework.tvshow829688` on Google Play. That listing now returns 404. | ✅ |

## 10. How the current website plays video

- ✅ **Hero:** `<iframe src="https://www.youtube.com/embed/LucvPR9TwUc?autoplay=1&mute=1&loop=1&controls=0&disablekb=1&playsinline=1&enablejsapi=1">` with `pointer-events:none` (the CSS comment reads "Block direct clicks on YouTube") and a custom "Tap for sound" button that sends `postMessage` commands.
- ✅ **Cards:** thumbnail from `img.youtube.com/vi/<id>/hqdefault.jpg`, title from `youtube.com/oembed`, and a click that opens a popup `<iframe src="…/embed/<id>?autoplay=1&rel=0">`.
- ⚠️ **Policy concerns that the app must not copy:**
  - The hero puts a button over the player and disables user interaction. YouTube's Required Minimum Functionality forbids overlays in front of the player.
  - The "NEW" badge uses `#e50914`. 🔶 That is the signature colour of a well-known streaming brand, which conflicts with the "don't copy" rule.

## 11. Site hygiene observations (for the site owner; out of scope for the app)

- Demo Lorem Ipsum posts, the News page, demo media and demo team photos are still published and appear in the RSS feed and sitemap.
- The category pages are empty and appear in the sitemap. The "Documentry" slug is misspelled.
- There is no favicon or site icon.
- The author archive (`/author/<username>/`) appears in `wp-sitemap-users-1.xml` and reveals the WordPress login username. Consider disabling the users sitemap.
- Several AI/MCP plugin namespaces are installed. They currently require authentication, which is good. Keep them updated or remove any that are unused.
