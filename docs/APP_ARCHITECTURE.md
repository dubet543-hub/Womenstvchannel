# Application Architecture

**Status:** Proposed (Phase 01). No code yet. Decisions are recorded as ADRs in §14.

## 1. Principles

1. **Native first.**
   - Use SwiftUI, Swift Concurrency, SwiftData, WidgetKit, App Intents, LocalAuthentication, Network.framework and BackgroundTasks.
   - The only third-party SDK is **Firebase Analytics + Crashlytics**, which the existing privacy policy already discloses.
2. **The website is the source of truth.** The app holds no hard-coded content. All catalog data arrives at runtime (see [API_INTEGRATION.md](API_INTEGRATION.md)).
3. **Offline-first reads.** The last good catalog is always renderable. Video itself is never cached (YouTube policy).
4. **Clean layering with one-way dependencies.** Domain has zero framework imports beyond Foundation.
5. **Swift 6 strict concurrency.** UI state is `@MainActor`, sync and persistence run in actors, and everything crossing a boundary is `Sendable`.
6. **Account-free and private by default.** All personalisation is on-device and per local profile.
7. **Accessible and adaptive from day one.** Support Dynamic Type, VoiceOver, Reduce Motion, iPad size classes and keyboard support.

## 2. Platform targets

| Item | Decision |
|---|---|
| Platforms | iOS + iPadOS (Universal app). Mac Catalyst / "Designed for iPad on Mac" **disabled**. |
| Minimum OS | **iOS 18.0** (ADR-002) |
| Language | Swift 6 language mode, strict concurrency complete |
| UI | SwiftUI. UIKit only where required (`WKWebView` wrapper, orientation requests). |
| Build | Xcode 27.2 / iOS 27.2 SDK (installed) |
| Project format | One `.xcodeproj` (app + extensions) and one local Swift package `Packages/WTVKit` with multiple library targets (ADR-003) |
| Bundle ID | 🔶 Proposed `com.womenstvchannel.ios`. **The owner must confirm** the Apple Developer team. |

## 3. Layered module map

```
┌──────────────────────────── App target: WomensTVChannel ────────────────────────────┐
│ Composition root · AppEnvironment (DI) · Scenes · Deep links · BG tasks · Firebase │
└───────┬───────────────────────────────────────────────────────────────┬────────────┘
        │                                                               │
┌───────▼─────────── Presentation (Packages/WTVKit) ──────────┐  ┌──────▼──────────────┐
│ FeatureHome  FeatureBrowse  FeatureSearch  FeatureDetail    │  │ Extensions          │
│ FeaturePlayer FeatureLibrary FeatureProfiles FeatureSettings│  │  WTVWidgets         │
│ (Views + @Observable ViewModels + Routes)                   │  │  (App Intents live  │
└───────┬───────────────────────┬─────────────────────────────┘  │   in the app target)│
        │                       │                                └──────┬──────────────┘
┌───────▼───────┐   ┌───────────▼───────────┐                           │
│ WTVDesignSystem│   │ WTVPersonalization    │  (recommendations, layout,│
│ tokens, type,  │   │  preferences, parental)│   profile prefs)          │
│ components,    │   └───────────┬───────────┘                           │
│ motion, haptics│               │                                       │
└───────┬───────┘   ┌───────────▼──────────────────────────────────────▼─────┐
        │           │ WTVDomain  — entities, repository & engine protocols,  │
        └──────────►│              use cases, errors. Pure Swift.            │
                    └───────────▲────────────────────────▲──────────────────┘
                                │ implements              │ implements
                    ┌───────────┴───────────┐  ┌──────────┴──────────┐
                    │ WTVData               │  │ WTVPlayer            │
                    │  DTOs, mappers,       │  │  YouTubePlayerEngine │
                    │  repositories,        │  │  (WKWebView bridge)  │
                    │  ContentSyncService   │  └──────────────────────┘
                    └───────┬─────────┬─────┘
             ┌──────────────▼──┐  ┌───▼──────────────┐  ┌────────────────────┐
             │ WTVNetworking   │  │ WTVPersistence   │  │ WTVAnalytics       │
             │ HTTPClient,     │  │ SwiftData models,│  │ protocol + Firebase│
             │ ETag, retry,    │  │ App Group store, │  │ adapter (app only) │
             │ reachability    │  │ migrations       │  └────────────────────┘
             └─────────────────┘  └──────────────────┘
```

**Dependency rules (enforced by package target dependencies):**
- Features depend on Domain, DesignSystem and Personalization.
- Features never import Data, Networking, Persistence or Player implementations.
- Implementations are injected at the composition root.

## 4. Presentation layer

- **Pattern:** MVVM with `@Observable` view models (`@MainActor`) that call Domain use cases. Views are thin and previewable with in-memory fakes.
- **State:** each screen exposes `LoadState<T>` (`idle / loading / loaded / empty / failed(AppError)`) and renders standard empty and error components from the DesignSystem.
- **DI:** `AppEnvironment` is a struct of protocol-typed dependencies, injected through a custom `EnvironmentValues` key. Previews and tests use `.preview` and `.test` variants.

## 5. Navigation

| Concern | Design |
|---|---|
| Top level | `TabView` with the iOS 18 `Tab` API and `.tabViewStyle(.sidebarAdaptable)`. Tabs: **Home · Browse · Search · My Stuff**. Profile avatar in the toolbar. |
| iPhone | Tab bar + `NavigationStack` per tab |
| iPad | Adaptive sidebar. Detail screens use wider multi-column layouts; the player gets a two-pane "Up Next" layout in landscape. |
| Routing | One `Router` per tab holding `NavigationPath`, with a typed `enum Route: Hashable { video(id), category(slug), series(id), profileEditor, … }` |
| Player presentation | `fullScreenCover`, reusing a single `WKWebView` across inline and full-screen modes |
| Deep links | `wtv://video/<youtubeId>`, `wtv://category/<slug>`. Later: Universal Links for `https://womenstvchannel.com/...`, which needs `apple-app-site-association` on the website (a website change, later phase). |
| Entry points | Widgets, App Intents / Siri, notifications, Spotlight (`CSSearchableItem` for videos) |

## 6. Domain layer

**Entities (value types, `Sendable`):**

| Group | Entities |
|---|---|
| Catalog | `Video`, `VideoKind` (video/short/live/episode), `Category`, `Rail`, `Series`, `Season`, `Episode`, `Thumbnail` |
| Profiles & preferences | `Profile`, `Avatar`, `ContentPreferences`, `HomeLayout`, `LayoutStyle` (cinematic/compact/grid) |
| User activity | `WatchProgress`, `ListEntry` (My List / Favourite), `SearchQuery` |
| Results | `AppError`, `PlaybackError` |

**Protocols:**
- `CatalogRepository`
- `ProgressRepository`
- `LibraryRepository`
- `ProfileRepository`
- `SearchService`
- `RecommendationEngine`
- `PlaybackEngine`
- `AnalyticsTracking`
- `RemoteConfigProviding`
- `BiometricAuthenticating`

**Use cases (small structs):**
- `LoadHome`
- `ContinueWatching`
- `ToggleMyList`
- `RecordProgress`
- `Search(query, filters)`
- `NextEpisode`
- `SwitchProfile`

## 7. Data layer & networking

- **`HTTPClient`**
  - `URLSession` (default configuration) with async/await.
  - Timeouts: 15 s request / 60 s resource.
  - Retry with exponential backoff and jitter for idempotent GETs.
  - ETag store for conditional requests.
- **Data sources**
  - `WTVCatalogDataSource`: the target `/wp-json/wtv/v1/catalog`.
  - `WordPressPageBridgeDataSource`: the interim bridge, behind a feature flag.
  - `YouTubeOEmbedClient`: fallback title and availability.
- **`ContentSyncService`** (actor): runs the sync algorithm in API_INTEGRATION.md §3.4.
  - Triggered by app launch, the foreground event, pull-to-refresh and `BGAppRefreshTask` (`com.womenstvchannel.ios.refresh`).
- **Mapping:** DTOs (`Decodable`, tolerant: unknown keys ignored, optional fields default) map to Domain entities in mappers covered by unit tests.

## 8. Local persistence

| Store | Technology | Content |
|---|---|---|
| Catalog cache | SwiftData (App Group container, shared with widgets) | Videos, categories, rails, catalog ETag and revision |
| User data | SwiftData (same container, separate model set) | Profiles, progress, My List, favourites, history, search history, home layout |
| Small settings | `UserDefaults` (App Group suite) | Appearance, last profile, onboarding flags, analytics opt-out |
| Secrets | Keychain | None today (there are no credentials). Reserved. |
| Images | Custom bounded disk cache (actor, LRU, about 200 MB) plus `NSCache` in memory | Thumbnails only |

**Versioning and protection:**
- Schema versioning uses `VersionedSchema` and a `SchemaMigrationPlan` from v1.
- Data protection class: `completeUntilFirstUserAuthentication`, so background refresh works.

## 9. Video playback engine

See [VIDEO_PLAYBACK_ARCHITECTURE.md](VIDEO_PLAYBACK_ARCHITECTURE.md).
- `PlaybackEngine` is a Domain protocol.
- `YouTubePlayerEngine` is the only implementation: `WKWebView` plus the IFrame API, with Referer `https://<bundle-id>`.

## 10. Design system

- **Tokens** (colour, type, spacing, radius, elevation, motion durations) are defined in code. Colours come from [BRAND_GUIDELINES.md](BRAND_GUIDELINES.md) §6, with light, dark and high-contrast variants in an Asset Catalog.
- **Components:**
  - `HeroBanner`
  - `Rail` (horizontal carousel with lazy stacks, scroll targets and paging)
  - `PosterCard` / `LandscapeCard` / `Top10Card`
  - `ContinueWatchingCard` (progress bar)
  - `CategoryChip`
  - `ProfileAvatar`
  - `EmptyState`, `ErrorBanner`
  - `SkeletonLoader`
- **Layout styles:** cinematic, compact and grid are a `LayoutStyle` passed to rails, so each home section can switch style without a new screen.
- **Motion and haptics:**
  - `matchedTransitionSource` / `.navigationTransition(.zoom)` for poster→detail.
  - `sensoryFeedback` for haptics.
  - All motion respects Reduce Motion.
- **Fonts:** Playfair Display (bundled, OFL) for display text; SF Pro for UI text.

## 11. Personalisation & recommendation engine (on-device)

**Per-profile signals:**
- watch time and completion
- category affinity with exponential decay (half-life about 14 days)
- My List / favourites
- search terms
- preferred languages
- explicit "not interested"

**Rails produced:**

| Rail | Rule |
|---|---|
| Continue Watching | Progress between 5% and 95%, sorted by last watched |
| Watch Again | Completed, more than 7 days ago |
| Recommended | `score = 0.45·categoryAffinity + 0.20·freshness + 0.15·popularity + 0.10·seriesContinuation + 0.10·languageMatch − watchedPenalty`, diversified (at most 3 per category in the top 10) |
| Trending / Top 10 | Popularity from the catalog: YouTube `viewCount` refreshed server-side, or an editorial order set in WordPress. Never computed from stale stored statistics (YouTube policy III.E.4.h). |
| Recently Added | Catalog `published_at` / first-seen date |

**Implementation and privacy:**
- The engine is a pure function over Domain data. It is deterministic and unit-testable.
- No data leaves the device.
- Home layout customisation (reorder or hide sections, choose a style) is stored per profile as `HomeLayout`.

## 12. Cross-cutting concerns

| Concern | Design |
|---|---|
| Error handling | `AppError` taxonomy: `.offline`, `.timeout`, `.server(status)`, `.decoding`, `.contentUnavailable`, `.playback(PlaybackError)`, `.persistence`. Mapped to localized user messages. Logged with `os.Logger` (privacy-redacted). Non-fatals go to Crashlytics without PII. |
| Remote configuration | `RemoteConfigProviding` backed by `app_config` inside the catalog (WordPress). Covers feature flags, minimum app version and rail limits. Firebase Remote Config is unnecessary unless A/B testing is wanted later (ADR-009). |
| Analytics | `AnalyticsTracking` protocol. Firebase adapter with a fixed event list (`screen_view`, `video_start`, `video_complete`, `search`, `add_to_list`). No PII and no ad identifiers. User opt-out in Settings. |
| Crash reporting | Firebase Crashlytics, as disclosed in the privacy policy |
| Localization | String Catalogs (`.xcstrings`). English first. 🔶 Marathi and Hindi to be decided by the owner. |
| Accessibility | All components have labels, hints and traits. Rails are VoiceOver-navigable. Dynamic Type up to AX5 with layout fallbacks. Large Content Viewer on the tab bar. |
| Notifications (later) | APNs through Firebase Cloud Messaging topics, triggered by the WordPress publish hook. Requires an update to the privacy policy. |
| Widgets (later) | WidgetKit: Continue Watching and New on Women's TV, reading the App Group SwiftData store |
| Siri / Shortcuts (later) | App Intents: `PlayLatestVideoIntent`, `OpenCategoryIntent`, `ContinueWatchingIntent`; `AppShortcutsProvider` |
| Face ID (later) | Per-profile lock with LocalAuthentication `.deviceOwnerAuthentication`. `NSFaceIDUsageDescription` is required. |
| Sharing | `ShareLink` with the YouTube watch URL, or a website URL once Universal Links exist |
| Voice search | Phase 1: system dictation in the search field (no permission needed). Later: the Speech framework, on-device recognition only, with a privacy-policy update. |

## 13. Testing strategy

| Level | Tooling | Scope |
|---|---|---|
| Unit | Swift Testing (`@Test`) | Mappers, use cases, recommendation scoring, sync diffing, error mapping, router |
| Contract | Swift Testing + JSON fixtures | Catalog DTO decoding against versioned fixtures. A separate opt-in test hits the live endpoint. |
| Integration | Swift Testing, in-memory `ModelContainer` | Repositories and migrations |
| Player | XCTest + a WKWebView host app | JS bridge events, error mapping, Referer guard (no error 153) |
| UI | XCUITest | Launch, browse, play, resume, offline banner, VoiceOver labels audit |
| Accessibility | Xcode Accessibility Inspector + `performAccessibilityAudit()` in UI tests | Every screen |
| Performance | Instruments (SwiftUI, Allocations, Hangs) | Home scroll at 60/120 fps; memory over repeated plays |

Test fixtures may be derived from `docs/data/content_inventory.json`. They live only in test bundles and are never in the app target.

## 14. Architecture Decision Records

| ADR | Decision | Rationale | Status |
|---|---|---|---|
| 001 | **No separate backend.** WordPress (plus a small plugin later) is the content backend. | The site already holds content, legal pages and hosting. A new backend would duplicate the CMS. | Proposed |
| 002 | **Minimum iOS 18.0** | iOS 18 adds the `Tab` API with `sidebarAdaptable` (iPad), zoom navigation transitions, a mature SwiftData, App Intents/Controls, and `isElementFullscreenEnabled`. Device coverage is iPhone XS/XR and later. Dropping to iOS 17 would cost the iPad sidebar and zoom transitions (workarounds exist). | Proposed. Owner to confirm the audience's device mix. |
| 003 | **Single local SPM package with multiple targets** plus an Xcode app project. No XcodeGen or Tuist. | Compiler-enforced boundaries without extra tooling. Faster incremental builds on an 8 GB M1. | Proposed |
| 004 | **MVVM + `@Observable` + use cases.** No TCA or other architecture frameworks. | Native, low-ceremony and testable. Avoids a heavy dependency. | Proposed |
| 005 | **First-party YouTube IFrame wrapper** instead of `youtube-ios-player-helper` | Control over Referer/`baseURL`, Swift Concurrency, policy compliance | Proposed |
| 006 | **SwiftData in an App Group container** for cache and user data | Native; widgets share it; migrations are supported | Proposed |
| 007 | **On-device recommendations only** | Consistent with the no-account privacy policy; small catalog (32 videos today) | Proposed |
| 008 | **Catalog endpoint served from WordPress, with the YouTube Data API called server-side** | No key in the app; quota independent of users; one source for the website and the app | Proposed. Needs owner approval. |
| 009 | **Remote config from the catalog's `app_config`**; no Firebase Remote Config initially | One fewer SDK. The same editor controls flags. | Proposed |
| 010 | **Firebase Analytics + Crashlytics are the only third-party SDKs**, behind protocols | Already disclosed in the privacy policy; replaceable | Proposed |
| 011 | **No offline video, PiP or background audio** | YouTube Developer Policies III.E.1 and III.I.9 | Accepted (policy) |
| 012 | **No reuse of competitor visual signatures** (e.g. `#E50914`) | Brief rule 9 and App Store 4.1 | Accepted |
