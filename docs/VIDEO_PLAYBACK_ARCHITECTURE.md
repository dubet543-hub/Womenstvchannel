# Video Playback Architecture (YouTube IFrame Player API in WKWebView)

**Legend:**
- ✅ **verified**: quoted or confirmed from official documentation or from live tests during the audit
- 🔶 **design decision / to be validated** in the Phase 02 playback spike
- ⛔ **not permitted / not possible**

## 1. Feasibility verdict

✅ **Feasible.** All 32 website videos returned oEmbed HTTP 200, which means embedding is enabled. YouTube officially supports the IFrame Player API inside `WKWebView`, provided the app identifies itself through the HTTP `Referer`.

**Primary sources:**
- [YouTube Required Minimum Functionality](https://developers.google.com/youtube/terms/required-minimum-functionality) (RMF)
- [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- [IFrame Player API reference](https://developers.google.com/youtube/iframe_api_reference)

## 2. Non-negotiable rules

| Rule | Source | Consequence for the app |
|---|---|---|
| The player must send an HTTP `Referer` identifying the app. WebViews send none by default. On iOS, either use `loadHTMLString(_:baseURL:)`, where the `baseURL` sets the Referer, or set the header on `load(URLRequest)`. The value must be `https://<bundle id, lowercased>`. | RMF ✅ | The player HTML is loaded with `baseURL = https://<bundle-id>`. Missing identification causes **error 153 "Video player configuration error"** (widely reported since 2025). |
| Use an OS-provided WebView (`WKWebView` / `SFSafariViewController`). | RMF ✅ | `WKWebView` |
| Player viewport must be **at least 200×200 px**, with controls fully visible. Recommended size for 16:9 is 480×270 or larger. | RMF ✅ | ⛔ No tiny floating mini-player. Inline players must be at least 200 pt tall. |
| **No overlays, frames or visual elements in front of any part of the player.** | RMF ✅ | App chrome (titles, Up Next, buttons) is laid out *around* the player, never over it. The website's "Tap for sound" button over the hero must **not** be copied. |
| No autoplay until the player is visible and more than half of it is on screen. Only **one** autoplaying player at a time. | RMF ✅ | The hero preview (if used) autoplays muted only while at least 50% visible. |
| Thumbnails that start playback must be at least 120×70 px. | RMF ✅ | Card minimum size |
| Do not modify, build upon or block player functionality, or remove or obscure its links and attribution. Make clear that YouTube is the source. | Policies III.I.4/6, III.F.2 ✅ | Keep YouTube controls and branding. Don't disable pointer events. Show "Video from YouTube" attribution. |
| ⛔ No background playback; no separating audio from video. | Policies III.I.7, III.I.9 ✅ | Pause when the app leaves the foreground. **No** `UIBackgroundModes: audio`. No audio-only mode. |
| ⛔ Don't block, modify or replace YouTube ads. | Policies III.I.5 ✅ | Ads may appear; that is expected. |
| ⛔ No downloading, caching or offline copies of video. | Policies III.E.1 ✅ | No offline downloads feature, ever. |
| No undocumented APIs. | Policies III.D.7 ✅ | Use only documented player functions and parameters (rules out `setOption('captions', …)`). |
| Don't gate a video behind actions other than pressing play. | Policies III.F.3.b ✅ | Profiles and Face ID locks apply to the *app* and profiles, not to individual videos. 🔶 Confirm in legal review. |
| Users must agree to a privacy policy that is always accessible. | Policies III.A.2 ✅ | The privacy policy link appears in onboarding and Settings. |

## 3. Component design

```
Features/Player (SwiftUI)
   PlayerScreen ── PlayerViewModel (@Observable, @MainActor)
         │               │  uses
         ▼               ▼
PlaybackEngine (protocol, Domain)  ◄── PlaybackProgressRepository (SwiftData)
         ▲
         │ implemented by
YouTubePlayerEngine (Packages/Player)
   ├─ YouTubePlayerWebView (UIViewRepresentable wrapper around one reusable WKWebView)
   ├─ player.html  (bundled; loads https://www.youtube.com/iframe_api)
   ├─ JSBridge      WKScriptMessageHandler "wtvPlayer"  ⇄  callAsyncJavaScript
   ├─ PlayerState   (unstarted, buffering, playing, paused, ended, cued, error)
   └─ Reachability  (NWPathMonitor) + WebContent-process crash recovery
```

The `PlaybackEngine` protocol keeps the UI independent of YouTube. A future AVPlayer engine for owned HLS content could be added without changing the features.

### 3.1 WKWebView configuration (🔶 validate in the spike)

```swift
let config = WKWebViewConfiguration()
config.allowsInlineMediaPlayback = true                 // with playerVars playsinline=1
config.mediaTypesRequiringUserActionForPlayback = []    // permits muted autoplay; RMF visibility rules still enforced by app
config.allowsPictureInPictureMediaPlayback = false      // conservative: avoid any background-player interpretation
config.allowsAirPlayForMediaPlayback = true             // validate behaviour with YouTube embeds
config.preferences.isElementFullscreenEnabled = true    // lets YouTube's own fullscreen button work (iOS 16.4+)
config.userContentController.add(bridge, name: "wtvPlayer")
webView.loadHTMLString(playerHTML, baseURL: URL(string: "https://\(Bundle.main.bundleIdentifier!.lowercased())")!)
```

**Player variables:**

| Variable | Value |
|---|---|
| `playsinline` | 1 |
| `controls` | 1 |
| `rel` | 0 |
| `fs` | 1 |
| `enablejsapi` | 1 |
| `origin` | Same value as `baseURL` |
| `start` | Resume point |
| `cc_load_policy` / `cc_lang_pref` | From user preferences |
| `hl` | App language |
| `iv_load_policy` | 3 |

`modestbranding` is deprecated, so it is not used.

**Navigation policy (`WKNavigationDelegate`):**
- Allow `about:blank`, the base URL, and `https://www.youtube.com/embed/*` in frames.
- Any *user-initiated* navigation to `youtube.com/watch`, `youtu.be` or a new window opens externally (YouTube app or Safari) through `UIApplication.open`. These are the YouTube logo and title links, which RMF says must not be disabled.
- The app **never** redirects to YouTube automatically.

### 3.2 Capability matrix

| Capability | How | Status |
|---|---|---|
| Embedded / inline playback | `playsinline=1` + `allowsInlineMediaPlayback` | ✅ documented |
| Full-screen | **Primary:** move the same `WKWebView` into a full-screen SwiftUI cover, so it does not reload. **Secondary:** YouTube's own fullscreen button via element fullscreen. | 🔶 |
| Portrait / landscape | App supports all orientations on iPad and portrait + landscape for the player on iPhone. `UIWindowScene.requestGeometryUpdate(.iOS(interfaceOrientations:))` rotates to landscape when entering full-screen. | 🔶 |
| Progress tracking | Poll `getCurrentTime()` and `getDuration()` every 1 s while playing, through the JS bridge. Persist (throttled) every 5 s and on pause, end and background. | ✅ API documented |
| Resume watching | `loadVideoById({videoId, startSeconds})`. Resume if progress ≥ 10 s and < 95%. Mark completed at ≥ 95% or `ENDED`. | ✅ |
| Playback speed | `getAvailablePlaybackRates()` / `setPlaybackRate()` / `onPlaybackRateChange`. Preference stored per profile. | ✅ |
| Subtitles | `cc_load_policy=1` + `cc_lang_pref` when loading. Users switch tracks with YouTube's CC button. Caption availability per video needs the Data API (`contentDetails.caption`). | ✅ partial (no programmatic track switching: undocumented) |
| Live streams | Same embed with the live video ID. Detected via the Data API `liveBroadcastContent`. Progress is not persisted, and a "LIVE" badge appears outside the player. | ✅ (none on the site today) |
| Shorts | Normal embed of the Short's video ID in a 9:16 container ≥ 200 px wide. | 🔶 (none on the site today) |
| Auto-next episode | On `ENDED`, show an "Up Next" card **beside or below** the player (not on top) with a 5 s countdown and a Cancel button, then `loadVideoById(next)`. Only while the app is foreground and the player is visible. | ✅ API / 🔶 UX |
| Volume | Hardware volume only (`setVolume` has no effect on iOS). Mute/unmute via the API. | ✅ |
| Audio session | `.playback` category so sound plays with the ring/silent switch on. Pause on `scenePhase == .background`. | 🔶 |
| Error handling | `onError` codes are mapped to `PlaybackError` (table below). | ✅ |
| Network interruption | `NWPathMonitor`. On reconnect, if the player was playing or buffering and has stalled for more than 8 s, reload the video at the last known time. Shows an offline banner. | 🔶 |
| WebView crash | `webViewWebContentProcessDidTerminate`: rebuild the WebView and resume from the last saved time. | 🔶 |
| Picture in Picture / background audio | — | ⛔ policy |
| Offline download | — | ⛔ policy |

### 3.3 Error mapping

| YouTube code | Meaning | App behaviour |
|---|---|---|
| 2 | Invalid parameter | Log to Crashlytics (non-fatal) and show a generic error with Retry |
| 5 | HTML5 player error | Retry once automatically, then show the error |
| 100 | Video removed or private | Show "This video is no longer available", hide it from rails, and let the catalog sync confirm |
| 101 / 150 | Owner disallowed embedding | Show a message with a user-tapped "Watch on YouTube" button |
| 153 | Player configuration error (missing Referer / identity) | **Fatal configuration bug.** Must never reach production; covered by a UI test. |
| No `onReady` within 15 s | Network or script failure | Show the offline banner and Retry |

## 4. Home-screen hero

The website hero is a muted, looping, control-less autoplay with a sound button laid over it. That violates the overlay rule.

**App default:**
- A **static hero** made of the `maxresdefault` artwork and title, with a Play button placed on the *artwork*, not on a player. This avoids the overlay rule entirely.
- A muted trailer-style preview is possible later behind a remote flag. It would need:
  - the player at least 50% visible and at least 200 px;
  - no overlays;
  - only one at a time;
  - Reduce Motion and Low Power Mode respected.

## 5. App Store considerations

| Guideline | Risk | Mitigation |
|---|---|---|
| 4.2 Minimum functionality (web-wrapper apps) | Medium | Native SwiftUI catalog, search, profiles, history, widgets. The WebView is used only for the player. |
| 5.2.2 / 5.2.3 Third-party content and A/V downloading | Medium | Content belongs to the brand's own channels. Keep written confirmation that channel B is owned. No download features. |
| 4.1 Copycats | Low–Medium | Original design system built on the Women's TV palette. Do not reuse `#E50914` or any competitor UI patterns or assets. |
| 5.1.1 / 5.1.2 Privacy | Low | No account. App Privacy labels must declare Firebase Analytics and Crashlytics (see SECURITY_AND_PRIVACY.md). |
| Age rating | Low | Answer the questionnaire for the content. "Unrestricted web access" should be *No*, because external links open outside the app. |

## 6. Phase 02 spike: acceptance criteria

1. A video plays inline and in full-screen on an iPhone simulator and an iPad simulator (iOS 26.5 runtime), and on one physical device.
2. No error 153 when the Referer is set as designed. The spike also demonstrates that removing it reproduces 153, which proves the guard.
3. Progress is saved and resumes within ±2 s after killing the app.
4. Rate change, CC toggle and auto-next all work. Backgrounding the app pauses playback.
5. Turning airplane mode on and off mid-playback recovers without restarting from 0.
6. Error 100/150 paths are exercised with known test IDs. The UI shows the correct messages.
7. VoiceOver can reach the play/pause and full-screen controls.
8. Memory: one reused `WKWebView`. No growth after 20 consecutive video loads.

## 7. Library choice

- Google's `youtube-ios-player-helper` exists, but it is Objective-C and predates the current Referer requirement.
- **Decision (ADR-005):** write a thin first-party Swift wrapper of about 300 lines, with full control of `baseURL`, Swift Concurrency and testability. It adds **zero third-party dependencies**.
