# Development Roadmap

Each phase ends with a demo, updated docs, a `PROJECT_STATUS.md` entry, and **explicit approval before the next phase starts**.

| Phase | Name | Goal | Key deliverables | Exit criteria | Depends on |
|---|---|---|---|---|---|
| **01** | Discovery & architecture | Audit, inventory, architecture, environment | `docs/*`, `content_inventory.json`, `tools/audit` | This document set approved | — ✅ complete |
| **02** | Foundation & playback spike | Prove the riskiest piece (YouTube in WKWebView) and lay the project skeleton | Xcode project + `Packages/WTVKit` targets (empty features); Domain entities; `HTTPClient`; SwiftData container; `YouTubePlayerEngine` with Referer handling; minimal debug screen that plays catalog videos via the **interim WordPress bridge**; unit tests; CI-ready `xcodebuild test` script | All 8 playback acceptance criteria in VIDEO_PLAYBACK_ARCHITECTURE §6 pass on iPhone and iPad simulators and on one device | Owner: bundle ID and Apple team |
| **02b** *(parallel, website)* | Structured content source | Make WordPress hold the video data | "WTV Content" plugin (CPT `wtv_video`, taxonomy `wtv_category`, `/wtv/v1/catalog`, server-side Data API enrichment), tested on a **staging copy**; content entry of the 32 existing videos by the owner; Elementor widgets switched to the same data | Catalog endpoint live; website pages unchanged visually | Owner approvals in API_INTEGRATION §7 |
| **03** | Design system & home | Brand-true cinematic UI | Tokens, typography, components, hero, rails, light/dark, iPad sidebar, skeletons, error/empty states, accessibility baseline | Home renders the live catalog; VoiceOver and Dynamic Type audits pass | Logo master artwork + palette decision |
| **04** | Core experience | Browse, detail, search, library, player UX | Category browse + filters, detail page, search (with dictation), My List, Favourites, History, Continue Watching, resume, sharing, Firebase Analytics/Crashlytics with opt-out, privacy-policy update #1 | End-to-end flows covered by UI tests | Firebase project |
| **05** | Personalisation | Make it feel personal | Local profiles + avatars, on-device recommendations, Watch Again, Trending/Top 10, customisable/reorderable home, layout styles, preferred languages, series & auto-next | Recommendation unit tests; profile isolation tests | Catalog fields: series, language, popularity |
| **06** | Platform features | Deepen iOS integration | Widgets, App Intents/Siri, push notifications (FCM via WordPress), notification preferences, Face ID, restricted profiles, Shorts & Live presentation, Spotlight | Each feature behind a remote flag | Privacy-policy update #2; push setup |
| **07** | Hardening & release | Ship | Performance pass (Instruments), localization, privacy manifest/labels, App Store assets, TestFlight beta, crash-free ≥ 99.5% in beta, App Review | App approved | Legal review items |

## Risks to schedule

| Risk | Impact | Mitigation |
|---|---|---|
| Owner decisions (plugin, API key, categories, logo) are delayed | Phases 02b and 03 slip | Phase 02 is independent of them and uses the interim bridge |
| YouTube changes embed requirements again (as with error 153 in 2025) | Playback breaks | Engine isolated behind `PlaybackEngine`; UI test guards; remote kill-switch message via `app_config` |
| Thin catalog (32 mostly 2018–2021 videos; 25 uncategorised) | Weak "premium OTT" feel and App Review 4.2 risk | Content plan with the owner; categories and series metadata in 02b |
| 8 GB build machine | Slow builds | Modular package, limited previews, one simulator |
