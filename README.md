# Cathy-epg

## Project

**Cathy-epg** publishes an XMLTV programme-metadata subscription assembled exclusively from broadcaster websites and normal public programme guides of authorised television providers. It does not use EPGshare, epg.pw, IPTV playlists, third-party EPG mirrors, stream URLs, accounts, session replay, geographical bypasses, or access-control workarounds.

> The repository contains metadata only. It does not publish playback links, credentials, cookies, or empty placeholder channels.

The Chinese version of this document is available as [README-CN.md](README-CN.md). The **actual currently published names and XMLTV IDs** for this scope update are generated from the release snapshot in [CHANNELS.md](CHANNELS.md).

Telegram group: https://t.me/garysclub

## Subscription and data files

The subscription URL remains unchanged:

```text
https://raw.githubusercontent.com/waastudios/Cathy-epg/master/data/epg.xml.gz
```

| File | Purpose |
| --- | --- |
| `data/epg.xml.gz` | Gzip-compressed XMLTV subscription file. |
| `data/epg.xml` | Uncompressed XMLTV file for inspection. |
| `data/current_week.jsonl` | Normalised current programme snapshot. |
| `data/status.json` | Per-source collection result and output totals. |
| `CHANNELS.md` | Generated display-name and XMLTV ID inventory for the published snapshot. |

Every XMLTV `display-name` is the provider’s official channel name unless an explicit user-approved normalisation applies. For Sky Germany, a terminal `HD` is removed while `UHD` is retained. The generated [CHANNELS.md](CHANNELS.md) inventory appends `(T)` to identify channels whose programme titles are translated into English; the XMLTV `display-name` remains the official provider name. Stable XMLTV IDs normally follow `<provider>.<channel-id>`; Sky Documentaries uses the user-designated stable ID `ee_uk.352`, and Sky Germany uses the Sky channel number as `sky_de.<number>`.

## Current coverage and enforced scope

| Market | Published services | Official source |
| --- | --- | --- |
| Malaysia | Astro: 23 explicitly allow-listed sports channels | [Astro Content Guide](https://www.astro.com.my/content/channels) |
| Hong Kong | now TV: 29 explicitly allow-listed sports channels, plus ViuTV and ViuTVsix | [now TV Guide](https://nowplayer.now.com/tvguide) and [official Chinese channel directory](https://nowplayer.now.com/channels?lang=zh&filterType=all) |
| Taiwan | ELTA: 14 sports channels — 愛爾達體育1–4台 and 愛爾達體育MAX1–10台 | [ELTA OTT channel guide](https://eltaott.tv/channel/) |
| Germany | 29 Sky Sport and Sky Sport Bundesliga channels, including UHD | [Telekom MagentaTV](https://www.magenta.tv/) public programme guide |
| Sweden | 13 V Sport services, including V Sport UltraHD | [Allente TV Guide](https://www.allente.se/tv-guide/) |
| Norway | TV Norge, REX, FEM, Eurosport Norge, Eurosport 1 | [Allente Norway TV Guide](https://www.allente.no/tv-guide/) |
| United Kingdom | Selected Sky Sports, TNT Sports, BBC, ITV, Channel 4 and Sky Entertainment services | [EE TV Player Live TV Schedule](https://player.ee.co.uk/#/livetv/schedule) |
| United Kingdom | Sky Sports Ultra HD 1 and 2, Premier Sports 1 and 2 | [Virgin Media TV Go Guide](https://virgintvgo.virginmedia.com/en/epg/initial) |
| Romania | Digi 4K | [Digi 4K](https://www.digi4k.ro/) |
| Serbia | Eurosport 1, Eurosport 2 and Eurosport 4K | [SBB / EON Public EPG](https://epg.sbb.rs/) |
| Poland | Eurosport 1–4 and Eleven Sports 1–4 (titles translated to English) | [Player.pl](https://player.pl/) public EPG API |
| France | CANAL+ main channel and CANAL+ FOOT (titles translated to English) | [Canal+ official EPG API](https://www.canalplus.com/programme-tv/) |
| Canada | Love Nature, Travelxp 4K and TSN 1–5 | [TELUS TV+ guide](https://telustvplus.com/#/guide) |
| United States | Tennis Channel 2 | [Peacock channel guide](https://www.peacocktv.com/channels/tennis-channel-2/8969135442586836117) |
| United States | CBS Sports Golazo Network | [Pluto TV guide](https://pluto.tv/us/live-tv/golazo-network) |
| United States | NBC Sports Bay Area, Boston, Philadelphia and California, Tennis Channel and Universo | [EPGShare US guide](https://epgshare01.online/epgshare01/epg_ripper_US2.xml.gz) |
| United States | Telemundo 51 (Miami), NBC 4 New York, NBC 4 Los Angeles and NBC Bay Area | [EPGShare US locals guide](https://epgshare01.online/epgshare01/epg_ripper_US_LOCALS1.xml.gz) |
| United States | USA Network East | [Sling TV](https://www.sling.com/) |
| United States | USA Network West | [USA Network](https://www.usanetwork.com/) |
| United States | ESPN, ESPN2, ESPNEWS and ESPNU | [ESPN Watch schedule](https://www.espn.com/watch/schedule) |

### Sky Germany via MagentaTV

The Germany scope is limited to the 29 current Sky Sport and Sky Sport Bundesliga services that MagentaTV’s anonymous public production guide exposes. The collector dynamically reads MagentaTV’s official channel directory on every refresh, requires all mapped services to return programme records, and exports the user-designated Sky channel-number IDs `sky_de.201`–`sky_de.230` (with no published channel 208). Each German programme title is translated to English through the tiered pipeline described below; a title that cannot be translated skips that single programme instead of failing the Sky source. Sky Austria services are not published because the current public directory does not expose an unambiguous matching set.

### EE Sky Entertainment selection

The EE scope includes **Sky Mix, Sky Arts, Sky Witness, Sky Atlantic, Sky One, Sky Comedy, Sky Sci-Fi, Sky Crime, Sky Documentaries, Sky History, and Sky Nature**. Where EE presents parallel versions, Sky Mix and Sky Arts use the DVB/television service; the others use the standard-definition primary service. HD, +1, accessibility, and other duplicate mirrors are not published. The exact IDs and display names are in [CHANNELS.md](CHANNELS.md).

**ESPN, ESPN2, ESPNEWS and ESPNU** are published as `ESPN.us`, `ESPN2.us`, `ESPNEWS.us` and `ESPNU.us` from ESPN's official Watch Graph API, the backend behind espn.com/watch/schedule, queried anonymously by UTC date with seven days of rolling coverage. The API returns stable per-programme start and end times for all four linear networks — cross-checked against the website's own schedule listings — replacing the earlier evaluation note that no compliant guide existed. Programme titles arrive in English and are published as-is. A day that still fails after retries is skipped and recorded rather than dropping all four channels.

**Eurosport 1, Eurosport 2 and Eurosport 4K** are published from Serbia’s normal anonymous SBB Public EPG as `eurosport.1`, `eurosport.2` and `eurosport.4k`. The source provides a channel directory plus programme titles, start times, and end times. Each Serbian source title is converted to English through the tiered pipeline described below; a title that cannot be translated skips that single programme instead of failing the SBB source.

**Love Nature**, **Travelxp 4K** and **TSN 1–5** are published from Canada’s TELUS TV+ (Optik TV) official web guide as `telus.713`, `telus.716` and `telus.900`–`telus.904`. The guide’s public AVS API is queried anonymously (production first, QA fallback); channels are matched by their official names, and TSN’s regional blackout variants are never used. Programme titles arrive in English and are published as-is.

**Tennis Channel 2** is published from Peacock’s official BFF channel guide as `TC2.us`. The guide is queried anonymously with the Sky OTT platform headers Peacock’s own clients send; no account is required. The API accepts a start time only within one day in the past to two days in the future and returns roughly 30 hours per call, so the collector stitches four staggered windows (about four days of rolling coverage) instead of a single 7-day pull. Programme titles arrive in English and are published as-is.

**CBS Sports Golazo Network** is published from Pluto TV’s official guide API as `GolazoNet.us`. Pluto TV is Paramount’s own free streaming platform and carries the channel as “Golazo Network”; its guide API is queried anonymously in 24-hour windows. (Paramount+’s own apps-api guide is not usable here: it rejects anonymous requests.) Pluto publishes full per-programme detail only about one to two days ahead; beyond that it publishes whole-day “Golazo Network” blocks, which are reproduced as-is. Programme titles arrive in English and are published as-is.

**NBC Sports Bay Area, NBC Sports Boston, NBC Sports Philadelphia and NBC Sports California** are published as `NBCSpBay.us`, `NBCSpBos.us`, `NBCSpPhilly.us` and `NBCSpCali.us`. On Peacock the four networks are paid add-ons whose guide data is not exposed to anonymous queries (checked against the official guide API, the website and the sitemap), so, as a deliberate exception to this project’s official-source rule, their schedules are taken from EPGShare’s US2 XMLTV file, which is regenerated daily with about four days of rolling coverage. Each network uses its main feed (the HD feed; California has no HD feed in the file, so its SAT feed is used); Outer Market blackout variants and Plus overflow feeds are excluded. Programme titles arrive in English and are published as-is.

**Tennis Channel** is published as `TC.us`. Peacock’s official guide carries only Tennis Channel 2, and the channel’s own website exposes only the current and next programme through its public API — the full listings are not published there — so, as a further deliberate exception, its schedule is taken from the same EPGShare US2 XMLTV file. That feed carries Gracenote data and was cross-checked minute-for-minute against the official website’s current and next entries before adoption. Programme titles arrive in English and are published as-is.

**Universo** is published as `Universo.us`. The NBCUniversal Spanish-language entertainment network is not carried in Peacock’s anonymous official guide either, so, under the same deliberate exception, its schedule is taken from the same EPGShare US2 XMLTV file. Each Spanish source title is converted to English through the tiered translation pipeline described below (a title that cannot be translated skips that single programme), and the channel carries a (T) mark in [CHANNELS.md](CHANNELS.md).

**Telemundo 51 (Miami), NBC 4 New York, NBC 4 Los Angeles and NBC Bay Area** are published as `WSCV.us`, `WNBC-NY.us`, `WNBC-LA.us` and `KNTV.us`. All four are local stations that do not appear in Peacock’s anonymous official guide (which carries only national linear channels), so, as a further deliberate exception to this project’s official-source rule, their schedules are taken from EPGShare’s US_LOCALS1 XMLTV file, which is regenerated daily with about four days of rolling coverage. Telemundo 51’s Spanish programme titles are converted to English through the tiered translation pipeline described below (a title that cannot be translated skips that single programme), and the channel carries a (T) mark in [CHANNELS.md](CHANNELS.md); the other three stations’ titles arrive in English and are published as-is.

**USA Network East** is published as `usanetwork.east.us` from Sling TV’s official CMS guide (the same data source the Sling TV Kodi add-on reads): the channel list is resolved from Sling’s published channel summary, and the national USA Network feed (USAHD) is collected in 24-hour windows with seven days of rolling coverage. **USA Network West** is published as `usanetwork.west.us` from USA Network’s own website guide (Gracenote/TMS station 11208, “USA Network (Pacific)”), queried by UTC date with seven days of rolling coverage; it is the Eastern feed timeshifted by three hours. Programme titles arrive in English and are published as-is.

**愛爾達體育1–4台 and 愛爾達體育MAX1–10台** are published as `elta.101`, `elta.105`, `elta.110`, `elta.115` and `elta.540`–`elta.549` from ELTA OTT’s official programme guide. The guide is published as one static JSON file per day on ELTA’s own CDN, queried anonymously with no account; each file covers that day from 23:30 the previous day, and the published horizon runs seven days ahead. Display names use the official Chinese channel names, and programme titles are Chinese and are published as-is, like the now TV Hong Kong channels. The Max channels publish a placeholder entry outside live-event hours, which is reproduced as-is.

### Poland via Player.pl

**Eurosport 1, Eurosport 2, Eurosport 3, Eurosport 4 and Eleven Sports 1–4** are published from Poland’s TVN Player.pl anonymous public EPG API. The user-designated XMLTV IDs are `eurosport1.pl`, `eurosport2.pl`, `eurosport3.pl`, `eurosport4.pl`, `ElevenSp.1`, `ElevenSp.2`, `ElevenSp.3` and `ElevenSp.4`. Each Polish source title is converted to English through the tiered pipeline described below (curated Polish sports-term mapping, then the translation memory, then online services); a title that cannot be translated skips that single programme instead of failing the Player.pl source. In [CHANNELS.md](CHANNELS.md) these eight channels carry a (T) mark to indicate their guides are translated into English.

### France via the official Canal+ API

**CANAL+** (main channel) and **CANAL+ FOOT** are published from the official Canal+ EPG API as `canal+.fr` and `foot+.fr`. A fresh token is fetched from the authenticate endpoint on every run because hard-coded tokens are rejected; the API is aggressively rate-limited, so requests are paced 90 seconds apart and retried. Each French source title is converted to English through the tiered pipeline described below (curated French mapping, then the translation memory, then online services); a title that cannot be translated skips that single programme instead of failing the source. Only the official API is used, no third-party fallback. In [CHANNELS.md](CHANNELS.md) both channels carry a (T) mark to indicate their guides are translated into English.

### English translation

Programme titles from non-English markets (Swedish, Norwegian, German, Romanian, Serbian, Polish, French, Spanish) are published in English; Chinese titles from now TV Hong Kong and ELTA Taiwan are kept as-is. Translation runs inside each collector in three tiers:

1. **Version-controlled exact mapping** in `src/epg_tool/sources.py` — curated deterministic rules per source.
2. **Persistent translation memory** in `src/epg_tool/translation_cache.json` — every online translation is recorded here, so results are stable, auditable, and reused without another network call. The daily workflow commits this file, so the memory grows over time.
3. **Online translation services** (Google, then MyMemory) for titles the first two tiers do not cover.

A title that no tier can translate skips that single programme (recorded in `data/status.json` under the provider’s `notes`) instead of failing the whole source, so one new title can never wipe out a channel’s guide.

## Refresh and validation

The GitHub Actions workflow in `.github/workflows/refresh-epg.yml` runs daily at **19:00 UTC**, which is **03:00 China Standard Time (UTC+8) on the following calendar day**. It runs `epg collect --days 7` across **every configured official channel source**, writes the complete snapshot and XMLTV files (`data/epg.xml` and `data/epg.xml.gz`), and commits only when the results change. If an official source is temporarily unavailable, the workflow records that failure in `data/status.json` rather than substituting third-party data.

A current release is considered valid only when `data/epg.xml.gz` decompresses exactly to `data/epg.xml`, all XMLTV channel display names are official names, the Astro, now TV and ELTA channel IDs are within their explicit allow-lists (now TV: the sports allow-list plus the user-designated ViuTV and ViuTVsix; ELTA: the fixed 14-channel list of Sports 1–4 and Sports Max 1–10), and prohibited US provider IDs are absent.

## Local use

Python 3.11 or newer is required.

```bash
python -m pip install -e .
epg collect --days 7
epg search "Premier League" --provider now_hk --channel 611
```

### Three-day programme preview

The published snapshot retains up to seven days of official scheduling data. The `preview` command presents **today, tomorrow, and the day after tomorrow** in China Standard Time by default; use `--day` to show one of those three days and the standard provider/channel filters to narrow the result.

```bash
epg preview
epg preview --day tomorrow --provider allente_se --channel 50048
```

For Serbia’s SBB Eurosport schedules, titles are converted during collection using a version-controlled local Serbian-to-English mapping and controlled rules. Daily refreshes do not call an online translation service, so translation does not add network latency.

## Changelog

- **2026-12-14** — Added Eleven Sports 2 (`ElevenSp.2`), Eleven Sports 3 (`ElevenSp.3`) and Eleven Sports 4 (`ElevenSp.4`) from the same Player.pl public EPG API as Eleven Sports 1 (live IDs 57603, 57605 and 113229, confirmed against Player.pl’s own channel list). Polish titles go through the same translation pipeline and carry the (T) mark in CHANNELS.md.
- **2026-12-14** — Fixed Sky Sports F1 (`ee_uk.424`) dropping out of the guide during Sky’s seasonal rename to Sky Sports Darts (PDC World Darts Championship, every December). The tvguide.co.uk collector now accepts both “Sky Sports F1 HD” and “Sky Sports Darts HD” as titles for channel 424; the published channel name stays Sky Sports F1 year-round. Verified live: 45 programmes over two days collected under the Darts title.
- **2026-12-04** — Added USA Network West (`usanetwork.west.us`) from USA Network’s own website guide (Gracenote/TMS station 11208, “USA Network (Pacific)”), queried by UTC date with seven days of rolling coverage; verified against the Eastern feed as an exact three-hour timeshift. The Eastern feed’s ID is renamed from `usanetwork.us` to `usanetwork.east.us` (Sling TV source unchanged). The same refresh also restored Astro Badminton 2 (`astro.816`), absent from the previous inventory. Total: 198 → 200 channels.
- **2026-11-17** — Added ESPN, ESPN2, ESPNEWS and ESPNU (`ESPN.us`, `ESPN2.us`, `ESPNEWS.us`, `ESPNU.us`) from ESPN's official Watch Graph API (the backend behind espn.com/watch/schedule), queried anonymously by UTC date with seven days of rolling coverage. The new section sits between USA NBC (EPGShare) and USA Pluto TV / Peacock in CHANNELS.md. The endpoint briefly returned 503 for 2026-11-21 during the first full refresh and recovered within minutes; the collector retries each day and skips a day that still fails instead of dropping all four channels. Total: 192 → 198 channels (the same refresh also restored Astro 813 and Travelxp 4K `telus.716`, both absent from the previous inventory).
- **2026-11-13** — Added 14 ELTA Taiwan sports channels (`elta.101`, `elta.105`, `elta.110`, `elta.115`, `elta.540`–`elta.549`) from ELTA OTT’s official daily programme JSON on its own CDN, queried anonymously. Display names use the official Chinese channel names and Chinese programme titles are published as-is, like the now TV Hong Kong channels. Pet Sports is excluded at the user’s request. The new section sits between now TV Hong Kong and Sky Germany in CHANNELS.md. Total: 178 → 192 channels.
- **2026-10-29** — Added Premier Sports 1 (`virgin_uk.1761`) and Premier Sports 2 (`virgin_uk.1961`) from the official Virgin Media TV Go guide. The two channels are absent from EE TV Player’s anonymous guide, so they are collected through the existing Virgin Media source (logical channels 528/529, HD); programme titles arrive in English and are published as-is.
- **2026-11-07** — Fixed a second translation leak class: country/city names in source spelling (Swedish “Mexiko”/“Brasiliens”/“Qatars”, Serbian “Njujork”/“Sidnej”) and ASCII-only EPG vocabulary (Polish “sesja treningowa”, “Legendy”, “Najlepsi bramkarze”; Serbian “Atletika”, “maraton”, “Vrhunci”, “sezone”) carry no diacritics, so the 2026-10-18 English-output gate was blind to them. The gate’s per-language residual lists now cover source-spelled place names and the missing vocabulary; the Allente Sweden, SBB and Player.pl exact maps translate the recurring titles (Mexico/Brazil/Qatar GPs, “Studio with Football Pool” instead of the memorised “Ironing Tip”, “Bundesliga Legends”, “Semi-finals” instead of “1 2 finals”); 11 poisoned/stale translation-memory entries were removed. Verified live for Allente Sweden (811 programmes, 0 flagged) and SBB (169, 0 flagged); Player.pl live verification was blocked by two API timeouts, unit tests pass.
- **2026-10-27** — Removed 8 now TV sports channels that have stopped airing: Now Sports 4K 3 (613), Now Sports 英超6台 (626), 英超7台 (627), beIN SPORTS 5 (645) and 6 (646), Now Sports 651/652, and Now Sports Plus (680). Evidence: 10 weekly snapshots from 2026-08-26 to 2026-10-27 show zero real programmes for the first seven (only the “請留意下場播映賽事” filler all week), and Now Sports Plus went from a full schedule on 2026-08-26 to zero for 8 straight weeks; beIN SPORTS 4 (644) is kept because it aired live UEFA overflow matches in September and October. Sports allow-list: 37 → 29.
- **2026-10-27** — Added ViuTV (`viutv`) and ViuTVsix (`viutv6`) from Hong Kong now TV’s official guide, as user-designated additions alongside the 37-channel sports allow-list (which is unchanged). Display names follow now TV’s official directory (ViuTV on 099, ViuTVsix on 096); programme titles are published as-is, like the other now TV channels.
- **2026-10-27** — Moved the USA Network inventory entry into the USA Pluto TV / Peacock section (source unchanged: Sling TV).
- **2026-10-27** — Removed Telemundo Deportes Ahora (`TDA.us`) from the Peacock source. Pluto TV was also checked for a USA Network equivalent before keeping the Sling TV source: Pluto’s 442-channel lineup contains no USA Network channel, and its closest single-franchise channels (Law & Order, Dateline 24/7, Universal Crime, NBC Sports NOW) do not match USA Network’s multi-franchise schedule in the same 24-hour window, so USA Network stays on Sling TV.
- **2026-10-27** — Added USA Network (`usanetwork.us`) from Sling TV’s official CMS guide: the national USA Network feed (USAHD) is resolved from Sling’s published channel summary and collected in 24-hour windows with seven days of rolling coverage. Programme titles arrive in English and are published as-is.
- **2026-10-22** — Renamed NBC 4 New York’s XMLTV ID from `WNBC.us` to `WNBC-NY.us`, and added NBC 4 Los Angeles (`WNBC-LA.us`) and NBC Bay Area (`KNTV.us`) from the same EPGShare US_LOCALS1 XMLTV file. The US_LOCALS1 exception now covers four local stations; about four days of rolling coverage. The two new stations’ titles arrive in English and are published as-is. Also added Universo (`Universo.us`) from EPGShare’s US2 file, its Spanish titles translated to English through the tiered pipeline. The CHANNELS inventory now lists the NBC (EPGShare) section in a fixed order: NBC 4 New York, NBC 4 Los Angeles, NBC Bay Area, Telemundo 51, Universo, then the four NBC Sports networks.
- **2026-10-21** — Added Tennis Channel (`TC.us`) from EPGShare’s US2 XMLTV file. Peacock’s guide carries only Tennis Channel 2, and the channel’s own website publishes only current/next programme data through its public API, so EPGShare is used as a deliberate exception for this channel as well; the feed’s Gracenote data was verified against the official website’s current/next entries, about four days of rolling coverage, titles published as-is.
- **2026-10-18** — Fixed mixed-language programme titles on the translated channels (notably Eurosport via SBB and Player.pl): every translation tier — the curated maps, the persistent translation memory and the online services — is now checked by a deterministic English-output gate, so a result that still carries source-language wording (Serbian "Svetska turneja", Polish "Skoki narciarskie", …) falls through to the next tier or is skipped instead of being published or memorised. The Serbian and Polish Eurosport maps were extended (World Tour, Olympic Games, Hall of Fame, ski jumping, athletics, …) and 13 stale memory entries that had memorised untranslated titles were removed.
- **2026-10-16** — Added Astro Badminton 2 (`astro.816`) to the Astro sports allow-list (now 23 channels). It is Astro’s ad hoc channel for concurrent live badminton matches; a check against the official directory also confirmed no renames or removals among the existing 22 Astro sports channels.
- **2026-10-17** — Added Miami’s Telemundo 51 (`WSCV.us`) and NBC 4 New York (`WNBC.us`) from EPGShare’s US_LOCALS1 XMLTV file. Local stations are absent from Peacock’s anonymous official guide, so EPGShare is used as a deliberate exception for these two channels as well; about four days of rolling coverage. Telemundo 51’s Spanish titles are translated to English through the tiered pipeline; NBC 4 New York’s titles are published as-is.

- **2026-10-16** — Added the four NBC Sports regional networks (`NBCSpBay.us`, `NBCSpBos.us`, `NBCSpPhilly.us`, `NBCSpCali.us`) from EPGShare’s US2 XMLTV file. The networks are Peacock add-ons whose official guide is not available anonymously, so EPGShare is used as a deliberate exception for these channels; main feeds only, about four days of rolling coverage.
- **2026-10-16** — Fixed Travelxp 4K (`telus.716`) returning no programmes: the TELUS TV+ collector now falls back per channel instead of picking one environment for the whole lineup. The channel could not be matched in the production guide listing, so it silently stayed empty whenever production answered; any channel missing (or failing) in production is now filled from the QA environment, whose listing carries it as "Travel XP 4K" (call sign TXP4KHDR) with a full 7-day schedule.
- **2026-10-15** — Added Telemundo Deportes Ahora (`TDA.us`) from Peacock's official BFF channel guide, collected anonymously in the same pass as Tennis Channel 2. The channel's Spanish programme titles are converted to English through the tiered translation pipeline; a title that cannot be translated skips that single programme.
- **2026-10-14** — Added CBS Sports Golazo Network (`GolazoNet.us`) from Pluto TV's official guide API, queried anonymously in 24-hour windows. Pluto TV is Paramount's own free streaming platform (Paramount+'s own apps-api guide rejects anonymous requests, so it cannot be used). Pluto publishes full programme detail about one to two days ahead; later days carry its published whole-day "Golazo Network" blocks.
- **2026-10-14** — Added TSN 1–5 (`telus.900`–`telus.904`) from the TELUS TV+ official guide; channels are matched by official name (space/case-insensitive, which also makes Travelxp 4K matching robust against the guide's "Travel XP 4K" spelling) and TSN's regional blackout variants are excluded. Added Tennis Channel 2 (`TC2.us`) from Peacock's official BFF channel guide, queried anonymously; the API's rolling window (start time within −1/+2 days, ~30 hours per call) is stitched from four staggered calls for about four days of coverage. Also fixed the channel-inventory generator: the Canada section was missing from the section order, so TELUS channels never rendered in CHANNELS.md.
- **2026-10-12** — Added Canada coverage: Love Nature (`telus.713`) and Travelxp 4K (`telus.716`) from the TELUS TV+ (Optik TV) official web guide's public AVS API, queried anonymously (production first, QA fallback). Titles arrive in English and are published as-is. Removed Poland's CANAL+ 4K ULTRA HD (`canal+4k.pl`) and the SBB European Travel XP feed (`travelxp.eu`); Travelxp 4K on TELUS replaces the SBB feed.
- **2026-09-29** — Restored both France Canal+ channels from the official Canal+ EPG API as `canal+.fr` (CANAL+) and `foot+.fr` (CANAL+ FOOT), 7 days each. A fresh token is fetched from the authenticate endpoint on every run (hard-coded tokens are rejected); the API is aggressively rate-limited so requests are paced 90 seconds apart with retries. French titles are converted to English through the tiered translation pipeline and marked (T) in CHANNELS.md. Only the official API is used, no third-party fallback.
- **2026-09-28** — Added Travel XP (European feed) from the SBB Public EPG as `travelxp.eu`. Titles arrive in English and are published as-is, marked (T) in CHANNELS.md.
- **2026-09-28** — Added Poland coverage: Eurosport 1–4 and Eleven Sports 1 from the Player.pl public EPG API, with user-designated XMLTV IDs `eurosport1.pl`, `eurosport2.pl`, `eurosport3.pl`, `eurosport4.pl` and `ElevenSp.1`. Polish titles are translated to English through the tiered pipeline and marked (T) in CHANNELS.md.

## References

[1]: https://ee.co.uk/help/tv-sport/ee-tv-channel-guide "EE TV Channel Guide"
[2]: https://player.ee.co.uk/#/livetv/schedule "EE TV Player — Live TV Schedule"
[3]: https://www.astro.com.my/content/channels "Astro Content Guide"
[4]: https://nowplayer.now.com/tvguide "now TV Hong Kong — TV Guide"
[5]: https://virgintvgo.virginmedia.com/en/epg/initial "Virgin Media TV Go — Guide"
