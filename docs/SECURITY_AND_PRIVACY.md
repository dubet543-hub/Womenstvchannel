# Security & Privacy

> Not legal advice. Items marked **Legal review** need confirmation by the owner's counsel before release.

## 1. The existing privacy commitments (✅ verified)

These commitments come from https://womenstvchannel.com/privacy-policy-2/ (last updated 17 April 2026). The app must stay inside them.

| Commitment | App design consequence |
|---|---|
| "We do not require users to create an account" | No sign-in, no account backend. Profiles are local only. |
| "We do not collect personal information such as your name, email address, phone number, or payment details" | No forms, no purchases, no contact collection in-app |
| May collect device info, app usage (pages viewed, videos played, interactions), crash logs and diagnostics via **Google Firebase Analytics and Crashlytics** | Firebase Analytics and Crashlytics are the only telemetry. Events carry no PII. |
| Videos are streamed with **YouTube embedded players**; YouTube may collect data under its own policy (links the Google Privacy Policy) | The IFrame player is acceptable. Attribution to YouTube is shown. |
| "We do not sell or rent user data" | No ad SDKs, no data brokers, no IDFA, no ATT prompt |
| Data sent over HTTPS | App Transport Security stays at its default (HTTPS only); no exceptions |
| Not directed to children under 13 | See §4: the "Kids profile" feature must not change this |
| Users can stop using the app and manage permissions in device settings | Settings screen links to iOS Settings and to the privacy policy |

## 2. Gaps between the current policy and the planned features

Update the policy *before* shipping the related feature.

| Planned feature | What the current policy lacks | Required update | Phase |
|---|---|---|---|
| Any use of YouTube API Services | YouTube Developer Policies III.A require the app to say it uses **YouTube API Services**, link the **Google Privacy Policy** (present ✅) and make users agree to the **YouTube Terms of Service** (https://www.youtube.com/t/terms) through the app's terms. The current Terms say only "governed by their own terms" and have no link. | Add a YouTube API Services clause and the ToS link to both documents. **Legal review.** | Before first TestFlight |
| On-device profiles, history, My List, progress | Not mentioned | State that this data stays on the device, is never uploaded, and can be cleared in Settings or by deleting the app | 04 |
| Push notifications | Device push tokens are not mentioned | Disclose the APNs/FCM token, its purpose and opt-out | 06 |
| Voice search (Speech framework) | Microphone/speech not mentioned | Disclose on-device recognition, or rely on system dictation only | 06 |
| Face ID | Not mentioned | Note that biometric data is handled by iOS and never accessible to the app | 06 |
| Analytics opt-out | No user choice described | Add the in-app toggle and describe it | 04 |
| India DPDP Act 2023 | Firebase app-instance IDs may count as personal data under the Act; the policy calls the data "non-personal" | Review the wording and the consent approach. **Legal review.** | Before release |

The website owner edits the policy on the live site. The app links to it and never embeds a copy.

## 3. App Store privacy deliverables

- **Privacy manifest (`PrivacyInfo.xcprivacy`)**
  - `NSPrivacyTracking = false`; no tracking domains.
  - Required-reason APIs: `UserDefaults` (CA92.1). Add others as code introduces them, e.g. file timestamps or disk space.
  - Firebase ships its own manifests. Verify them in the archive's privacy report.
- **App Privacy "nutrition label"** (🔶 final answers depend on the Firebase configuration):

  | Category | Data types | Linked to user | Used for tracking |
  |---|---|---|---|
  | Diagnostics | Crash data, performance data | No | No |
  | Usage data | Product interaction | No | No |
  | Identifiers | Device ID (Firebase app-instance ID), if Analytics is enabled | No | No |

- **Firebase configuration:**
  - `GOOGLE_ANALYTICS_ADID_COLLECTION_ENABLED = NO`
  - `GOOGLE_ANALYTICS_DEFAULT_ALLOW_AD_PERSONALIZATION_SIGNALS = NO`
  - Do not link the AdSupport framework.
- **Usage descriptions:** `NSFaceIDUsageDescription` (Phase 06) and `NSSpeechRecognitionUsageDescription` (only if the Speech framework is used).

## 4. Children & parental controls

- The policy says the app is *not directed to children under 13*.
- Adding a "Kids" profile or a Kids-category listing could make the app look directed to children. That would bring COPPA, App Store Kids Category rules (no third-party analytics) and YouTube's made-for-kids rules into play.
- **Recommendation:** ship parental controls as a **"restricted profile"** for general-audience content only, with no Kids branding, and keep the Age Rating accurate.
- Videos cannot be filtered reliably until each one has audience metadata (see FEATURE_REQUIREMENTS §4). **Legal review.**

## 5. Application security controls

| Area | Control |
|---|---|
| Transport | ATS default (TLS 1.2+); all endpoints are HTTPS (`womenstvchannel.com`, `youtube.com`, `i.ytimg.com`, Firebase). No certificate pinning: Hostinger certificate rotation would cause outages. |
| Secrets | **No secrets in the app or repository.** The YouTube Data API key lives only in WordPress `wp-config.php`, restricted to the YouTube Data API v3 and the server IP. `GoogleService-Info.plist` is injected at build time and git-ignored (its API key is a public identifier but is still kept out of the repo). |
| WKWebView hardening | Load only the bundled player HTML. Accept script messages only from the main frame whose `securityOrigin.host` equals the bundle-ID host. Block all navigation except YouTube embed frames. Open user-initiated external links outside the app. `javaScriptCanOpenWindowsAutomatically = false`. No file-URL access. Never call `evaluateJavaScript` with unescaped catalog strings: pass values as `callAsyncJavaScript` arguments. |
| Input handling | Catalog JSON is untrusted. Use tolerant decoding with length limits. Validate YouTube IDs with `^[A-Za-z0-9_-]{11}$`. Allow-list URLs (https, known hosts) before loading any image. |
| Local data | SwiftData store in an App Group with `completeUntilFirstUserAuthentication` protection. No credentials exist. Keychain is reserved. |
| Face ID | `LAContext.evaluatePolicy(.deviceOwnerAuthentication)` with passcode fallback. The lock state is not a security boundary for data at rest (documented as a convenience lock). |
| Logging | `os.Logger` with `privacy: .private` for any dynamic values. No PII in Crashlytics keys or logs. |
| Dependencies | SPM only. Exact versions pinned and `Package.resolved` committed. Review Firebase release notes on every bump. |
| Data deletion | Settings has "Clear watch history", "Delete profile" and "Reset app data". Deleting the app removes everything. This meets the YouTube policy's deletion expectations, since no YouTube user data is stored. |
| Build integrity | Release builds strip debug logging. Treat warnings as errors in CI later. |

## 6. Repository hygiene

- `.gitignore` excludes:
  - `GoogleService-Info.plist`
  - `*.xcconfig.local` and `.env*`
  - `*.p12`, `*.mobileprovision`, `*.cer`
  - `DerivedData/`, `xcuserdata/`, `.build/`, `.DS_Store`
- The audit scripts make unauthenticated, read-only GET/HEAD requests only. They never authenticate to WordPress and never write to the site.

## 7. Website-side observations (for the site owner; not changed by this project)

| Observation | Risk | Suggestion |
|---|---|---|
| `wp-sitemap-users-1.xml` lists the author archive, revealing the login username | Low–Medium (credential-stuffing aid) | Disable the users sitemap or author archives; enforce 2FA for admins |
| Many plugins, including AI/MCP connectors, expose REST namespaces (all currently return 401 for privileged routes ✅) | Medium (attack surface) | Remove unused plugins; keep the rest updated |
| Demo content and demo media are still published | Low (trust/SEO) | Unpublish |
| No favicon / site icon | Cosmetic | Add one, reusing the app icon master |
| `/wp/v2/users` returns 403 ✅; menus and settings return 401 ✅ | — | Keep as is |
