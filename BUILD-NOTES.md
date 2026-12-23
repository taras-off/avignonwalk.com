# avignonwalk.com: build notes

Built 23 December 2026 from the obidosguide.com / dubrovnikwalk.com template.

## Build
`python3 tools/fr_nbsp.py && python3 build.py && python3 tools/qa.py public` (needs `markdown`, `pillow`).
Output `public/` is committed; the Cloudflare Worker `avignonwalk-com` serves it (`wrangler.jsonc`).
8 P0 pages x 6 languages + guides index, 404 and two legal pages per language = 72 HTML files.

## Product
- avignont1: 23 stops, ~1.5 h of audio, EUR 9.99, EN FR ES DE IT RU. No Polish or Portuguese guide, so no such site versions.
- Bokun: experience 1043223, own booking channel "avignonwalk.com" id 466331, UUID 64bba4a3-6e5f-45ce-8fec-ffbaa1a63f6e.
- Other guides sold in the same window: Marseille 1068822, Nice 793018, Lyon 947661 (six languages), Arles 1275385 (EN pages only: the guide exists in English only).
- Sibling link: carcassonnetour.com.
- Stories never auto-play. Do not write that they do. Guide duration = audio length, not visit time.

## Partners
Tiqets (tq_campaign=avignonwalk), GetYourGuide (l14), Booking.com (label=avignonwalk), SNCF Connect via Effiliation (22721666 on FR pages, 22682146 elsewhere). All in PARTNER_LINKS in build.py; use `#tiqets`, `#gyg`, `#booking`, `#sncf` in Markdown.

## Facts: checked 23 December 2026
palais-des-papes.com, avignon-tourisme.com, avignon.fr, orizo.fr, festival-avignon.com. Traveller notes come from the research folder (video diaries) and are always attributed to a traveller. No queue times are published: no reliable source exists.

## Re-check
| When | What |
|---|---|
| February 2027 | Is the free river shuttle back? (pillar, tickets, see, when, transport) |
| April 2027 | Festival programme (9 April), Palais works finished? web app or new system |
| June 2027 | Rocher des Doms phase 2 finished? (pillar, guide page, see, when) |
| July 2027 | Orizo fares and timetable, parking summer rates |
| August 2027 | New palace prices (last change: 1 August 2026) |
| November 2027 | Winter hours table for 2027-28, Millevin date |

## Analytics
Page code calls Zaraz (consent language, events) but Zaraz itself is configured in Cloudflare, not here.
