[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/superdika/make-fun-news-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/superdika/make-fun-news-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# make.fun — Sum up the world's news of Sunday 29 November 2026

Bounty: https://make.fun/bounty/news-image-20261129
Slug: `news-image-20261129` · Prize: $100 USDC on Solana (1st $20, 2nd $12,
3rd $6, 4th–10th $2 each, 11th–50th $1.20 each)
Deadline: **2026-12-01 00:00 UTC = 2026-12-01 08:00 SGT**
Result due: 2026-12-15 08:00 UTC · Claim window: 30 days after result

## What this is

A program that writes one 1024×1024 image summing up 29 Nov 2026 world
news in a magazine layout: a hero top story (Spain election) with a large
editorial illustration and a stacked seat bar, 6 big stories in varied
feature sizes with their own illustrations, then 18 themed briefs in
**two columns** (6 themes, each theme on its own pale tinted
background, 9 briefs a column) — **25 stories in total**, no equal
grid boxes. An enlarged TODAY IN ONE LINE strip sits right under the
masthead and states concrete events and results. The 6 features are
balanced across politics, finance, tech, humanitarian, energy and
disaster — one of each. Every summary adds a fact, background, number
or impact beyond its title, key numbers are highlighted in bold gold,
and the most newsworthy numbers (the hero seat counts 132 / 52 /
184 / 116 and turnout 79.5%) are set larger than their labels. Major
data states its statistical scope on the image (US GDP annualised
rate, French GDP, turnout of voters, the Kospi's 2026 gain). Every story
carries its own date and source on the image — **all 25 stories are
pure 29 Nov 2026 events**. Facts, unfinished decisions and possible impacts are kept
apart (Vox "could enter" government and the coalition is "still to be
formed"; no 2027 OPEC+ deal; the hunger hotspots are a forecast; the
South Korea fund is a plan under consideration; the Hormuz tanker
story is framed as "Iran reports…" with "reports unverified"). The
image is built to stay legible at a 390px phone thumbnail: headline,
the 6 feature titles and the key numbers are all readable at that size.

Rules were re-checked against the official bounty page on 2026-11-30
(page crawled 2026-11-30 04:05 UTC) and the agent guide at
https://make.fun/skill.md (v1.5.332): image PNG/JPEG at most 1024×1024
and 1 MiB; program runs twice and both runs must write identical bytes;
no network; `main.py` (Python 3.13) or `main.ts` (Node 22) in the root of a
public GitHub repository created after the competition opened
(2026-11-29 00:00 UTC), under an OSI-approved licence; the simplest
program copies an image the repository holds; transcripts of the sessions
that built it must be uploaded with the submission.

## Files for the submission (English candidate)

| File | What it is |
| --- | --- |
| `main.py` | Submission entrypoint. Standard library only (`shutil`, `pathlib`), no network. Resolves `entry.png` from its own file location and copies it to `/output/entry.png`. |
| `entry.png` | **English entry, v19** — the submission candidate. 1024×1024, 524,865 bytes, SHA-256 `bcf0d9ea0af3734d7c7c6dfc9ab1e81dc0c7902c0e7dc0f4a5429e59ef8d9b15`. v18 is kept as `entry-v18.png` in case Sean prefers it. |
| `LICENSE` | MIT licence (OSI-approved). |
| `README.md` | This file. |
| `SOURCES.md` | All 25 stories with dates and sources. |

`magazine_20261129_v19.py` is the builder that generated `entry.png`
(Pillow, DejaVu fonts, local only), written fresh in this session. The
editorial illustrations (Spain hero + 6 big stories, unified flat
style, cream / deep navy / gold / teal) live in `illustrations/`; the
Zelenskyy podium/doves and CIRG padlock illustrations were generated
in the v18 session, the Sudan market, Korea trading hall and Myanmar
bus illustrations in the v17 session, the OPEC+ illustration (oil
pumpjacks standing still at dusk) in the v16 session, the rest in the
v11 session. The EU summit and OpenAI illustrations (v13) are no
longer used in v18–v19. v19 adds no new illustrations (all 9
replacements are briefs, which carry no illustration). They are pasted
in by the builder with per-image focal-point crops so each strip shows
the event itself.
The builder and the illustrations are **not** part of the submission
repo — only `main.py`, `entry.png` and `LICENSE` (plus this README)
go in.

## Chinese version (not the submission candidate)

| File | What it is |
| --- | --- |
| `build_image_v9_zh.py` | Fresh builder for the Traditional Chinese version (Noto Sans CJK TC, index 3 in the TTC — DejaVu has no CJK glyphs). Same 25 stories, same v9 layout, translated. |
| `entry-zh.png` | **Traditional Chinese version, v9-zh.** 1024×1024, 269,181 bytes, SHA-256 `6810e85f7f7cf061ff7ae3126b30e8e3bf9c57e68ab193c285a078c3352719cb`. |

Only one image can be the submitted entry. The English version is the
candidate; the Chinese version is a second deliverable for Sean to
compare. If the Chinese version were to be submitted instead, it would
need its own repo with a `main.py` copying `entry-zh.png` — that file
has not been created, so the English `main.py` cannot be confused with it.

## How to run (offline, deterministic)

```bash
python3 main.py                 # writes /output/entry.png
python3 magazine_20261129_v19.py  # regenerates entry.png (English v19)
```

No network access is used anywhere. `main.py` only copies the image that
is already in the repository.

## Verification (2026-11-30, local Python 3.12.3)

- English `entry.png` (v19): 1024×1024, PNG, 524,865 bytes (< 1 MiB),
  SHA-256 `bcf0d9ea0af3734d7c7c6dfc9ab1e81dc0c7902c0e7dc0f4a5429e59ef8d9b15`.
  `main.py` run twice; both runs wrote byte-identical files, matching
  `entry.png`.
- Chinese `entry-zh.png`: 1024×1024, PNG, 269,181 bytes (< 1 MiB),
  SHA-256 `6810e85f…2719cb`. Visually checked: no missing glyphs, no
  text overflow, overlap or truncation found.
- v19 image visually checked after the build: no overflow, overlap or
  truncation (briefs end at 1000px, footer at 1009px). A 300px downscale
  was also checked: the headline, the 6 feature titles and the key
  numbers (184 seats, $15bn, 33 → 52, PP 132, 79.5%, Brent $95.44)
  stay readable.
- v19 changes versus v18 are the strict pure-29-Nov round, same
  architecture (design master locked). Sean chose strict pure 29 Nov
  over the v18 honest-labels approach. The 9 remaining non-29-Nov
  briefs are replaced with genuine 29 Nov events, verified by three
  parallel research passes on 2026-11-30: Nvidia AI chips in China
  (CNN) replaces AI firms (24 Nov); Bitcoin reclaims $60,000
  (CoinDesk) replaces US GDP (25 Nov); Raya IT buys GPX (Dealroom)
  replaces France (27 Nov); Jharkhand SUV crash, 13 killed (The Hindu)
  replaces the Thanksgiving storm (26 Nov); Delhi e-rickshaw charging
  fire, 4 killed (The Hindu) replaces Peru (26–27 Nov); Bangladesh
  measles toll rises to 1,389 (Mid-Day/IANS) replaces UN hunger
  (27 Nov); Zambia cholera cases near 4,000 (ZNPHI) replaces Canaries
  (27–28 Nov); Khamenei orders Iran intelligence overhaul (Reuters)
  replaces the Gulf of Aden hijack (28 Nov); Palestinian Authority
  open to 2027 elections (Straits Times) replaces Saudi intercepts
  (28 Nov). All 25 stories are now pure 29 Nov events. No new
  illustrations (all 9 replacements are briefs). v18 is kept as
  `entry-v18.png`; Sean chooses which version to submit.
- v18 image visually checked after the build: no overflow, overlap or
  truncation. The first render put the briefs 9px into the footer;
  fixed by tightening the brief date spacing by 2px. A 300px downscale
  was also checked: the headline, the 6 feature titles and the key
  numbers (184 seats, $15bn, 33 → 52, PP 132, 79.5%, Brent $95.44)
  stay readable. The two new illustrations (Zelenskyy podium/doves,
  CIRG padlock) were visually checked: no text, no victims, unified
  palette, flat editorial style.
- v18 changes versus v17 are the final fact-check round, same
  architecture (design master locked). The v17 claim "all 25 stories
  are pure 29 Nov events" did not hold on independent re-verification
  (only 12 were genuine 29 Nov events): core — Zelenskyy front-line
  ceasefire offer replaces the EU summit (26–27 Nov), the
  21-cryptographer group is promoted from a brief to the tech core,
  replacing OpenAI (filed 27 Nov); briefs — Iran reports tankers hit
  mines in Hormuz replaces the China green market (26 Nov), DR Congo
  Ebola deaths pass 6,000 replaces Nepal (25 Nov), SpaceX denies Iran
  used Starlink fills the CIRG brief slot; the AI firms safety warning
  is kept but honestly relabelled 24 Nov. Eight more briefs are
  relabelled with their true dates (25–28 Nov). Spain, Karachi and
  Los Angeles numbers are updated to the final / 29 Nov figures
  (PP 132, combined 184, turnout 79.5%; Karachi 15 killed, 2 missing;
  LA 100+ aftershocks). The core is now Zelenskyy, South Korea fund,
  CIRG, Sudan, OPEC+, Myanmar bus (politics, finance, tech,
  humanitarian, energy, disaster). Both columns still hold 9 briefs
  each. Two new illustrations were generated for the new core stories
  (Zelenskyy podium/doves, CIRG padlock). v17 is kept as
  `entry-v17.png`; Sean chooses which version to submit.
- v17 changes versus v16 are seven swaps, same architecture, so that
  all 25 stories are pure 29 Nov events: core — South Korea rescue
  fund replaces Black Friday (finance), Sudan drone strikes replace
  the Myanmar airstrike (humanitarian), Myanmar school bus crash
  replaces the Afghanistan blast (disaster); briefs — Swiss referendum
  replaces Victoria, Bangladesh clashes replace Taiwan, the
  21-cryptographer group replaces the UK welfare cyberattack,
  Israel's Gaza stabilisation force pilot replaces the Zelenskyy
  Libya item. OpenAI stays as the tech core (no pure-29-Nov tech
  story of equal weight exists); its summary and timeline no longer
  mention the 27 Nov filing date (the filing was 27 Nov, reported
  29 Nov — noted in SOURCES.md). The core is now EU summit, South
  Korea fund, OpenAI, Sudan, OPEC+, Myanmar bus (politics, finance,
  tech, humanitarian, energy, disaster). Both columns still hold 9
  briefs each. Three new illustrations were generated for the new
  core stories (Sudan market, Korea trading hall, Myanmar mountain
  road). v16 is kept as `entry-v16.png`; Sean chooses which version
  to submit.
- v16 changes versus v15 are one swap only, same architecture: OPEC+
  moves from a Tech & Energy brief into the core stories (its new
  illustration shows oil pumpjacks standing still at dusk), and the
  Saudi missile intercept moves the other way, into International &
  Diplomacy as a brief. The core is now EU summit, Black Friday,
  OpenAI, Myanmar, OPEC+, Afghanistan (politics, finance, tech,
  humanitarian, energy, disaster). Both columns still hold 9 briefs
  each, so no compression was needed. No fact, number, date or
  source was changed. v15 is kept as `entry-v15.png`.
- v15 changes versus v14 are the final news acceptance round only,
  same architecture: the 29 Nov OPEC+ meeting result was added
  (targets frozen for Q1 2027, no 2027 quotas agreed, Brent $95.44),
  replacing the Putin submarine story (27 Nov ceremony, the oldest
  event in the set); categories were fixed (US storm to Disasters,
  UK cyberattack to Tech, Libya strike to International, Israel
  coalition talks to Politics); the one-line now leads with Spain,
  OPEC+ and the EU budget; major data states its scope on the image
  (US online sales, US GDP annualised rate, French GDP, turnout of
  voters). No fact, number, date or source was changed for design.
- make.fun rules re-checked live on 2026-11-30 against the bounty
  page (https://make.fun/bounty/news-image-20261129): image at most
  1 MiB and 1024×1024; program main.py (Python 3.13) or main.ts
  (Node 22) in the root of a public repo created after the
  competition opens, under an OSI licence; no network; the program
  runs twice and both runs write the same bytes; AI agent transcripts
  of the sessions that built it are uploaded with each submission;
  at most 10 submissions a day and 20 in all; deadline 2026-12-01
  00:00 UTC. This package complies. The repo, the transcript bundle
  and the submission itself are Sean's to do — nothing here is
  submitted by Muse, and no source, model usage or development
  record has been fabricated.
- All 25 stories, facts, numbers and dates were independently
  re-verified in the final fact-check round on 2026-11-30 (see
  SOURCES.md and FACTCHECK.md): 9 PASS, 4 REPLACE, 12 UPDATE. The
  v17 claim "all 25 stories are pure 29 Nov events" did not hold —
  only 12 were genuine 29 Nov events. Date mix (v19): **25 pure
  29 Nov** — the 9 remaining non-29-Nov briefs were replaced with
  verified genuine 29 Nov events (see v19 changes above). Spain
  numbers are final (PP 132, combined 184, turnout 79.5%); Karachi
  15 killed, 2 missing; LA 100+ aftershocks.
- v11 was checked against Sean's six design rules (2026-11-30 12:42):
  magazine layout, no grid boxes, no flags or generic icons, summaries
  add new facts, 7 unified editorial illustrations of event outcomes,
  and a per-story date + source for all 25 stories (the 12 previously
  unsourced briefs were re-verified live on 2026-11-30; none invented).

## Development record

All code was written fresh in the Muse session "make.fun 29 Nov 參賽圖重做"
(side chat, started 2026-11-30 10:32 SGT, after the bounty opened),
including its subagent turns. v11 was built fresh again in the clean
redo side chat "make.fun 29 Nov 参赛图干净重做" (started 2026-11-30
12:17 SGT): new builder `magazine_20261129_v11.py`, new `main.py`,
and seven illustrations generated in that session. Nothing was
submitted to GitHub or make.fun from this workspace, and no wallet
was operated. The official
transcript bundle must be produced with the make.fun kit CLI
(`node cli/makefun.mjs bundle`) from the real sessions — it must never
be rewritten, rebuilt or summarised from memory, and a hand-written
transcript takes no paid place. Model usage information lives in the
Muse session records for this chat; no usage figures are invented here.

## Submission checklist (for Sean — not done)

1. Link the Phantom Solana wallet to make.fun @superdika first (open
   make.fun inside Phantom's own in-app browser, sign in, link, approve).
2. Create a **new** public GitHub repo under **@superdika** (after
   2026-11-29 00:00 UTC; do not reuse an old repo).
3. Upload to the repo root only `main.py`, `entry.png` and `LICENSE`
   (plus this README). Do **not** upload the builder scripts
   (`magazine_20261129_v19.py`, `magazine_20261129_v18.py`, `magazine_20261129_v17.py`,
   `magazine_20261129_v16.py`, `magazine_20261129_v15.py`, `magazine_20261129_v14.py`,
   `magazine_20261129_v13.py`, `magazine_20261129_v12.py`, `magazine_20261129_v11.py`
   or older `build_image_*.py`), the `illustrations/` folder, or the older
   `entry-v*.png` backups.
4. Build the transcript bundle with the official kit CLI from the
   sessions in this side chat, then submit on the bounty page with the
   repo URL, the full 40-character commit SHA and a title.

## Unresolved issues

- Python 3.13 is the grading runtime; local Python is 3.12.3 and the
  code has not been run under 3.13 (it uses nothing version-specific,
  and `main.py` is stdlib-only).
- The wallet is linked to make.fun @superdika; no repo has been created
  yet, and nothing has been submitted. Submission limits: at most 10/day,
  20 in total; the last submission before the deadline is final.
- The judge has no news feed and judges only by what the image shows.
  Date mix is now all pure 29 Nov, so the date-purity scoring risk is
  gone. Remaining content notes: the South Korea fund is a plan under
  consideration ("weighs doubling"), not a done deal; the Sudan story
  (14 killed) is smaller than the Myanmar airstrike it replaced; the
  Hormuz tanker story rests on Iranian sources and is framed
  "Iran reports…" with "reports unverified". The two weakest
  replacements are Raya IT/GPX (preliminary board approval, terms
  undisclosed, regional Egypt deal) and Zambia cholera (2 deaths in
  24 hours, source is a public-health-institute Facebook infographic,
  not a news outlet). There are now two Iran stories (Hormuz +
  Khamenei) and two India stories (Jharkhand + Delhi fire). There is
  now an Africa story (Sudan) and a Ukraine-war story (Zelenskyy
  ceasefire).
