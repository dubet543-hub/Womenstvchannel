# Brand Guidelines (extracted from womenstvchannel.com)

**Legend:** ✅ verified (measured or read from a live source) · 🔶 inferred · ⛔ unavailable

**Sources:**
- Theme CSS `wp-content/uploads/blocksy/css/global.css`
- Elementor kit CSS `wp-content/uploads/elementor/css/post-1474.css`
- Computed styles read in a headless Chrome render on 2026-12-03
- Pixel analysis of the logo PNG (Swift / CoreGraphics script; sRGB, mean of each colour cluster)
- Reference screenshot: [`assets/website/home-desktop-2026-12-03.jpeg`](assets/website/home-desktop-2026-12-03.jpeg)

---

## 1. Key finding: the site has two unrelated palettes

| Palette | Where it lives | Character |
|---|---|---|
| **Logo palette** | The "Women's TV" logo and the on-screen graphics inside the videos | Warm orange / amber / burnt orange |
| **Website theme palette** | Blocksy theme (header bar, footer, text) | Cool navy / steel blue |

🔶 The blue theme palette looks like it was inherited from a Blocksy starter template:
- The site still contains the template's demo posts, demo images and a demo `logo.svg` filled with `#24417c`.
- The Elementor kit colours (`#6EC1E4`, `#54595F`, `#7A7A7A`, `#61CE70`) are Elementor's factory defaults and are not applied anywhere visible.

**Recommendation (decision required from the brand owner):**
- Build the app's brand identity on the **logo palette**. It is the only palette that is unique to Women's TV.
- Use the blue theme colours only as optional secondary accents.

Until the owner confirms, the design system will define both palettes as tokens. Changing the brand later will then be a one-file change.

## 2. Logo assets

| Asset | URL | Size | Used on site | Local copy |
|---|---|---|---|---|
| Primary logo (media 1486, `site_logo`) | https://womenstvchannel.com/wp-content/uploads/2025/10/womens_tv-removebg-preview.png | 640×390 PNG RGBA | ✅ header (default and sticky) | `docs/assets/brand/womens_tv-removebg-preview.png` |
| Primary logo, 300 px rendition | https://womenstvchannel.com/wp-content/uploads/2025/10/womens_tv-removebg-preview-300x183.png | 300×183 | ✅ srcset | — |
| Padded variant (media 1487) | https://womenstvchannel.com/wp-content/uploads/2025/10/womens_tv_channel_-removebg-preview.png | 640×390 PNG (logo is small, with large transparent margins) | ⛔ not used | `docs/assets/brand/womens_tv_channel_-removebg-preview.png` |
| Favicon / site icon | — | — | ⛔ **none** (`/favicon.ico` → 404, `site_icon` = 0) | — |
| Vector logo (SVG/PDF) | — | — | ⛔ **none published** | — |
| YouTube channel avatars | `yt3.googleusercontent.com/...` (channel `og:image`) | 900×900 | YouTube only | not copied |

SHA-256 of the local copies:
- `95f71d16…8516b30` (primary)
- `2b90fa0b…db5fa7ba1` (padded)

**Logo description ✅:**
- An orange cloud shape with a radial gradient (amber centre, orange edge).
- A burnt-orange silhouette of a woman's face and hair at the top.
- "Women's" in a flowing script and "TV" in a serif.
- **Defect ✅:** the lettering is **not white**. It is a transparent cut-out, produced when the background was removed ("remove.bg preview" in the file name). Measured result: 0 opaque white pixels; the letter areas have alpha 0. On the blue website header, the letters show through as blue (visible in the reference screenshot). On a dark app background, the letters would appear black or invisible.

### Logo blockers for the app (must be resolved before Phase 03 UI work)

1. Obtain the **original master artwork**: vector (SVG/AI/PDF), or PNG at 1024 px or larger, with real white lettering.
2. The App Store needs a **1024×1024 app icon** with no transparency. The current PNG is 640×390 with a transparent background, so it is not suitable as an icon.
3. Confirm the official app/brand name. The legal pages say "Women's TV", the site title says "Womenstvchannel", and the requested app name is "WomensTVChannel".

## 3. Colour palette

### 3.1 Logo palette (✅ measured from the logo PNG)

| Token (proposed) | HEX | Share of logo | Role in logo |
|---|---|---|---|
| `brand.orange` | **#F48321** | ≈28% | Cloud edge, dominant colour |
| `brand.orangeMid` | **#F7961C** | ≈20% | Cloud mid-tone |
| `brand.amber` | **#FAA619** | ≈10% | Gradient towards the centre |
| `brand.gold` | **#FCB515** | ≈4% | Inner glow |
| `brand.goldHighlight` | **#FDC40A** (peak sample #FEBF0F) | ≈1% | Centre highlight |
| `brand.burnt` | **#C65827** | ≈9% | Woman silhouette and hair |
| `brand.onBrand` | #FFFFFF 🔶 | — | Intended lettering colour (inferred: it shows as white on a white page) |

### 3.2 Website theme palette (✅ Blocksy `--theme-palette-color-*`)

| Var | HEX | Usage (✅ computed in browser) |
|---|---|---|
| palette-color-1 | **#3A5DA5** | Header bar background, button background, link colour |
| palette-color-2 | **#24417C** | Headings colour, button hover, off-canvas menu background |
| palette-color-3 | **#355575** | Body text colour, footer text |
| palette-color-4 | **#102136** | Dark accent / link variant |
| palette-color-5 | **#E7EBEE** | Borders |
| palette-color-6 | **#F3F5F7** | Light surface |
| palette-color-7 | **#F7FAFD** | Page header area / footer background |
| palette-color-8 | **#FFFFFF** | White, footer widget titles, header nav link colour |
| palette-color-9 | **#FFE8DA** | Peach accent (link hover in some contexts) |

### 3.3 Colours used by the custom video widgets (✅)

| Element | Value |
|---|---|
| Page background behind rows | #FFFFFF |
| Row title / "See More" | #000000 |
| Card title gradient | rgba(0,0,0,0.78) → transparent |
| Card shadow | rgba(0,0,0,0.22), hover rgba(0,0,0,0.32) |
| Badge (default) | rgba(0,0,0,0.75) |
| Badge "NEW" | **#E50914** ⚠️ This is the trademark red of a major streaming service. **Do not reuse it in the app.** Use a brand token instead (e.g. `brand.burnt` #C65827, or a new red the owner approves). |
| Video popup scrim | rgba(0,0,0,0.88) |

### 3.4 Unused defaults (do not adopt)

Elementor kit: primary #6EC1E4, secondary #54595F, text #7A7A7A, accent #61CE70. These are Elementor's factory defaults.

## 4. Typography

| Context | Font | Weights | Status |
|---|---|---|---|
| Video row titles (homepage) | **Playfair Display** (Google Fonts) | 700 | ✅ computed |
| Video cards, "See More", All Video page | **Poppins** (Google Fonts) | 300, 400, 600 (700 on badges) | ✅ computed |
| Theme UI (nav, footer, copyright) | System stack (`-apple-system, system-ui, Segoe UI, Roboto, …`) | 400; nav links 600 @ 15px | ✅ computed |
| Theme headings h1–h6 | Theme default stack, 700 | sizes 40/35/30/25/20/16 px, line-height 1.5 | ✅ CSS |
| Theme buttons | 15px, 700, UPPERCASE, radius 150px (pill), min height 62px | ✅ CSS |
| Body text (actually rendered) | Arial, 16px. 🔶 This is caused by the homepage widget's `body{font-family:Arial}` leaking into the page, not a deliberate brand choice. | ✅ computed / 🔶 cause |
| Logo wordmark | Script and serif lettering baked into the PNG; font names ⛔ unknown | ⛔ |
| Elementor kit typography | Roboto / Roboto Slab (defaults, not visibly used) | ✅ CSS, not adopted |

**App recommendation:**
- **Display / section titles:** Playfair Display 700. It is the editorial serif the site already uses for content rows. It is licensed under the SIL Open Font License, so it can be bundled; add the licence file to the app.
- **UI / body:** SF Pro, the system font, with Dynamic Type support. It respects accessibility and needs no bundling.
- Poppins is optional if the owner wants an exact match with the website cards (also OFL).

## 5. Imagery and shape language (✅ observed)

- **Cards:** 2:3 portrait, 16 px corner radius, soft drop shadow, a centred translucent circular play button, and the title on a bottom gradient.
  - ⚠️ The site puts **16:9 YouTube thumbnails** into 2:3 cards, which leaves black letterbox bands (visible in the screenshot).
  - The app should use 16:9 cards or a deliberate poster crop of the `maxres`/`sd` thumbnails.
- **Hero:** a full-width 16:9 video.
- **In-video branding (from the video frames, 🔶):** maroon/red lower-thirds with white uppercase text and the orange logo bug in the top-right corner.
- **Tone of voice (✅ About Us):** warm and inclusive: "celebrate women, their voices, and everyday stories", "fun, masti, and real talk".

## 6. Proposed app design tokens (for Phase 03; values traceable to §3)

```
color.brand.primary        = #F48321   (logo orange)
color.brand.primaryVariant = #C65827   (logo burnt orange)
color.brand.highlight      = #FCB515   (logo gold)
color.accent.navy          = #24417C   (website palette-2)   [optional, pending owner decision]
color.accent.blue          = #3A5DA5   (website palette-1)   [optional, pending owner decision]
color.surface.dark         = system background (dark)        — cinematic default
color.surface.light        = #F7FAFD   (website palette-7)
color.text.secondaryLight  = #355575   (website palette-3)
gradient.brand             = #FDC40A → #F48321 (radial, as in the logo)
radius.card                = 16
font.display               = Playfair Display Bold
font.ui                    = SF Pro (Dynamic Type)
```

All text/background pairs must meet WCAG AA contrast (4.5:1 for body text, 3:1 for large text). Measured ratios:

| Foreground / background | Ratio | Verdict |
|---|---|---|
| White on #F48321 | 2.59 | ❌ fails for text. Use orange for fills and icons only. |
| White on #C65827 | 4.35 | Large text only |
| Black on #F48321 | 8.12 | ✅ |
| #F48321 on #1C1C1E (iOS dark surface) | 6.58 | ✅ good accent in dark mode |
| Black on #FCB515 | 11.76 | ✅ |
| White on #24417C | 9.90 | ✅ |
| White on #3A5DA5 | 6.38 | ✅ |
| #355575 on white | 7.76 | ✅ |
