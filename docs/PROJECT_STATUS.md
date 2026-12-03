# Project Status

| | |
|---|---|
| Current phase | **01: Discovery & Architecture — COMPLETE** (2026-12-03) |
| Next phase | 02: Foundation & Playback Spike. **Not started; waiting for explicit approval.** |
| Code written | None (by design). The only code is the audit/inventory script. |

## Phase 01 completion checklist

- [x] Website audit: technology, CMS, endpoints, navigation, all 18 pages
- [x] REST API mapped; auth-protected routes identified
- [x] All video references extracted: **32 unique YouTube IDs**
- [x] Titles (32/32), thumbnails (32/32), dates (16/32), descriptions (14/32) verified; duration marked unavailable
- [x] Categories documented (10 empty category pages; 4 homepage rows, 2 of them populated)
- [x] Featured video, badges, live streams (none), Shorts (none), playlists (none used) documented
- [x] Two YouTube channels identified with channel IDs and uploads playlists
- [x] Logo located and measured; favicon confirmed missing; brand HEX palette extracted (logo and theme)
- [x] Typography identified (Playfair Display, Poppins, system stack)
- [x] Contact, About, Privacy, Terms and social links documented
- [x] Content sync options evaluated; recommendation made (WordPress catalog + server-side YouTube Data API)
- [x] YouTube IFrame in WKWebView requirements verified against official policy pages
- [x] Architecture designed (layers, modules, navigation, persistence, personalisation, testing, remote config, ADRs)
- [x] Backend necessity assessed: **not required**
- [x] Development environment verified
- [x] Isolated Git repository created with all required documents
- [x] Machine-readable inventory JSON created and reproducible
- [x] No UI implementation, no website changes, no credentials, no sample production data

## Blockers & open decisions (owner)

| # | Item | Blocks | Severity |
|---|---|---|---|
| 1 | **Video data is hard-coded in page JavaScript.** Approve a small WordPress plugin (CPT `wtv_video` + `/wtv/v1/catalog`), to be developed and tested on staging. | Production content sync (02b) | **High** |
| 2 | Approve a Google Cloud project and YouTube Data API key (server-side only) | Duration, dates, live status | High |
| 3 | Provide **master logo artwork** (vector, or PNG ≥1024 px with real white lettering) and a 1024×1024 app-icon master. Current PNG has transparent letters. | Phase 03 UI, app icon | High |
| 4 | Choose the brand palette direction (logo orange recommended vs website blue) | Phase 03 | Medium |
| 5 | Confirm the final category list and assign categories to the 25 uncategorised videos | Browse, rails | Medium |
| 6 | Confirm channel `@WomensTvchannel-n1z` is official | Catalog scope | Medium |
| 7 | Confirm the App Store name ("WomensTVChannel" vs "Women's TV"), bundle ID and Apple Developer team | Phase 02 device testing | Medium |
| 8 | Confirm minimum iOS version (proposed 18.0) | Phase 02 project setup | Low |
| 9 | Legal review: YouTube ToS clause in the Terms; DPDP wording; future push, speech and kids features | Before TestFlight | Medium |
| 10 | Optional: install the iOS 27.2 and iOS 18.x simulator runtimes | Testing breadth | Low |

## Log

| Date | Entry |
|---|---|
| 2026-12-03 | Phase 01 executed: audit, inventory (32 videos), brand extraction, architecture, environment verification, 12 docs + JSON staged on `main` (initial commit pending: no git identity configured on this Mac). |
