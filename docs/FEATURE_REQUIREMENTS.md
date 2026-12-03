# Feature Requirements

**Phase 01 status:** requirements and architectural readiness only. **Nothing is implemented.**

**Columns:**
- **Data dependency** names what the feature needs that may not exist yet.
- **Feasibility** uses three values:
  - ✅ ready: the architecture covers it and the data exists or will exist
  - 🔶 conditional: needs an owner decision or website/catalog data
  - ⛔ constrained: by policy or by missing metadata
- **Phase** follows [DEVELOPMENT_ROADMAP.md](DEVELOPMENT_ROADMAP.md).

## 1. Home & discovery

| Feature | Architecture hook | Data dependency | Feasibility | Phase |
|---|---|---|---|---|
| Premium cinematic home screen | DesignSystem `HeroBanner` + `Rail` + `LayoutStyle.cinematic` | Catalog rails | ✅ | 03 |
| Dynamic featured banners | `Rail(type: hero)` from the catalog | Catalog `featured` flag (today only one hard-coded hero) | 🔶 needs catalog | 03 |
| Horizontal content carousels | `Rail` component | Categories with videos (today only 2 rows have videos) | 🔶 | 03 |
| Trending | `RecommendationEngine.trending` | Fresh popularity data (server-side `viewCount`) or editorial order | 🔶 | 05 |
| Top 10 | `Top10Card` rail | Same as Trending | 🔶 | 05 |
| Recently added | Sort by `published_at` / first-seen | Dates (16 of 32 today; all via the Data API) | 🔶 | 03 |
| Recommended | On-device engine | Watch history plus categories | ✅ engine / 🔶 categories | 05 |
| Continue watching | `ProgressRepository` | Duration (Data API) for accurate percentages. The player can supply duration at runtime as a fallback. | ✅ | 04 |
| Watch again | Completed and older than 7 days | Local | ✅ | 05 |
| Customisable home / rearrangeable sections | `HomeLayout` per profile; drag-to-reorder in Settings | Local | ✅ | 05 |
| Cinematic, compact, grid layouts | `LayoutStyle` on each rail | — | ✅ | 05 |

## 2. Library

| Feature | Architecture hook | Data dependency | Feasibility | Phase |
|---|---|---|---|---|
| My List | `LibraryRepository` (`ListEntry.kind = .myList`) | Local | ✅ | 04 |
| Favourites | `ListEntry.kind = .favourite` | Local | ✅ | 04 |
| Watch history | `WatchProgress` with timestamps; clear-history control | Local | ✅ | 04 |

## 3. Search & browse

| Feature | Architecture hook | Data dependency | Feasibility | Phase |
|---|---|---|---|---|
| Advanced search | `SearchService` over the local catalog: title, description, category; diacritic- and case-insensitive; Devanagari aware | Descriptions exist for only 14 of 32 videos today | ✅ | 04 |
| Voice search | System dictation first; Speech framework later | Privacy-policy update needed if the Speech framework is used | ✅ / 🔶 | 04 / 06 |
| Categories & filters | Browse tab; filters: category, language, kind, duration, date | Language and duration need catalog fields | 🔶 | 04 |
| Series & episodes | `Series` / `Season` / `Episode` entities; auto-next | Website has no series data (titles only *suggest* series) | 🔶 needs catalog | 05 |
| Shorts | `VideoKind.short`; vertical pager | None on the site today | 🔶 | 06 |
| Live streaming | `VideoKind.live`; LIVE badge; no progress | None today; Data API `liveBroadcastContent` | 🔶 | 06 |

## 4. Profiles & personalisation

| Feature | Architecture hook | Data dependency | Feasibility | Phase |
|---|---|---|---|---|
| Multiple local profiles | `ProfileRepository` (SwiftData), at most 5 | Local | ✅ | 05 |
| Custom avatars | Original avatar set (bundled assets) plus SF Symbols / initials. Photo-library import optional later. | Original artwork to be commissioned | ✅ | 05 |
| Light / dark / system appearance | `preferredColorScheme` from settings | — | ✅ | 03 |
| Preferred languages | `ContentPreferences.languages` drives filters and scoring | Catalog `language` field | 🔶 | 05 |
| Personalised recommendations | On-device engine | Local signals | ✅ | 05 |
| Notification preferences | Per-topic toggles (new videos, categories) mapped to FCM topics | Push infrastructure (later) | 🔶 | 06 |
| Parental controls | Profile-level "Kids/General" audience filter plus Face ID to exit | **No rating metadata exists today.** Needs a catalog `audience` field or Data API `madeForKids` / `contentRating`. Must not gate individual videos in a way that breaks YouTube policy III.F.3. | ⛔ until metadata / 🔶 | 06 |
| Face ID protection | LocalAuthentication per profile or app launch | — | ✅ | 06 |

## 5. Platform integration

| Feature | Architecture hook | Data dependency | Feasibility | Phase |
|---|---|---|---|---|
| Native iOS sharing | `ShareLink` | Watch URL (later: website deep link) | ✅ | 04 |
| Push notifications | APNs via FCM topics, triggered from WordPress | WordPress hook plus Firebase project; privacy-policy update | 🔶 | 06 |
| Siri Shortcuts | App Intents + `AppShortcutsProvider` | — | ✅ | 06 |
| Home screen widgets | WidgetKit reading the App Group store | — | ✅ | 06 |
| Accessibility & VoiceOver | DesignSystem contract; UI accessibility audits | — | ✅ | 03→ |
| Adaptive iPad layouts | `sidebarAdaptable` tabs; size-class-driven grids | — | ✅ | 03→ |
| Native animations & haptics | Zoom transitions, `sensoryFeedback`, Reduce Motion | — | ✅ | 03→ |

## 6. Data, quality & operations

| Feature | Architecture hook | Data dependency | Feasibility | Phase |
|---|---|---|---|---|
| Local data persistence | SwiftData (App Group) | — | ✅ | 02 |
| Content caching | Catalog cache plus thumbnail disk cache. **Never video.** | — | ✅ | 02 |
| Analytics & crash reporting | Firebase Analytics + Crashlytics behind protocols; opt-out | Firebase project (owner) | ✅ | 04 |
| Remote configuration | Catalog `app_config` | Catalog endpoint | 🔶 | 02 / 03 |

## 7. Explicitly out of scope

| Out of scope | Reason |
|---|---|
| Android, macOS, tvOS, Smart TV apps | Brief rule 9 |
| Offline downloads, Picture in Picture, background audio | YouTube policy |
| User accounts / cloud sync | Privacy policy says no account. CloudKit can be revisited with a policy update. |
| Comments, likes, uploads | Not on the website; would need YouTube OAuth |
| Ad blocking or custom ad insertion | YouTube policy |
