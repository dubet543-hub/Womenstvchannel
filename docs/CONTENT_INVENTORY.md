# Content Inventory

- **Machine-readable source:** [`docs/data/content_inventory.json`](data/content_inventory.json), generated on 2026-12-03 by `tools/audit/build_inventory.py`.
- **Purpose:** an audit artifact that records what the website publishes today.
- **Do not bundle it in the app or use it as seed data.** The app must load content live (see [API_INTEGRATION.md](API_INTEGRATION.md)).
- **View counts:** the JSON contains a dated view-count snapshot. YouTube policy limits how long such statistics may be stored (30 days), so do not reuse them in the app.

**Legend:** ✅ verified · ⛔ unavailable · 🔶 inferred

## Totals

| Metric | Value |
|---|---|
| Unique YouTube videos referenced by the website | **32** ✅ |
| On the "All Video" page | 31 ✅ |
| On homepage carousel rows | 7 (6 of them also on All Video) ✅ |
| Only on the homepage | 1 (`WpZ1UwZf6s4`) ✅ |
| Homepage hero (featured) | `LucvPR9TwUc` ✅ |
| Embeddable (oEmbed HTTP 200) | 32 / 32 ✅ |
| With publish date | 16 / 32 ✅ (the other 16 ⛔ without the Data API) |
| With non-empty description | 14 / 32 ✅ |
| With duration | 0 / 32 ⛔ |
| Playlists used by the website | 0 ✅ |
| Live streams / Shorts on the website | 0 / 0 ✅ |
| YouTube channels | 2 ✅ |
| Categories holding at least one video | 2 (homepage rows only) ✅ |

## YouTube channels

| Key | Channel | Channel ID | Uploads playlist | Videos on website |
|---|---|---|---|---|
| A | [Women's TV Channel — @womenstvchannel8017](https://www.youtube.com/@womenstvchannel8017) | `UC8ZbQ9zpqhOjYSzqBAIlFBw` | `UU8ZbQ9zpqhOjYSzqBAIlFBw` | 31 |
| B | [Womens Tv channel — @WomensTvchannel-n1z](https://www.youtube.com/@WomensTvchannel-n1z) | `UCLn0CjE28xvfpy_w0KCbLPQ` | `UULn0CjE28xvfpy_w0KCbLPQ` | 1 |

- Every video in channel A's RSS window (its latest 15 uploads) appears on the website.
- Channel A also has a playlist, `PL0g15Jf2vnHMuOjzqDZZ3VBvgduSgNFMt` ("Osho", 1 video `9f3x_oyzcho`), that the **website does not use**.
- 🔶 Channel B (created more recently; first upload 2026-05-10) appears to be the current publishing channel.

## Video list

**Placement codes:**
- **AV#n**: position *n* on [All Video](https://womenstvchannel.com/all-video/).
- **Hero**: homepage hero.
- **Row#n**: position *n* in a homepage carousel row.

**Thumb** is the best thumbnail size confirmed at `https://i.ytimg.com/vi/<id>/<size>.jpg`. `hqdefault` exists for all 32 videos.

| # | YouTube ID | Title (oEmbed) | Ch | Published | Placement | Thumb |
|---|---|---|---|---|---|---|
| 1 | `YVy2jhgsd6I` | Women's TV Channel Promotion Byte By Pooja Jaiswal | A | ⛔ | 20s Show#2, AV#1 | maxres |
| 2 | `LucvPR9TwUc` | SWAPNIL JOSHI | A | ⛔ | **Hero**, 20s Show#1, AV#2 | maxres |
| 3 | `7CyoXmA4hL0` | VJ pratiksha with swapnil joshi and pranali | A | ⛔ | 20s Show#3, AV#3 | maxres |
| 4 | `X0-3xLHjjrs` | Home sweet Home | A | ⛔ | 20s Show#4, AV#4 | maxres |
| 5 | `Bupoz45L4ns` | Tu Tithe Asaawe... Music Director - Dinesh Arjuna | A | ⛔ | 20s Show#5, AV#5 | maxres |
| 6 | `NRlCzEMAXOQ` | Tu Tithe Asaawe | A | ⛔ | 20s Show#6, AV#6 | sd (4:3 source) |
| 7 | `1mTuirUemrk` | Tu Tithe Asaawe... Producer - Ganesh Patil | A | ⛔ | AV#7 | sd |
| 8 | `U1NiNYcN5Yg` | Tu Tithe Asaawe... Actor- Vijay Patkar | A | ⛔ | AV#8 | maxres |
| 9 | `Ucoh6S757Ms` | Tu Tithe Asaawe... directed by Santosh Gayakwad | A | ⛔ | AV#9 | sd |
| 10 | `MEZqdNl4CEo` | MRS NAGPUR TAYARI JEET KI | A | ⛔ | AV#10 | maxres |
| 11 | `YtWtm92B7Rs` | MRS NAGPUR TAYARI JEET KI WITH DR.SUNITA YADAV AND VJ RUTUJA | A | ⛔ | AV#11 | maxres |
| 12 | `nTPzXiQ1fmA` | MRS NAGPUR2018 TAYARI JEET KI | A | ⛔ | AV#12 | maxres |
| 13 | `31Vh7tXDEmE` | MRS.NAGPUR2018 | A | ⛔ | AV#13 | maxres |
| 14 | `A1p3nqlGhVw` | MRS.NAGPUR2018 | A | ⛔ | AV#14 | sd |
| 15 | `5eGNIwAepnQ` | AAROGYADHAM HOSPITAL NAGPUR | A | ⛔ | AV#15 | sd |
| 16 | `mSkMsLk7SIk` | MRS.NAGPUR2018 | A | ⛔ | AV#16 | maxres |
| 17 | `G82h3T5jGPI` | MRS.NAGPUR2018 | A | 2018-10-16 | AV#17 | maxres |
| 18 | `FwcguKnf9Yo` | Mrs.Nagpur 2018 | A | 2018-12-05 | AV#18 | maxres |
| 19 | `ILGtquny8E8` | MRS NAGPUR 2018 | A | 2018-12-05 | AV#19 | maxres |
| 20 | `rR67AxPwHps` | Mrs.Nagpur 2018 | A | 2018-12-06 | AV#20 | maxres |
| 21 | `iiF_iJ5KZzU` | CHAT CORNER :- VJ Rutuja with Marathi Actor Bhushan Pradhan | A | 2018-12-06 | AV#21 | maxres |
| 22 | `Ba926CzuOtg` | VJ Pratiksha with Bhushan Pradhan and Pallavi Patil | A | 2018-12-06 | AV#22 | maxres |
| 23 | `wX4lPKC9vXc` | Mrs India Universe  Dr.Reet Vidhani with VJ Rutuja | A | 2018-12-06 | AV#23 | maxres |
| 24 | `904SZ_S-4MI` | Pallavi Patil | A | 2018-12-08 | AV#24 | sd |
| 25 | `W7YEoUEVgVk` | Bhushan Pradhan | A | 2018-12-08 | AV#25 | sd |
| 26 | `0ytk4rPxkL0` | Fun & masti with Women's by VJ Pratiksha | A | 2018-12-17 | AV#26 | maxres |
| 27 | `lfPcsATD-Tw` | Mrs Nagpur Grand Final | A | 2019-01-29 | AV#27 | maxres |
| 28 | `c5ZVqJcMUkA` | WOMEN'S  TV | A | 2019-03-11 | AV#28 | maxres |
| 29 | `HBWDPEK5X4s` | LONDE JEWELLERS \| JEWELLERY COLLECTIONS \| NEW YEAR \| WOMEN'S TV \| NAGPUR CITY \| | A | 2021-02-06 | AV#29 | maxres |
| 30 | `yAmwWNl2jWw` | Design Inside \| Interior Designer \| NAGPUR \| Women's TV Channel \| BUSINESS \| | A | 2021-02-11 | AV#30 | maxres |
| 31 | `ujJI6dsAcJ8` | ANAGHA BEAUTY CLINIC \|NAGPUR\| SKIN TREATMENT \| HAIR TRANSPLANT \|WOMEN'S TV CHANNEL \| COSMETOLOGISTS | A | 2021-03-05 | AV#31 | maxres |
| 32 | `WpZ1UwZf6s4` | घर घर में है कुछ खास \| VJ Ketaki Mumbai \| Women’s TV Channel | B | 2026-05-10 | Ghar Ghar Mein Hai Kuch Khaas#1 | maxres |

## Categories

| Category | Source | Videos |
|---|---|---|
| Ghar Ghar Mein Hai Kuch Khaas | Homepage row | `WpZ1UwZf6s4` |
| 20s Show | Homepage row | `LucvPR9TwUc`, `YVy2jhgsd6I`, `7CyoXmA4hL0`, `X0-3xLHjjrs`, `Bupoz45L4ns`, `NRlCzEMAXOQ` |
| womens tv fun and masti | Homepage row | — (empty) |
| womens tv talk show | Homepage row | — (empty) |
| Women's Tv Show | Category page `/womens-tv-show/` | — (empty page) |
| Fun and Masti | Category page `/fun-and-masti/` | — (empty page) |
| Inspiring Life | Category page `/inspiring-life/` | — (empty page) |
| Daily Drama | Category page `/daily-drama/` | — (empty page) |
| Blockbuster Of India | Category page `/blockbuster-of-india/` | — (empty page) |
| Talk Show | Category page `/talk-show/` | — (empty page) |
| Documentry | Category page `/documentry/` | — (empty page) |
| Education For All | Category page `/education-for-all/` | — (empty page) |
| Small Web Series | Category page `/small-web-series/` | — (empty page) |
| Short Stories | Category page `/short-stories/` | — (empty page) |

### 🔶 Possible groupings (inferred from titles; not website data)

These may be useful when the content owner assigns real categories. The app must not ship them as data.

- **"Tu Tithe Asaawe" (film promotion), 6 videos:** `NRlCzEMAXOQ`, `Bupoz45L4ns`, `1mTuirUemrk`, `U1NiNYcN5Yg`, `Ucoh6S757Ms`, `Ba926CzuOtg`
- **"Mrs. Nagpur 2018 / Tayari Jeet Ki", 11 videos:** `MEZqdNl4CEo`, `YtWtm92B7Rs`, `nTPzXiQ1fmA`, `31Vh7tXDEmE`, `A1p3nqlGhVw`, `mSkMsLk7SIk`, `G82h3T5jGPI`, `FwcguKnf9Yo`, `ILGtquny8E8`, `rR67AxPwHps`, `lfPcsATD-Tw`
- **Celebrity chat / interviews:** `LucvPR9TwUc`, `7CyoXmA4hL0`, `iiF_iJ5KZzU`, `904SZ_S-4MI`, `W7YEoUEVgVk`, `wX4lPKC9vXc`
- **Business features (sponsored-style):** `5eGNIwAepnQ`, `HBWDPEK5X4s`, `yAmwWNl2jWw`, `ujJI6dsAcJ8`
- **Channel promos:** `YVy2jhgsd6I`, `c5ZVqJcMUkA`

## Not available from any keyless public source

The following fields are unavailable for all videos:

- duration
- exact publish date (for the 16 older videos)
- live / upcoming status
- captions availability
- content rating / made-for-kids flag
- default audio language
- tags

All of them are available from the **YouTube Data API v3** (`videos.list` with `snippet,contentDetails,status,liveStreamingDetails`). See [API_INTEGRATION.md](API_INTEGRATION.md).
