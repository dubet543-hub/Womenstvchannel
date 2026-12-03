# Project Specification: WomensTVChannel (iOS & iPadOS)

## 1. Summary

WomensTVChannel is a native SwiftUI streaming app for iPhone and iPad that presents the YouTube videos published on https://womenstvchannel.com/. It plays them inside the app through the official YouTube IFrame Player, and it offers a premium, personalised, account-free experience.

The website remains the single source of truth for content.

## 2. Requirements baseline

| Area | Requirement |
|---|---|
| App name | WomensTVChannel (🔶 legal documents call it "Women's TV". Owner to confirm the App Store display name.) |
| Platforms | iOS and iPadOS only (Universal) |
| Language / UI | Swift 6, SwiftUI |
| Toolchain | Xcode 27.2, Swift 6.4.2, VS Code + Claude for authoring, on an Apple M1 |
| Minimum OS | iOS 18.0 (ADR-002, pending confirmation) |
| Video source | YouTube videos referenced by the website: 32 today, from 2 channels |
| Playback | Embedded YouTube IFrame Player in `WKWebView`. No automatic redirect to YouTube. Policy-compliant. |
| Content management | WordPress website. Target: structured `wtv_video` records exposed at `/wp-json/wtv/v1/catalog`. |
| Branding | From the website: logo orange palette (`#F48321`, `#FAA619`, `#C65827`, …) and site palette (`#3A5DA5`, `#24417C`, …). Final palette decision pending. |
| Registration | None. Local profiles only, consistent with the published privacy policy. |
| Backend | None beyond the existing WordPress site (ADR-001) |
| Third-party SDKs | Firebase Analytics and Crashlytics only |

## 3. Document map

| Document | Contents |
|---|---|
| [WEBSITE_AUDIT.md](WEBSITE_AUDIT.md) | Technology, endpoints, pages, navigation, legal, social, findings |
| [CONTENT_INVENTORY.md](CONTENT_INVENTORY.md) + [data/content_inventory.json](data/content_inventory.json) | All 32 videos with verified metadata |
| [BRAND_GUIDELINES.md](BRAND_GUIDELINES.md) | Logo, colours, typography, tokens |
| [API_INTEGRATION.md](API_INTEGRATION.md) | Source evaluation and sync architecture |
| [VIDEO_PLAYBACK_ARCHITECTURE.md](VIDEO_PLAYBACK_ARCHITECTURE.md) | YouTube embedding design and compliance |
| [APP_ARCHITECTURE.md](APP_ARCHITECTURE.md) | Layers, modules, navigation, persistence, ADRs |
| [FEATURE_REQUIREMENTS.md](FEATURE_REQUIREMENTS.md) | Feature list with feasibility and phase |
| [DEVELOPMENT_ENVIRONMENT.md](DEVELOPMENT_ENVIRONMENT.md) | Verified toolchain |
| [SECURITY_AND_PRIVACY.md](SECURITY_AND_PRIVACY.md) | Privacy-policy alignment and security controls |
| [DEVELOPMENT_ROADMAP.md](DEVELOPMENT_ROADMAP.md) | Phases 01–07 |
| [PROJECT_STATUS.md](PROJECT_STATUS.md) | Current status, blockers, checklist |

## 4. Project rules

1. Do not copy proprietary designs or assets of Netflix, Prime Video or Disney+. Use only Women's TV branding and original components.
2. Do not invent APIs or content. Do not hard-code sample content as production data.
3. Keep API keys and credentials out of the app and out of the repository.
4. Do not bypass YouTube restrictions: no stream extraction, ad blocking, branding removal, overlays, background playback or downloads.
5. Build no Android, macOS or TV apps and add no unnecessary backend.
6. Make no changes to the live website from this project. Website changes are proposals, tested on staging, and applied by the owner.
7. Keep the Git history clean and record every architectural decision as an ADR.
8. Report blockers transparently in PROJECT_STATUS.md.

## 5. Definition of done (all phases)

- Builds with zero warnings under Swift 6 strict concurrency.
- Unit and UI tests pass.
- VoiceOver and Dynamic Type are checked for every new screen.
- No PII appears in logs or analytics.
- Docs and ADRs are updated, and PROJECT_STATUS.md has a new entry.
