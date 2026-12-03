# WomensTVChannel: iOS & iPadOS

A native SwiftUI streaming app for [womenstvchannel.com](https://womenstvchannel.com/). It plays the channel's YouTube videos through the official embedded player, with a personalised, account-free experience.

**Status:** Phase 01 (discovery & architecture) is complete. There is no app code yet. See [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md).

## Repository layout

```
docs/                    Phase 01 documentation (start with PROJECT_SPECIFICATION.md)
docs/data/               Machine-readable website content inventory (audit artifact, not app data)
docs/assets/brand/       Copies of the website logo files
docs/assets/website/     Reference screenshot of the website at audit time
tools/audit/             Keyless, read-only inventory generator (Python 3 stdlib)
```

## Refresh the content inventory

```sh
python3 -I tools/audit/build_inventory.py
```

The script makes read-only requests to the public WordPress REST API, YouTube oEmbed, YouTube channel RSS and thumbnail URLs. It needs no API key and writes nothing to the website.
