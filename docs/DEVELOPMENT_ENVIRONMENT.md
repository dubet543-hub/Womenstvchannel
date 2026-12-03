# Development Environment

Verified on **2026-12-03** by running the commands shown. Nothing was installed or modified during the audit.

## 1. Results

| Check | Result | Command | Status |
|---|---|---|---|
| CPU / architecture | Apple M1, `arm64` | `sysctl -n machdep.cpu.brand_string`, `uname -m` | ✅ Apple Silicon |
| Memory | 8 GB | `sysctl -n hw.memsize` | ⚠️ Adequate but tight: run one simulator at a time and close unused apps during builds |
| Free disk | 130 GiB free of 460 GiB (70% used) | `df -h ~` | ✅ |
| macOS | 27.2.1 (build 26B131) | `sw_vers` | ✅ |
| Xcode | 27.2 (build 27B52) at `/Applications/Xcode.app` | `xcodebuild -version`, `xcode-select -p` | ✅ |
| Xcode first-launch / licence | Complete | `xcodebuild -checkFirstLaunchStatus` (exit 0) | ✅ |
| Command Line Tools | 27.2.0 | `pkgutil --pkg-info=com.apple.pkg.CLTools_Executables` | ✅ |
| Swift | 6.4.2 (swiftlang-6.4.2.1.9) | `swift --version` | ✅ |
| Swift Package Manager | 6.4.2 | `swift package --version` | ✅ |
| iOS SDK | iphoneos 27.2, iphonesimulator 27.2 | `xcodebuild -showsdks` | ✅ |
| iOS Simulator runtime | **Only iOS 26.5 (23F77)** is installed | `xcrun simctl list runtimes` | ⚠️ See §2 |
| iPhone simulators | iPhone 17 Pro, iPhone 17 Pro Max, iPhone 17, iPhone 17e, iPhone Air (iOS 26.5) | `xcrun simctl list devices available` | ✅ |
| iPad simulators | iPad Pro 13" (M5), iPad Pro 11" (M5), iPad Air 13" (M4), iPad Air 11" (M4), iPad mini (A17 Pro), iPad (A16) (iOS 26.5) | same | ✅ |
| Git | 2.54.0 (Apple Git-157) | `git --version` | ✅ |
| Code-signing identities | 2 valid identities in the keychain | `security find-identity -v -p codesigning` | ✅ (team for this app still to be chosen) |
| VS Code CLI | `code` at `~/.local/bin/code` | `which code` | ✅ |
| Homebrew | 7.0.15 | `brew --version` | ✅ (optional) |
| Python | 3.13.15 | `python3 --version` | ✅ (used only for `tools/audit`) |
| Node.js | 26.13.1 | `node --version` | Not needed |
| jq | `/usr/bin/jq` | `which jq` | ✅ (optional) |
| CocoaPods | Installed (`/opt/homebrew/bin/pod`) | `which pod` | **Not used.** The project uses SPM only. |
| SwiftLint / SwiftFormat / xcbeautify / XcodeGen / Tuist / fastlane | Not installed | `which …` | Not required. `swift format` ships with the toolchain if formatting is wanted. |

## 2. Notes and actions

1. **Simulator runtime vs SDK.**
   - **Issue:** the SDK is iOS 27.2, but the only simulator runtime installed is iOS 26.5. Builds against the 27.2 SDK run on the 26.5 simulators as long as the deployment target is 26.5 or lower, which is true with the proposed minimum of iOS 18.0.
   - **Optional action:** install the iOS 27.2 simulator runtime (Xcode › Settings › Components, about 8 GB) to test on the newest OS.
   - **Also test the minimum OS:** add an **iOS 18.x runtime** to cover the deployment target.
   - This is not done automatically, per the brief ("do not install unnecessary dependencies").
2. **8 GB RAM.** Prefer `xcodebuild -jobs 4` for CLI builds and boot only one simulator at a time. Keep SwiftUI previews limited to the feature being edited.
3. **Signing.** Choose the Apple Developer team that will own the app before Phase 02, which needs a device build for WKWebView playback testing. The bundle ID is proposed as `com.womenstvchannel.ios`.
4. **Firebase.** Phase 04 needs a Firebase project and `GoogleService-Info.plist`. That file is listed in `.gitignore`, so the build should inject it per environment and it is never committed.

## 3. Project workspace

| Path | Purpose |
|---|---|
| `/Users/tushar/Downloads/Womens Tv Channel/WomensTVChannel/` | New isolated Git repository (branch `main`). No other projects were touched. |
| `docs/` | Phase 01 documentation |
| `docs/data/content_inventory.json` | Machine-readable inventory |
| `docs/assets/brand/` | Copies of the website logo files |
| `docs/assets/website/` | Reference screenshot of the website |
| `tools/audit/build_inventory.py` | Reproducible, keyless inventory generator (Python 3 stdlib) |

The parent folder path contains spaces. Xcode handles this fine. Quote paths in shell scripts, or move the repository to a space-free path such as `~/Developer/WomensTVChannel` before Phase 02 if preferred.

## 4. Re-verify

```sh
sw_vers; uname -m; xcodebuild -version; swift --version; xcodebuild -showsdks | grep -i ios
xcrun simctl list runtimes; xcrun simctl list devices available | grep -E "iPhone|iPad"
git --version; swift package --version
python3 -I tools/audit/build_inventory.py   # refresh the content inventory
```
