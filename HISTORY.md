# Out AND About: history and incident log

Moved out of CLAUDE.md on 2026-10-10 so the rulebook stays readable. **Nothing here is a current rule**; every rule it
produced is written in CLAUDE.md, usually with a one-line reason. Read this when you need the full story behind a rule.

## Known documentation-drift items (found 2026-07, not yet acted on)

- `location_group` values have drifted from what old docs claimed (see schema table above) — always check live values, don't hardcode a list.
- `type` includes both legacy `Music` and current `Music and Movies` — new entries should use `Music and Movies`.
- Napa-area events exist with no documented sweep process (see Napa note above) — flagged to Alexandra, awaiting direction.
- **Bollywood Beats Dance Party** (Mill Valley Library, `millvalleylibrary.libcal.com/event/16544594`): WebFetch on this page reported additional dates (Jul 2/9/16/23/30) beyond the visible June 25 date, attributed to an "expandable date list." Alexandra checked the page directly and does not see those additional dates. Do not propose any Bollywood Beats date beyond the one already in the DB (id 149, June 25) unless Alexandra can independently confirm a specific new date from the source herself.
- **Two Monthly events are currently invisible for want of an ordinal phrase (found 2026-07-29, NOT yet fixed — needs Alexandra's approval).** Both violate data-quality rule 9 and therefore render nowhere:
  - **id 586 Corte Madera Town Center Summer Music Series** — `cadence: Monthly`, `day: Thursday`, notes say only "Next date: Aug 6, 2026." Aug 6 is a real future Thursday, so this is live user-facing loss. Cleanest fix is a dated One-off for Aug 6 rather than forcing an ordinal.
  - ~~**id 588 Movies on the Green — Mill Valley**~~ — **RESOLVED 2026-07-29**, see the `/outdoor-movies` entry below. (My initial guess that it carried 2023 dates was wrong; they were 2017 dates.)
  - **id 31 Belvedere-Tiburon Family Storytime** is the same failure but honestly unfixable: it is genuinely "bi-monthly on select Sundays" with no published dates. It stays invisible until the library publishes dates. Leaving it flagged `UNPREDICTABLE` is the correct state, not a bug to fix.
- **`season_start`/`season_end` month-name format is VALID — do not "fix" it.** Nine active records (ids 71–76, 508, 509, 534) store bare month names like `"May"`/`"October"` instead of `MM/DD`. `parseSeasonDate()` in `index.html` (~line 3178) explicitly handles both forms, mapping a month name to the 1st (start) or last day (end) of that month in the viewed year. These records render correctly. Prefer `MM/DD` for new entries, but a validator flagging the month-name records as malformed is producing false positives.
- **NEVER USE `ronniesawesomelist.com/outdoor-movies` — it serves 2017 content (proven 2026-07-29).** This single URL injected multiple bad records into the DB, all with confidently-worded notes claiming they had been verified:
  - **id 588** was entered as "Movies on the Green — Mill Valley", Monthly/Friday/Dusk, with notes listing "Jul 7, Aug 4, Sep 8, Oct 6" — **all four are 2017 Fridays**. The real event is the City of Mill Valley's **"Movies in the Park"**, on **2nd Tuesdays** at dusk (~7 PM), Jun 2 – Oct 13 2026. Rebuilt as per-film One-off records (588 Finding Nemo Aug 11 at the **Community Center Lawn** — the only 2026 date not at Old Mill Park — plus Monsters University Sep 8 and Pirates of the Caribbean Oct 13 at Old Mill Park).
  - **id 587** was entered as "Movies on the Green — Larkspur", Weekly/**Wednesday**/Dusk at Marin Country Mart, with a note justifying itself as "distinct from the existing Friday Movie Nights at the Mart (ID 433) — different day of week." The Wednesday was fabricated; the Mart series is Fridays 6 PM. Deleted.
  - **Where the wrong names came from**: **Novato** genuinely calls its series "Movies on the Green" (Civic Green, 901 Sherman Ave) and "Movies at the Pocket Park." The stale page applied Novato's series name to Mill Valley and Larkspur.
  - **ids 589, 590, 591 still carry this source** and are flagged in-record as unverified. They are probably real Novato events but their dates, times and names are all untrustworthy. Verify against novato.gov (novatofun@novato.org) before trusting. Not deleted, because the underlying events likely exist.
- **Stale-year re-dating defeats weekday-vs-date validation — check the source's printed year, not just internal consistency.** id 450 "Movies in the Park: Luca" was stored as `2026-08-01` / `Saturday`. marinarts.org confirms the screening was **Friday, August 1 2025**. Whoever entered it kept the month and day, bumped the year, and re-derived the weekday to match 2026 — so `day` and `event_date` agreed perfectly and no consistency check could catch it. Deleted 2026-07-29. When a source omits the year, weekday alignment proves the year (see the Slide Ranch note); when a source *states* a year, read it.
- **`marincountrymart.com/movie-night` publishes its schedule ONLY as a PNG** (`MCM_MovieNightWebSchedule_2026.png`) with no text equivalent, so WebFetch returns navigation chrome and no dates. The lineup must come from a screenshot or a secondary source. Full 2026 series read off the graphic 2026-07-29: 20 Fridays, Jun 19 – Oct 30, 6 PM under the big tent, confirming id 433's existing `06/19`–`10/30` season bounds. Correct title is **"Movie Nights at the Mart"**.
- **Movie series are stored as per-film One-off records elsewhere in the DB** (Mill Valley Summer Movie Series ids 150/154/158/161/166/170; San Rafael Movies in the Park ids 451–454; Mill Valley Movies in the Park ids 588/788/789), because families choose by film title. id 433 (Marin Country Mart) is the one exception, deliberately left as a single Weekly record with the full lineup in its description — splitting it into 14 remaining per-film records is an open option for Alexandra, not an oversight.
- **Creekside Unplugged (Tam Valley Cabin) has phantom calendar repeats.** `marinmommies.com` per-day pages render "Creekside Fridays" on Jul 31, Aug 14 and Aug 28 — these are NOT real events. The authoritative lineup is six dates only: Jun 19, Jul 10, Jul 24, Aug 7, Aug 21, Sep 4 (ids 304–309). Do not propose the phantom dates.
- **Slide Ranch and touristclubsf.org publish dates with NO year.** Always confirm the year by weekday alignment before entering (e.g. "Aug 29, Saturday" is 2026; Aug 29 2025 was a Friday). Slide Ranch became a source in sweep 5 (2026-07-29) and runs Family Farm Days roughly monthly — worth converting to a recurring series if the pattern holds.
- **Marin Mommies weekend roundup post is a REQUIRED primary source (corrected 2026-07-23).** Earlier documentation told sweeps to AVOID the "Weekend Family Fun for [dates]" blog-post URLs (over-correcting for a past stale-cache incident) and use only the per-day `/calendar/` pages. This caused real misses: the Jul 24–26 2026 roundup post listed Cricket & the Wren Circus (Sausalito), Lucky Break concert (Corte Madera), a China Camp Junior Ranger Nature Ramble, and an Inflatable Pool Obstacle Course (Novato) — none of which were on the per-day calendar pages or in the DB. The curated roundup contains editorially-selected events the raw calendar never shows. Verify the printed year on the roundup page first (the slug-cache staleness risk is real, so gate on year before trusting it). Never revert to avoiding these pages. **Scope corrected 2026-08-09** — see the two Marin Mommies entries in the sweep procedure ("Weekly sweep"): source #1 is the curated roundup for the **upcoming weekend only** (the posts publish ~2 days ahead, so asking for "every weekend in the window" guaranteed 404s), and source #2 is the per-day calendar for **all 14 days**, mandatory. The two no longer overlap. Also: **Marin Mommies' day-of-week labels are unreliable** — it labelled five Slide Ranch Family Farm Days as Thursday/Friday when all five are Saturdays. Always re-derive the weekday from the date.

---

---

## State of play — last updated 2026-08-21

Where a new session should pick up.

### What happened 2026-08-20 → 2026-08-21 (two sweeps + a public-data incident)

**Marin Weekly Sweep, window Aug 21 – Oct 4.** All 42 sources fetched. 28 verified-clean candidates added as ids 863–887 (`570b50b`), plus 8 corrections, 5 of which were live-wrong records. Review file: `daily_sweep_2026-08-20_review.xlsx`.

**That sweep initially proposed 9 duplicates** — a 24% false-new rate, which Alexandra caught in review and called unacceptable work product. The cause was structural, not carelessness: `find_event()` is a *substring* matcher and was the only candidate-stage tool, while `check_duplicates.py` only audits records already in the file. Nine real programs were re-proposed under slightly different wording (Friday **Night**/Nights on Main, Wiggles **and**/& Wonder, Corte Madera **Town Center** Farmers, Fairfax **Community** Farmers, Storytime in the Park **(with Riva)**, 2nd Saturdays **Family** Storytime, **Marin MOCA**/MarinMOCA, Bookworms **by Gordon Korman**, and "Encanto", which was one week's edition of id 46's rotating theme). Fixed by **rule 18** and `check_duplicates.py --venue`; those nine ids are now a regression suite inside `--self-test`. **Do not dedup by name.**

**Napa sweep, window Aug 22 – Oct 4.** 24 sources. 16 events added as ids 888–903 (`1d0e200`), 4 corrections, plus Salvia (id 904, `7325b1a`) and the Lincoln Ave monthly series (ids 905–907, `cfeec4c`). Review file: `napa_sweep_2026-08-21_review.xlsx`. Logged in the Weekly Sweep Log tab of `Napa_Live_Music_Tracker_v2.xlsx`.

**⚠ THE INCIDENT — internal notes were public, on 109 records.** Alexandra spotted the amber box on id 530's detail screen and asked why the public was seeing our maintenance log. `notes` renders verbatim; it always has. See **rule 19**, which is now the most important rule in this file for anyone running a sweep. `check_duplicates.py --notes-lint` was added the same day. **RESOLVED 2026-08-21 in `e451268`** — she chose the structural fix, `internal_notes` was added, and all 109 records were migrated with rendered dates provably unchanged (open items 36 and 40, both now closed). Every new record written from here must still pass the lint.

**Two source corrections found by Alexandra, not by us:**
- **Lincoln Avenue Brewery** was reported "down two sweeps." It was not. Our checklist pointed at `lincolnavebrewerycalistoga.com`, a **dead domain returning HTTP 521**; the real site is `lincolnavenuebrewery.com`. Separately id 530 had `day: "Varies"`, which matches no weekday, so the record had **never rendered since it was created**. Both fixed. **Lesson: when a venue reads as "down", verify the URL itself before recording the venue as down** — and when a record reads as present-but-invisible, check `day` is a real weekday name.
- **Farmstead / Long Meadow Ranch** had ZERO records despite being a documented venue. Alexandra supplied `https://www.longmeadowranch.com/things-to-do/seasonal-events/`, which is the authoritative calendar and is now in the Napa checklist. It resolved a Sep 18 anomaly (a Live Fire chef dinner, not Locals Night) and surfaced Sep 23 Locals Night.
- **`https://www.sthelena.com/events/` added as a Napa source** at Alexandra's request. Note the music-category URL redirects to `/events/` — link to `/events/` directly.

**Self-inflicted parser traps hit AGAIN this stretch — all three are in the rules, and I still walked into them:**
- **Rule 9a, twice.** Writing "the THIRD Saturday" inside a *prose* note on id 208 made `parseOccurrenceRule()` return `{nths:[2,3]}` and generate a phantom Sep 19 that duplicated id 870. The parser scans the **entire** notes string and does not care about grammar. `/\blast\b/` is tested **first** and short-circuits everything else.
- **`parseSkipDates` prose trap.** Writing "add skip: 2026-09-18 here" as a *reminder to myself* suppressed that date immediately — the regex matches anywhere in the string, including inside a sentence about what someone should do later.
- Both traps are the same shape as rule 19: **`notes` is not scratch space.** It is parsed by three separate mechanisms and rendered to the public. Treat every character in it as load-bearing.

**A tooling blind spot worth knowing.** The COLLISION scan compared raw time strings, so `"12:30 PM – 2:00 PM"` never matched `"12:30 PM"` and real double-bookings were invisible. Fixed with `_start_time()` normalization, which immediately surfaced two live Larkspur collisions (resolved in `bf69112`, `6c039eb`). If a scan reports clean, confirm it is capable of reporting dirty — `--self-test` is 33 checks for exactly this reason.

**Still open going into the next sweep:**
- ~~109 records with leaking notes~~ — **done 2026-08-21**, see rule 19 and `e451268`.
- **Oct 4 LMR Jazz Orchestra** at Farmstead — **declined 2026-08-21.** Not added, and not to be re-proposed; it stays on Long Meadow Ranch's page, so treat it as deliberately declined (open item 38).
- **Hydro Bar & Grill (Calistoga)** — genuinely down, HTTP 500, verified. Passed this month; retry next Napa sweep.
- Item 26 (San Anselmo Imagination Park address, 535 vs 541 conflict), item 30 (Sep 1 seasonal flip verification), item 32 (first real scraper findings notification, ~Aug 27 with the Corte Madera reopening).


**Health**: `events.json` is 305 events / max id 850, all committed and pushed. Live site is current — GitHub Pages deploys straight off `main`, so **committing `events.json` IS publishing**; there is no build step and no staging. Verify locally before pushing, not after. **One known user-facing problem**: 39 *non-library* expired one-offs are still rendering (see open item 1 below) — found during the library audit but left alone, since batch deletions need Alexandra's sign-off and they're outside that audit's scope.

**Last sweep: 2026-08-13**, window Aug 14 – Sep 30. All 25 event sources fetched; libraries (26–41) and the Learning Bus skipped at Alexandra's direction, since the 16-branch library audit had just covered them. 22 candidates proposed, 13 approved, 12 added (ids 839–850) — one approval was conditional and turned out to be a duplicate of an existing Seasonal record. Review file: `daily_sweep_2026-08-13_review.xlsx`. **Four standing scope rules came out of it and are now written into the sweep procedure ("Weekly sweep")** (venue drop-ins, Sweetwater filter, stewardship work-parties, Marin Magazine slug reuse) — those questions should not need re-asking.

**COMPLETE — open item 28, the library audit.** All 16 branches read for Aug 13 – Sep 20 across **124 library-hosted records** (not just the 94 typed `Library`), reviewed by Alexandra, and applied. Deliverable was `OAA maintence and content/library_audit_2026-08-13_review.xlsx` (four sheets, including the new **Record Fixes** type); working notes and the per-branch live inventory are in `library_audit_2026-08-12_progress.md`. "Processing an approved sweep" now knows how to read a Record Fixes sheet.

Shipped across `0870cab`, `a018e5e`, `3ee9645`: 21 expired one-offs deleted; **four duplicate pairs removed** (766/799, 767/800, 768/801, 34/627 — every one rendering the same event twice publicly, see rule 13); ids 42/43's conflicting `Reopens` dates fixed (**second occurrence of the rule 9b bug after id 8 — it recurs, check every sweep**); 2 CANCELED events deleted; 9 recurring records retired; Novato's real resume dates applied (Sep 1/Sep 2, not the Aug 19 we'd assumed); organizations normalized 28 → 17 values; 32 Spanish names written.

**A real frontend bug surfaced while verifying**: `shouldShowEvent()` had no `Inactive` branch, so retiring a record did nothing and 11 records rendered that shouldn't have — one of them Inactive since 2026-07-29. Fixed in `3ee9645`; see the `status` row in the schema table.

**Two near-misses worth remembering**, both caught by the guards rather than by reading: an approved "new" candidate (In Harmony) was already held as id 36 — missed at audit time because its `organization` is the performer and its `venue` is a park, so it sat outside a library-scoped record set. And a note written *about* id 36 contained the word "second", which `parseOccurrenceRule()` lifted out of plain prose and turned into `{nths:[2,3]}` — rule 9a, walked into while documenting rule 9a.

**The biggest single finding is methodological**: three "known-flaky" library sources were never flaky — they were being fetched the wrong way, and every past sweep using those routes was under-reporting without any attestation revealing it. All three are now fixed in the sweep procedure ("Weekly sweep") (sources 26, 37, 39, plus the MCFL block). One prescribed instruction was actively harmful and has been deleted — see the Mill Valley note in source 37.

**Closed this stretch** (open items 2, 3, 4, 6, 9, 10, 11, 13, 14, 16, 18, 25): the swim directory table redesign; the Napa music process integration + its first sweep; the expired-event purge (730 → 335 records, One-off only, recurring templates preserved); several fabricated/stale event records deleted or corrected.

**Open items still live** — full list in `OAA maintence and content/open_items.md`:
- **1** — **daily.yml scraper FIXED 2026-08-13** (`3c98d25`), after ~110 green runs that committed nothing since May 8. Proven on manual run #127: first bot commit in 98 days, 48 expired one-offs purged. A second, older bug was found and fixed the same day (`15c3418`): the seasonal flip had **never** worked for any record — see rule 16. **Still to verify:** the 6 AM *scheduled* run (the manual one skips the weekly-sweep steps, which are gated on the cron trigger), and the Sep 1 seasonal flips, which will be the first time that code path has ever run successfully. Notification design is deliberately deferred until the scheduled run shows how noisy the library hash check really is.
- **5** — verify two Bolinas + one Inverness library programs. **Sharpened 2026-08-12**: Bolinas is absent from MCFL's bibliocommons calendar system entirely, so ids 175/176 cannot be verified online at all — the phone check is the only route. Inverness shows **no** children's programming in the Aug 13 – Sep 20 window, so id 284 is likely defunct.
- **7** — **effectively answered 2026-08-12, pending write-up.** Novato has reopened and *is* running children's programming, but later than assumed: Stories & Rhyme Wiggle Time resumes **Sep 1** (not Aug 19), Música y Movimiento **Sep 2**. ids 11/12 still sit `Temp. closed` and id 486 (the temporary Pioneer Park listing) should retire. Queued in the audit workbook.
- **8** — Corte Madera reopening **Sep 3 confirmed** from the branch page 2026-08-12 ("closed July 6 through September 2. Reopening September 3, 2026"). Still re-check after that date for new fall programming. **Two specific things to do on that visit** (Alexandra's ask, 2026-08-13): (a) **id 43** ("Read to a Dog with Stinson") is `Monthly` with **no ordinal phrase**, so per rule 9 it renders nowhere — the rule was deliberately not invented, because the branch was closed and had no live instance to infer from. Once reopened it will publish real dates; capture the actual monthly rule then. (b) Confirm id 8 (Family Storytime) actually resumes — it did **not** appear on the live calendar for Sep 3–20 as of 2026-08-13.
- **12** — **on hold**: Learning Bus still running but with no firm timeline; the program told Alexandra 2026-08-12 to expect a resumption sometime in September. Nothing to do until a September PDF posts at marinlibrary.org/learning-bus/.
- **17, 19–24, 26–28** — preschool/daycare DB, Rebecca's feedback (her mobile card report is now shipped), marketing items, the San Anselmo address fix scheduled for late August, the analytics work (item 27, mostly shipped), the library audit (28), and **24 (users-table lockdown)**, which is a real security item: the site still talks to Supabase `users` with the public key, so phone numbers and hashed PINs are readable by anyone holding it. Full checklist in `table_lockdown_checklist.md`. Deferred, not started.

**Known-flaky sweep sources** (all failed or partially failed on the 2026-08-06 sweep and will likely recur):
- Mill Valley Community Center — CivicEngage grid returns nothing for the window; needs browser paging.
- Belvedere-Tiburon Library — `/events` renders only ~6 of 25 pages.
- Mill Valley Library libcal — renders empty, unresolved across several sweeps.
- SRPL monthly newsletter PDF — served corrupted/binary; the `/events/` HTML is the reliable surface instead.
- Sausalito city + library need the **Chrome browser** workaround (Akamai). This works reliably — use it, don't retry WebFetch.
- **SOLVED 2026-08-12 — the 10 MCFL branches.** They were never "flaky" so much as fetched the wrong way: the per-branch `/locations/XX/` pages only list the next few days, so any multi-week sweep window using them alone was structurally under-reporting and no attestation would reveal it. Use `marinlibrary.bibliocommons.com/v2/events?startDate=…&endDate=…` paged with `&page=N` — one surface, every branch, and the **only** place CANCELED events are marked. Written up as a shortcut block at the top of the sweep procedure ("Weekly sweep")'s Libraries section. Keep `/locations/XX/` only for a branch's own closure notice.
- **SOLVED 2026-08-13 — Belvedere-Tiburon, Mill Valley, SRPL, Sausalito.** Same story as MCFL: not flaky, just fetched wrong. Belvedere-Tiburon accepts a date range as URL params (`/events?start=&end=`), cutting 25 pages to 7 with plain WebFetch. Mill Valley's libcal renders fully in the **browser** at `…/calendar?…&t=m`. SRPL needs the month-nav URL for anything past the current month. Sausalito's month URL is directly addressable (`/-curm-M/-cury-YYYY`). All four rewritten in the sweep procedure ("Weekly sweep") sources 26, 37, 39, 40.
- **⚠ REMOVED 2026-08-13 — the Mill Valley `site:…libcal.com` search-around.** This was a *prescribed* step in the sweep procedure ("Weekly sweep") and it returned **2023-dated events mixed with current ones**. Do not reinstate it under any circumstance; it is the same stale-content failure class that produced the fabricated Novato movie records.
- **Larkspur — CORRECTED, this entry was wrong.** It said "fully UNREACHABLE" and it is not. The site **moved**: use `larkspur.ca.gov/296/Larkspur-Library` and `/718/Programs`, plus `calendar.aspx?...&CID=24` (CID 24 is the library — read it off the "Select a Calendar" list, do not guess). the sweep procedure ("Weekly sweep") source 41 has the working routes and has been right about this since 2026-08-13, while this list stayed stale — **when the two disagree, trust the sweep procedure ("Weekly sweep"), it is closer to the fetch.** The real limitation is narrower: the library posts essentially nothing to its city calendar, so its ~6 records cannot be verified against dated listings and the phone (415-927-5005) is the only route for that. Its Programs page does confirm id 15 ("Story Time takes place on Fridays at 10 AM").

**Deliberately declined, do not silently redo**: Alexandra passed on backfilling the Marin Mommies 14-day gap from the 2026-08-06 sweep (Aug 10–19 went uncovered because only 5 out-of-range days were fetched), and on re-paging Belvedere-Tiburon. Both are known and accepted, not oversights to fix unprompted.

**Declined 2026-08-28, and these three WILL come back round — do not re-propose them without asking:**
- **Sweetwater's Moonalice Sunday Matinee.** This is the one to watch, because it is a *standing monthly slot* — Nov 8 and Dec 6 are already on Sweetwater's calendar and more will follow. It passes the source #5 filter cleanly (free/matinee, All Ages, 1 pm), and id 704 holds the Sep 6 edition, so it looks approvable every single sweep. It is not. Ask before proposing another one.
- **"Movies at Marin City Library" screenings.** The Sep 17 edition (*Michael*, the Michael Jackson biopic) was declined because MCFL categorises it for **Adults**. The series itself is ongoing, so the rule to apply is: check the audience MCFL assigns each film rather than assuming a library film night is a family film night.
- **Musical Yoga with JAMaROO Kids at Larkspur Library.** Appears on Marin Mommies but on none of Larkspur's own pages, and its one listed date had already passed by the time it was reviewed. Not added, and the offer to phone the branch (415-927-5005) to find out whether it is a real series was declined too.

The shape worth noticing: all three cleared the mechanical filters and were still wrong for the site. **A candidate passing the source's own filter is not the same as belonging here**, and that judgement is hers, not the checklist's.

**Working rhythm**: she runs the sweep on command, usually Wednesday or Thursday. Ad-hoc event batches arrive between sweeps (Instagram screenshots, links, plain text) — research each, dedup, and present for review before writing. She reviews in Excel and hands it back.

---

---

## Napa: older corrections (moved 2026-10-10)

Original introduction to the Napa section (superseded: Napa now follows the shared sweep procedure):

Covers live music in **Calistoga, St. Helena, and Yountville**, surfaced on the webapp via the 🍇 Napa County toggle on the Profile screen. This is entirely separate from the Marin Weekly Sweep above — different sources, different ID range, different cadence. Source of this section: `napa_music_process.md` (Alexandra, originally dated 2026-06-27), integrated here 2026-08-05. The full source tracker lives at `OAA maintence and content/Napa_Live_Music_Tracker_v2.xlsx` (4 tabs: Napa Live Music Tracker, Venues Reference, Weekly Sweep Log, Sources) — read it before making changes, same as `events.json`.

**Process**: same shape as the Marin sweep — fetch every source, **dedupe by VENUE using `check_duplicates.py --venue "<venue>"` (rule 18), never by event name**, draft new candidates matching the schema, log the sweep in the Weekly Sweep Log tab of `Napa_Live_Music_Tracker_v2.xlsx`, and present the list to Alexandra for Approve/Skip before touching `events.json` or pushing anything live. Never delete a Napa event without her explicit approval.

> ⚠️ **Corrected 2026-08-21.** This paragraph told sweeps to dedupe on *"name + venue + date"* until that date, which is precisely the instruction that let **nine already-existing events** through as "new" on the 2026-08-20 Marin sweep. Name-based dedup is defeated by a plural, an ampersand, a parenthesis or an inserted word. **Napa is more exposed to this than Marin, not less**, because wine-country venue names share generic tokens — Ballentine, Romeo and Markham all matched Merryvale on the single word "Vineyards" until the GENERIC token set was extended. Use `--venue`, read the whole returned list, and match on **day + time + cadence**.

> ⚠️ **Also new 2026-08-21: `notes` is public (rule 19).** Napa records are as exposed as Marin ones — several currently publish sourcing commentary naming Alexandra. Run `check_duplicates.py --notes-lint --all` before committing any Napa sweep.

---

## Older "What changed" logs (moved 2026-10-10)

## What changed late 2026-10-09: the Telluride+ region went live

- **160 Telluride-region library events** (ids 1450–1609) from 8 libraries, reviewed by Alexandra in a workbook and a sandbox mockup first. See "Telluride+ region" above.
- **`index.html`:** third Region button (⛰️ Telluride); `regionOf()` drives the feed, Location menu, Featured carousel, search and Coming Up; ads are Marin-only; "· MT" in the Telluride week bar; the Sep 1 Napa-music carousel rule is retired.
- `check_duplicates.py` shows 5 COLLISION findings at Wilkinson and Montrose that are different programs in different rooms; each carries a dated CHECKED note in `internal_notes`.

## What changed 2026-10-06 to 2026-10-09, in one pass

- **Weekly sweep (Oct 9 to Nov 30) applied:** 44 events added (ids 1384–1427) plus record fixes; holidays rely on the
  app's holiday banner (no skips); confirmed closures get a dated `ALERT[YYYY-MM-DD]:`, and one record can now carry
  several dated ALERTs (rule 17).
- **Many events added from screenshots and links**, with duplicates retired (Makers Market 1217 → kept 470; the weekly
  Cinelounge movie 736 retired). MVFF family screenings added.
- **FIT4MOM Marin went live:** Featured ad `fit4mom-marin` in `ads.json` and Stroller Strides partner events
  1445–1449 (ages "Prenatal & postpartum moms; 0-5 yrs"). The ad renderer gained optional fields (tile_icon, logo_wide,
  hours_label, blank address, contact, code-less offers, cta, facebook) and partner events can carry a `logo`.
- **Tides shown +1.07 ft** (`TIDE_ADJUST_FT`) with a bilingual note under the table.
- **Kid-Friendly Dining table:** 4 restaurants added (see the Resources section above).
- **Instagram moved to Metricool** (brand 7335950). Approved PNGs are staged in this repo under `ig/` so Metricool can
  fetch them by URL. Three series are scheduled: weekly event posts, "Weekly Wednesday Hot Tip!" (item 61, to Dec 2)
  and "Tag Out and About" Tuesdays 2nd/4th (item 62, to Dec 8).
- **Partner ad mockups** in `templates/` (Social Klub, FIT4MOM, GG Mahjong, plus `templates/assets/` logos) are now
  committed.

## What changed 2026-09-10, in one pass

- **Weekly sweep run, applied and pushed — all 44 sources checked**, which took two sessions: the
  first covered 21 and honestly attested the other 18 as not reached rather than presenting a
  partial sweep as complete. **41 events added**, plus 3 from Instagram flyers and 3 existing
  records enriched from organisers' own flyers instead of being duplicated.
- **The sweep's biggest finding was a hole in the checklist, not in the data.** the sweep procedure ("Weekly sweep") source
  41 said Larkspur Library "posts essentially NOTHING", verified three ways in August. True of its
  **city** calendar; false of the venue — the library runs a **LibCal on a different host** that no
  sweep had ever fetched, found only because Marin Mommies linked one of its event pages. One pass
  produced four candidates, a cancelled storytime and the id 15 defect behind new rule 24. The
  route is now in `sources/marin.md` source 41, and the general rule — **"this venue publishes nothing"
  is a claim about a ROUTE, not about a venue** — is in the Weekly Sweep section above.
- **`check_duplicates.py` caught a collision introduced in the same batch that created it** (ids
  1108/1111, Inverness). Worth noting because three of this project's four historic duplicate pairs
  were introduced by exactly this step — adding a dated one-off on top of a recurring record. Run
  it after every batch write, not just before a commit.
- **Rules 24 and 25 added.** 24: one slot shared by two named programmes, where a `Weekly` record
  over-advertises and **no scan fires unless the other programme is also a record**. 25: what to do
  when an organisation's own two channels contradict each other, which is not the same problem as
  an unreliable third party.
- **Two documentation corrections, and they were the same error in two places.** `CLAUDE.md` and
  `open_items.md` both described `build_dashboard.py`'s old curated-`ITEMS` design and a `--check`
  guard that no longer exists — the script now parses `open_items.md` directly and takes no
  arguments, so a command line carrying `--check` looks like it verified something and did not.
  CLAUDE.md was fixed first and `open_items.md` was missed, then caught the same day. **One fact
  written down twice will be corrected once.**
- **The dashboard's own header was stale all day**, reading 2026-09-09 while the file was edited
  four times. Nothing computes that date; it is prose in `open_items.md` and the page prints it
  verbatim. Alexandra caught it on the published page. That file now carries an explicit
  update-it-in-the-same-edit warning.

## What changed 2026-09-07 to 2026-09-09, in one pass

- **Instagram went from designed to running.** Both Business Suite composers — feed carousel and
  Story — were driven end to end for real, and five of the six assets for the week of Sep 11 are
  scheduled. `render_slides.py` renders any size, so the square carousel slides and the 9:16 Story
  frames come from the same approved HTML.
  ⚠ **Moved 2026-10-03:** the Instagram mockups and rendered PNGs no longer live in this repo's
  `templates/` and `slides/`. They are in the Dropbox project folder, `OAA marketing\Instagram templates\`
  and `OAA marketing\Instagram slides\` (Alexandra's request). Run `render_slides.py` from here with full paths.
  Partner ad mockups stay in `templates/`. Path map: `social_media_and_marketing.md`, "Where the Instagram files live".
  ⚠ **Changed 2026-10-09: Instagram posts are scheduled through Metricool, not Business Suite** (procedure in
  `social_media_and_marketing.md` section 3e). Metricool fetches images by public URL, so approved PNGs are staged in this
  repo under `ig/<folder>/` and served from outandaboutmarin.com/ig/; `ig/README.md` lists each folder and when to delete it.
- **⚠ "We're having trouble completing your request" CAN MEAN IT WORKED.** Two of the three
  carousels showed that error on a hung spinner and **both had scheduled successfully**. Retrying
  would have double-posted. **On any error or hang from a Business Suite composer, check the
  Planner before touching anything.**
- **A stale event was published for a day.** Id 788, a Mill Valley movie night, was live and
  cancelled; it now carries an `ALERT[2026-09-08]:` banner. Auditing its source found a **2017
  article still being scraped as current** — `/outdoor-movies` on Ronnie's Awesome List, now
  flagged in `sources/marin.md` source 11. Id 789 was retired in the same pass.
- **Rules 21, 22 and 23 added.** 21: correcting `time` is not the whole job, because `description`
  repeats the hours and nothing checks they agree. 22: `cost: "Free"` must mean free to a family
  who walks up. 23: **never write a file in place** — temp file, verify the round-trip, back up,
  then `os.replace`. Rule 23 exists because `open_items.md` was truncated to zero bytes on
  2026-09-07 and only recovered from another session's transcript log.
- **The duplicate scans now skip retired one-offs** (item 45), which they never had, though they
  had always skipped retired *recurring* records. 87 → 92 self-tests.
- **`build_dashboard.py` is a real file in the repo.** It had been described in CLAUDE.md as a
  scratchpad script for weeks; when it was finally looked for it **did not exist**, and every
  "show me the dashboard" had been a hand-rebuild. It had a `--check` guard, tested in both drift
  directions before being trusted. **That guard is gone as of 2026-09-10** — the script now parses
  `open_items.md` directly, so there are no longer two copies for it to compare.

## What changed since 2026-08-21, in one pass

- **The `notes` leak is fixed properly.** `internal_notes` exists, is never rendered and never parsed, and all 158 leaking records across two waves were migrated with rendered dates provably unchanged. See rule 19 — including **wave 2**, which existed because the first lint tested `_KEEP` before `_INTERNAL` and so could not see a leak fused to a control pattern.
- **The 2026-08-27 sweep is applied**: 32 events added, 6 record fixes, and a live duplicate (ids 310/854, Concerts in the Plaza) removed.
- **`Fitness` is in use.** It had been fully wired in `index.html` with zero records for months. The hikes now carry it, and it was added to `elig()` AND `score()` — see the type row in the schema table for why both were needed.
- **Napa music is out of the Featured carousel**, and the carousel deliberately ignores the county toggle — see the Featured strip section, that is a recorded decision, not a bug.
- **A type-vocabulary check now runs with every `check_duplicates.py`**, after id 493 sat live with `type: "Music"` — unfilterable, unstyled, and ineligible for the strip, raising nothing anywhere.

---

## Marin source-count history (moved 2026-10-10)

**Scope**: 31 distinct event sources + 16 libraries + the Learning Bus PDF = **48 total** (47 until the Town of Fairfax baby/toddler/preschool programs page was added as source #48 on 2026-10-05; 46 until the Barnes & Noble Corte Madera store calendar was added as source #47 on 2026-10-02 — it 403s headless, browser only; 45 until The Social Klub, a paying sponsor, was added as source #46 on 2026-10-01 — its events always go in as PARTNER records; 44 until the Mill Valley Briefing was added as source #45 on 2026-09-28; was 42; **this line went stale — it still said 42 after source 43 was added on 2026-09-01, and was corrected on 2026-09-02 when 44 was added**). (Numbering in the sweep procedure ("Weekly sweep") is contiguous 1–45 — it previously restarted at 24 for the libraries, so "#24" named two different sources; fixed 2026-08-09. **Sources 43 and 44 are event sources but sit at the END of the list on purpose**: inserting them in sequence would renumber all sixteen libraries and the Learning Bus, and every past sweep's Attestation Log keys its rows off these numbers. The number is a stable identifier, not a running order.) Full list with fetch method lives in the commands themselves (kept there so the checklist and the fetch logic don't drift apart) — this doc just states the ground rules:

Attestation-sheet wording before 2026-10-10: one row per source (**all 48** — the two halves of this sentence used to disagree, reading "all 43" and "the checklist is 42 items"; both are now 48 (47 until the Fairfax programs page was added 2026-10-05, 46 until Barnes & Noble Corte Madera was added 2026-10-02, 45 until The Social Klub was added 2026-10-01, 44 until the Mill Valley Briefing was added 2026-09-28); this line said 38 until 2026-08-27 and a stale count here invites an under-attested sweep)

---

## 2026-10-10: docs restructured into one rulebook

Alexandra wanted the Telluride sweep run by a partner, and asked for **one set of rules for every region**: "I want the
settings to stay consistent between all the apps... how the age categories work, how we treat holidays... No deviating."
A separate Telluride MD file was rejected for that reason; separate *source* lists were acceptable if their structure is
identical. She then asked why CLAUDE.md, run-sweep.md and process-sweep.md could not be one file. The split was only
historical (they began as slash commands, which never registered because sessions do not start in the repo), so they
were merged, with the dated narrative moved here to keep the rulebook readable.

**What was done (commit `f310731`):** sections moved verbatim by script, not retyped; new text only for the Regions
table, the region-neutral procedure wording ("the reviewer", `<repo>` paths) and the source-file headers. Napa's source
paragraph was rewritten as 30 numbered entries. A line-by-line audit of all 1,477 old lines found two real drops, both
restored ("then stop; do not touch `events.json` until approval" and the original Napa intro, now here). `check_docs.py`
added with a self-test. Partner path: Claude Chat online was considered first, then Claude Code on the web; both were
set aside because neither can see Dropbox, in favour of the partner running her own desktop Claude Code on the shared
Dropbox folder.

**Same night, later: Git dropped from the partner setup.** Alexandra asked why the partner needed Git and Python just to
run a sweep. Git was only there to copy and refresh the rulebook and tools, and the repo is public, so her Claude now
downloads 8 files with `curl` at the start of every sweep (`CLAUDE.md`, `check_duplicates.py`, `check_docs.py`,
`events_io.py`, `events.json`, `sources/marin.md`, `napa.md`, `telluride.md`) into `C:\Users\<her user>\OAA-rules`, outside
Dropbox. Python stays: the duplicate checker, the lints, the iCal/API sources and the `.xlsx` workbook all need it (plus
`openpyxl`). Tested on Alexandra's machine the same night: all 8 downloads arrived, `check_docs.py` passed and
`check_duplicates.py --venue` ran from the plain folder. Caveat kept on the setup page: if her Claude Code needs Git for
its own command line on Windows, it is a one-time install and nothing else changes. Commit `f3abd07`.

**Later still: a shorter partner prompt and a completion check.** Alexandra pointed out that her own prompts are five or
six sentences and asked why the partner's was so long. It repeated half of CLAUDE.md. The partner-specific steps moved
into a CLAUDE.md subsection ("Telluride partner sweep") and the prompt shrank to five sentences that download CLAUDE.md
and point there. Asked whether duplicates, Chrome escalation, full-page reading and the per-source completion record
were all covered, the check found them all in the shared procedure, plus two gaps, both fixed: tier 3 needs the Claude in
Chrome extension on the partner's machine (now on her setup page), and **nothing verified the Attestation Log at
processing time** (the processing notes literally said it needed no action), so a sweep that skipped sources would have
passed straight through. `check_docs.py --attestation` now checks it at both ends. Its first run flagged "Every Marin
item already in DB" as banned; the banned phrase was narrowed to the rule's actual wording, "recurring already in DB".
Also caught before shipping: the first-run download needed `curl --create-dirs`, since `OAA-rules` does not exist yet.

**Last change of the night: dates in the partner prompt.** Alexandra asked for a sentence where the partner writes today's
date and the period the sweep should cover (xx/xx/xxxx - xx/xx/xxxx). Added as the prompt's first sentence; the setup page
tells her to fill both in (usually today through about 7 weeks ahead) and CLAUDE.md "Telluride partner sweep" step 2 now
takes the window from them instead of a fixed "today + 7 weeks". Commit `9701bb0`.

## 2026-10-11: partner sweep test run (in Claude Chat, by mistake)

Alexandra dry-ran the partner prompt in a Claude Chat project instead of Claude Code. Chat reported five issues. Its
cloud workspace downloaded the rulebook fine (one HTTP 429 from GitHub, fixed by a retry) but could not reach the
library feeds (network allowlist) or her Dropbox, and its only fetch for those feeds summarizes, which can silently
drop events. She confirmed the partner will use her own Claude Code desktop, where none of that applies (this machine
read every feed directly on 2026-10-09). Fixes kept for Claude Code: download retries, a clearer `check_docs.py`
message, neutral command wording, a "use the prompt as written, in Claude Code" note on the setup page, and a new
every-region rule that feeds must be read raw and in full, with unreadable ones attested INCOMPLETE rather than
skipped or passed off as checked. The test was still worth it: the raw-feed rule closes a gap that applied to Marin too.

## 2026-10-14: Marin weekly sweep (Oct 14 - Dec 1)

Alexandra asked for the sweep as "Thursday 8/27"; the system date was Wednesday Oct 14, and the Marin Mommies roundup
(posted Oct 14 for Oct 16-18) confirmed it, so the window was today plus seven weeks and the date went to the top of the
Questions tab. She confirmed it. All 48 sources were read in full; the attestation check passed 48/48.

**What the sweep found:** 29 candidates and 15 questions. She approved 26 rows (27 records once dated series were split),
skipped six, and answered every question "follow your recommendation" except three: the Nicasio movie night and the Elf
Hunt went to the open items list to watch, and the Social Klub free play sponsored by the Yes on Measure X campaign was
kept, to be highlighted on Instagram. Committed as `8f4ba49`.

**Lessons, each now in `sources/marin.md`:**
- **A month grid can be incomplete without being blocked.** Sausalito's revize calendar showed "+2 more" on busy days,
  so its page text silently dropped events; the list view (`view=list`) prints them all. Same failure class as the
  stripped Akamai page, with a different cause.
- **Raw feeds exist for two more sources:** Marin Humane's WordPress events API, and MCFL's `gateway.bibliocommons.com`
  JSON (594 events in six pages, with cancellations and audiences as fields). Both make the raw-feed rule easy to meet.
- **The in-app browser was refused on Barnes & Noble**; real Chrome read it. The store calendar no longer shows per-day
  counts, so each day was opened in turn. It also found the LEGO build's real time (5 PM, not 7 PM).
- **Third-party listings were wrong twice in one sweep:** Marin Mommies listed a Monday Graveyard Stroll (the Parks
  page shows only Sunday, now wait-listed) and put the Hauke pop-up storytime on Thursdays. Checking the organiser
  caught both, which is the rule working.
- **Venues stop programmes without saying so:** the Village's Acoustic Weekends, Larkspur's Games morning, Mahjong at
  the Mart and one Slide Ranch farm day had simply vanished from their own pages, and were retired on that basis.

## 2026-10-16/17: phone sessions, search order, and one review template for every region

**Phone (cloud) sessions.** Alexandra started working from her phone in Claude Code on the web. Reading the repo worked
but every push failed (403) until the **Claude GitHub App was installed on the repo**; reconnecting GitHub in claude.ai
settings alone did not fix it. Phone sessions also need the "OAA - Full" environment for website access. The rules are in
CLAUDE.md, "Phone / cloud sessions". Because the phone and the nightly bot push to `main`, desktop sessions now **pull at
start** through a SessionStart hook (20-second limit, `--ff-only`, so it never merges or overwrites). The leftover
phone-session branch was deleted once everything on it was in `main`.

**Search order.** Results came back in database order, so the newest event sat at the bottom. They now sort by the next
date, soonest first, then start time; events with no upcoming date go last; "and", "&" and "+" match each other. Testing it
turned up a second bug, fixed in the same change: **search was showing retired records**, the same gap the Featured strip
had until Oct 13. Lesson for local testing: the `oaa-local` preview stops at the sign-up screen unless a profile is saved
in that localhost tab, which is why Alexandra first could not try it.

**Village records.** Asked to end-date the Village's weekly mahjong and storytime, the database turned out to have no
mahjong record at all, and the storytime was a Seasonal record (Jul 31 - Sep 25) that would have come back every summer.
Both became dated one-offs. A Seasonal record is the wrong shape for a series that will not recur next year.

**Telluride source #10.** The Visit Telluride calendar was the first new Telluride event source. Its list is built by
script, so a plain fetch shows "Showing 0 of 0"; the events were read from the page's own data in a browser. Alexandra
asked for a review workbook before anything was added (rather than adding straight from a chat list), approved all 16
events, and noted that Telluride content will skew more adult.

**One review template.** She asked for a tab listing the sources the content came from, as part of the template for
every region. The old procedure and the format section described two different column sets; there is now one
definition (four sheets: Weekly Sweep with a Source # column, Questions, Sources Used, Attestation Log), and
`check_docs.py --attestation` enforces the Sources Used sheet (`--partial` for a one-source review). Napa keeps its extra
line in the live-music tracker on purpose.

## 2026-10-21: three sponsor prospects in one evening (JCC, Kitsch + Sync, The Cave)

Alexandra spent the evening on sponsorship: the Osher Marin JCC, Kitsch + Sync in Novato and The Cave in Corte Madera,
each with listing mockups and, for Kitsch + Sync, a Featured carousel ad. Three things worth keeping:

- **Build from what is already live.** For the JCC, a logo download was stopped and the answer was "there are already
  live JCC events in the app": the JymBabies mockup was drawn from the live record, which also exposed two errors in
  it (wrong end time, wrong price on the San Rafael card).
- **Two versions of every mockup.** One with notes for her review, one clean to send to the vendor. Asked what the
  difference was, so the file names now say it: `mockup` vs `(for <vendor>)`.
- **Logos go into the shared assets folder only when she asks.** Mockups first load the logo from the vendor's site;
  she then asked to save each one, so both Kitsch + Sync logos and The Cave's are now in `assets/`.

## 2026-10-22: Marin sweep, and one listing for irregular dates

The Oct 22 sweep (all 49 sources, Oct 22 - Dec 3) produced 41 new records. Two things worth keeping. First, a duplicate
almost went out: San Rafael's Day of the Dead was already in the database as "San Rafael Day of the Dead Celebration"
(1642), and name searches for "muertos" missed it; the venue check (rule 18) caught it before the workbook was sent. The
venue check is the one that matters. Second, Alexandra asked for the Mill Valley ShaBabies to be one recurring listing
rather than seven one-offs, although its dates follow no ordinal. The app has no "list of dates" field, so it became a
Weekly record with seasons split at New Year and the other Fridays skipped, with `expires` so it does not return next
year: the Pavilion Playgroup shape, now written down as the pattern.

## 2026-10-22 (evening): Kitsch + Sync goes live, and a sponsor cap nobody knew about

Kitsch + Sync signed a 3-month Featured sponsorship. The same evening their flyers became 8 partner events (after four
rounds of mockup edits: titles, "Food/PlayZone passes for sale", Families, Community Event) and their Featured ad went
live. Three things worth keeping:

- **The strip could only ever show two sponsors.** `withAds()` sliced `activeAds` to 2, a limit written when there was
  one sponsor. The third ad loaded without error and simply never appeared; it was caught only because the ad was
  previewed locally before pushing. Now `MAX_FEAT_ADS = 9` (Alexandra). Lesson: preview a new sponsor on the real page,
  not just the mockup, because a silent cap looks exactly like "nothing to show".
- **`socials.facebook` needs a page slug.** Their Facebook page is a `/people/<name>/<number>/` URL, and the Follow
  button took the first path segment, so 8 live listings showed a button reading "people" until it was removed.
- **A hand-typed "Coming up" list on an ad page goes stale.** It was built from code-less offers, then removed at
  Alexandra's request; an automatic version (reading the sponsor's partner events) was offered and not taken.

The same day, a backspace byte landed in a CLAUDE.md path again (a `\b` inside a Python string written through a shell
heredoc), the trap the rulebook already describes. Caught by `cat -A` and fixed in `97314e7`. Write doc edits from a
script file, or check for control bytes before committing.

## 2026-10-24: a cloud-drafted post meets a changed offset

The king tide post was drafted on the phone on Oct 23/24 with the tide table's +1.07 ft adjustment. The same day another
phone session raised the adjustment to +1.25 ft, so by the time the post reached the desktop its closure windows were
15-35 minutes short of what the web app's own table implied. Caught only because the windows were recomputed from
`tides.json` before scheduling rather than taken from the handoff. Recomputing also exposed a rounding mismatch: the
app's `toFixed(1)` shows 7.25 as 7.3, Python's `round()` gave 7.2. **A handoff's numbers are a snapshot; re-derive them
from the current data before publishing.**

The phone inbox worked as designed for its first real batch, with one snag: it proposed item 74 for Golden Gate
Gymnastics after another session had already taken 74. Item numbers are not reserved across sessions.

Also: Alexandra asked that public copy never say "every family event", because the web app leaves out many paid events.

## 2026-10-29: the Marin sweep read twice, and a Pittsburgh brewery in the Napa list

Alexandra asked for the weekly sweep (Oct 29 - Dec 15), stepped away, and on her return asked one question before
reviewing: had every MD file been read, and the process followed exactly? The honest answer was no. The MD files had
been skimmed, several pages keyword-searched rather than read, the ten MCFL branch pages skipped, and the `--venue`
lists filtered instead of read whole. She said to read everything in full and update the workbook. The second pass
changed the result in four ways: two "new" candidates were already records (South Novato Ingrid Dec 23/30, 1627/1628),
a real event had been missed (Novato's Skeleton Scavenger Hunt, filtered out because it started before the window), a
"new" San Anselmo Crafternoon was its own record's themed edition (rule 27) and exposed 45's wrong rule, and 626 turned
out to duplicate 1157. **The shortcuts were exactly where the errors were.** The sweep was processed the same day
(34 records, 25 fixes, `14dc088`), after the Record Fixes column came back blank twice: the saved file did not yet hold
her answers.

The Napa sweep the same evening read all 30 sources in full and turned up the bigger problem: the Lincoln Avenue
Brewery URL that the 2026-08-21 sweep had "corrected" to `lincolnavenuebrewery.com` belongs to a brewery in Bellevue,
Pennsylvania. Three Monthly records (905-907) and the Saturday time on 530 had come from it, and had sat live for two
months. Nothing checks that a venue's website is in the venue's town; reading the footer would have. Calistoga's LAB
runs a GoDaddy site under its BBQ business (LocalQ 707). Alexandra also asked why Napa took so much longer than Marin:
Marin's biggest sources are raw feeds, while Napa's are script-built lists behind "Load more" buttons, each event on
its own page.

## 2026-10-29 (evening): a hashtag rule read two ways, and files nobody meant to move

Alexandra asked that every Instagram post carry "only 3 hashtags in the comments". That was read as the first comment:
templates, docs and memory were changed, and the Halloween post was edited minutes before it published to put its tags in
the first comment. An hour later, looking at a mockup, she asked for the hashtags "back within the slide", meaning the
caption. The second change was asked about first (caption, on the image, or both), which settled it in one exchange. **An
instruction about where something goes, given in a word or two, is worth one question before it is applied everywhere.**

While looking at the SMMC folder she found a `Downloads` folder of tax returns and lab results inside `OAA marketing\SMMC
Add`. The file times told the story: the review packet was moved into a new folder at 3:00:25 PM on Oct 25, and 21 seconds
later the first 57 files of her Downloads folder, in alphabetical order, landed beside it within two seconds, the signature
of a drag that was cancelled partway. The session logs showed no Claude command touching that folder. Windows records only
the account as owner, and Claude runs under the same account, so **the logs, not the file owner, are what clear or implicate
a session.** It also produced a filing rule: Sponsorship is money in (advertisers), marketing is money out (SMMC).

Two build traps from the same evening are in `social_media_and_marketing.md`: padding on a `.slide` shrinks every `cqw`
unit inside it, and `render_slides.py` names files from card labels, so a relabelled card leaves its old PNG behind.

## 2026-11-02: a tide table that was right in one column and wrong in the other

Alexandra said the Resources tide table didn't look right and asked for proof. NOAA's predictions were downloaded again
and laid beside `tides.json` and the live page. Every time and every high/low matched, but the heights didn't: the
generator had rounded NOAA's three decimals to one before saving, and the page then added the adjustment and rounded
again. With +1.50 ft the double rounding was harmless; with Lucky Drive's new +1.65 ft it moved 19 of 38 cells by
0.1 ft, and one 7.0 ft flood high showed as an unshaded 6.9. **Store the source's full precision and round once, at
display.** The proof she asked for was a plain table (NOAA value, plus the adjustment, the shown value) for two weeks,
which made the fix easy to trust.

## 2026-12-07 (phone session)
- **Instagram:** the four remaining scheduled posts were turned into Metricool **drafts** (not deleted) at Alexandra's request; she wants to repost them in January. New ids: tag post 458492683 (was Dec 8), Hot Tip #7 458492900 (was Dec 9), tag post 458492968 (was Dec 15), Hot Tip #8 458493056 (was Dec 16; holiday-banner wording will be stale in January). The Dec 6 week-ahead post (454689227) left the scheduled list, so it presumably published; not yet confirmed on Instagram, and `ig/week_ahead_dec7/` stays until she approves deleting it.
- **Holiday weekend #2 carousel (Dec 11-13)** drafted from the #1 builder in `ig/holiday_weekend_dec11/`: Fri 10, Sat 19, Sun 15 = 44 events (ids in `caption.md`; recurring How to Warm a Dragon, Bloom After Dark and the Elevated pop-up included this time). Changes on her review: Saturday text larger, town names darker on all day slides, end slide now has a tilted phone showing the app home page (headless screenshot, test sign-in, writes blocked). "Faire" spelling kept (organisers' names). First comment chosen: the gingerbread one. MVLY Holiday Faire 1977-1979 checked against the 2026 page (its URL path says 2025, the content is 2026): all match. Approved but NOT scheduled: she will schedule it nearer Wed Dec 9, 4:30 PM.

## 2026-12-08 (weekly sweep, desktop)

- **Marin weekly sweep, window Dec 9 – Jan 4.** All 55 sources attested (`check_docs.py --attestation` complete). Review file: `daily_sweep_2026-12-08_review.xlsx` (Dropbox, OAA maintence and content): 25 candidate rows (8 Learning Bus from the December PDF, 7 Lark holiday screenings, 3 Friends of China Camp walks, CM Town Band holiday concert, Hamilton caroling, Frozen Sing-A-Long and Noon Concert at Throckmorton, Once Upon A Holiday at Cavallo Point, PBK Holiday Craft, Stinson Beach ornaments), 10 record fixes (cancellation ALERTs for 16, 175, 1627, 1628, 2157; skips for 13, 21, 39; notes for 1929 sold out and 2193), 13 questions, Metta comparison tab. **Processed the same day (Alexandra's decisions):** 24 events added, ids 2227-2250 (Learning Bus 2227-2234, Stinson ornaments 2235, CM Town Band 2236, Hamilton caroling 2237, Throckmorton Noon Concert 2238, China Camp 2239-2241, PBK Holiday Craft 2242, Lark films 2243-2249, Tour de Lights 2250 on her Q5 answer). Skipped on cost: Frozen Sing-A-Long, Once Upon A Holiday. Her Q13 'add' for the Jingle Bell 5K was already live as 1981 (the duplicate check caught my copy, removed before commit). Q4: ALERTs on BelTib Friday Toddler Storytime (5) for Dec 11 and 18. Q2: Kitsch + Sync Featured card note now carries the Early Bird special (ads.json, at her request). Q3 and Q6 went to open items (zzg Kitsch times, new zzo Metta 2175). **The 10 Record Fixes came back with blank Decisions, so none were applied; asked her.**
- Not fully read: #47 Barnes & Noble (Claude in Chrome was not connected; the in-app browser loaded both month grids with no in-store events, but day clicks showed no detail line), #9 Enjoy Mill Valley (Cloudflare, not bypassed), #1 Marin Mommies Dec 11-13 roundup (not published yet). Instagram for #46 and #52 read logged-out in the in-app browser.
- Sweep tools now live in Dropbox `OAA maintence and content\sweep_tools\` (h.py, libs.py, mm.py, past.py, fetchall.py, feeds.py, body.py, pw.py, sponsors_headless.py, build08.py), so a cleared scratch folder no longer loses them.

## 2026-12-08 (desktop sync)

- Phone inbox applied to open items (item 15: holiday weekend #2 approved, not scheduled, aim Wed Dec 9 4:30 PM; the four Dec 8-16 posts are Metricool drafts for January). Holiday weekend #2 slides and caption copied to Dropbox `Instagram slides\holiday_weekend_dec11`.
- **Pacific-date fix confirmed in production:** the Dec 7 run that landed at 8:27 PM PT (04:26 UTC Dec 8) dated itself 2026-12-07 and removed nothing; under the old code it would have purged Dec 7's events. No run on the new 1:17 AM schedule had landed by Dec 8 11 AM PT (GitHub still starts scheduled runs late). The log's `Time:` line is the runner's UTC clock (cosmetic).
- Health: 553 events, max id 2226; all lints clean; self-test 107/107; duplicate scan 4 known pairs.

## 2026-12-08 (phone session)
- **Jumping Jacks (52, 53):** dated ALERTs for no class Dec 8, 22, 24, 29, 31 (San Rafael Library & Rec Instagram).
- **Social Klub source #46 run:** nothing new on the website (Bluey 2190, Hiccapop 2193, gingerbread 2191/2192 all match); Frosty Tree Ornament ($5 add-on, Dec 5-20) offered for Holiday Happenings, not added; Instagram unreadable without login.
- **Pill lint blind spot fixed (rule 31):** Alexandra saw Pavilion Play Group's cost pill wrap to a third line. The lint counted a pill that wraps inside itself as one row. `_pill_rows()` now counts every line; self-test added (107/107). Five costs shortened: 1156/1158 `$10 drop-in · punch cards`; 2103/2104/2106 `Free entry · paid extras` (old wording moved to notes).
- **Novato Library Family Play Date (2223-2225):** Tue Dec 15, 22, 29, 10 AM, while storytime is on break (novatolibrary Instagram); id 11's Dec 15 ALERT became `skip: 2026-12-15`. Ids 2224/2225 reuse numbers the Dec 7 purge freed (offered to renumber; no answer).
- **Caroling at the Depot (1951, Dec 13):** flyer matched the record; snacks line offered, not added.
- **Christmas Pageant and Holiday Service at MV Episcopal Church (2226):** Thu Dec 24, 3-5 PM, Church of Our Saviour, 10 Old Mill St; title is Alexandra's; date from the church's Dec 6 bulletin.
- **Instagram accessibility guide (@design.rehab.services, Dec 7):** only the caption and comments were readable without login; slides not read.
- **Phone inbox:** new Taxes open item (2026 tax year: $250 SMMC fee + consulting fees paid to Alexandra Saavedra).

## 2026-12-09 (phone session)
- **Bay Area Discovery Museum Free Day (2251-2253):** Wed Dec 9, Sat Dec 12, Wed Dec 16, 10 AM-4 PM, cost 'Free for Marin residents', from the museum's flyer (Nextdoor); not on the museum's website. Retitled 'Free Day @ Bay Area Discovery Museum' at Alexandra's request.
- **VMA Reopening Celebration (2254):** Sat Jan 9, 12-5 PM, Marin Center, featured; from themarincenter Instagram (county site blocks the cloud session).
- **BelTib cookie decorating (2196):** time 3:30-4:30 PM, ages All ages, description from the library's Instagram.
- Caroling at the Depot / Cafe Aroma caroling (1989): already listed, no change.
- **Marin Mommies Dec 11-13 post reviewed:** all Marin items already listed or previously declined; Ornament Painting (MAGC) and Teddy Bear Tea (Le Petit Jardin, St. Vincent San Rafael, not Mill Valley as MM said) skipped by Alexandra; Chanukah Glowfest held (2026 date not confirmed).
- **Holiday weekend #2 carousel:** added Tour de Lights 2250, It's a Wonderful Life 2243 and BADM Free Day 2252 (47 events; Saturday fits 21 rows with td line-height 1.2); end-slide screenshot retaken with the clock set to 7 AM; SCHEDULED Wed Dec 9, 4:30 PM PT, Metricool 461263060, images checked by md5.
- Drafted an Instagram comment for @thelocalhypegirl's post (what the app is first, why Alexandra built it last); she posts it herself.

## 2026-12-15 (desktop): held Dec 8 record fixes and phone sync

- **Dec 8 Record Fixes:** Alexandra said "Apply all 10". Applied 7: cancellation ALERTs 1627 (Dec 23), 1628 (Dec 30), 2157 (Dec 18); skips 13 and 21 (Jan 4), 39 (Dec 22, 29); 1929 "Sold out." Not applied: 16 (Dec 14) and 175 (Dec 12) had passed, 2193 (Dec 14) had left the app. The workbook now shows 'apply proposal' on all ten rows, so the blank read on Dec 8 was probably from before that edit was saved.
- **Phone inbox applied:** open items 89 (Meta API) and 90 (Taxes) added, 58zzp JCC follow-ups, 58zzo and 58zs closed, items 15, 21 and 78 updated. Template A's desktop builder now makes the tilted-phone end slide, checked by rendering it beside the published Dec 13 slide. Holiday weekend #2, week ahead and Emperor Tides folders copied to Dropbox; `ig/holiday_weekend_dec11/` deleted (approved 2026-12-10).

## 2026-12-15 to 2026-12-16 (phone session, continued)

- **Larkspur Preschool Storytime with Toni (2275):** Thursdays 3:30 PM, Larkspur Library, Jan 28 - Feb 25 2027 (Seasonal), from the library's Instagram story.
- **Marin Mommies Dec 18-20 roundup checked (discovery only, each confirmed at the organiser):** added **2350 San Anselmo Winter Market Walk** (Sat Dec 19, 4-8 PM, downtown San Anselmo, free; free lighted necklace at the Chamber table; source instagram.com/p/DhBMo9RoQol) and **2351 Disney's Frozen Sing-Along** (Sun Dec 20, 3-5 PM, Throckmorton Theatre, Mill Valley, featured; cost "Tickets required" because OvationTix is behind Cloudflare and the price could not be read). Already in the app: 82, 969, 2148, 2140, 2188, 1928, 64, plus the Light Spectacular and gingerbread houses in Holiday Happenings. **Skipped on purpose, do not re-propose:** Crown & Crumpet Holiday Tea (Marin Art and Garden Center, Dec 20-23, from about $103), Forage & Print workshop (sales ended), Winter Solstice Sound Bath (adults), Throckmorton Chorus concert, The Secret Garden final weekend (ages 9+; only the pay-what-you-will matinee was ever added), Light Spectacular string performances (not on the county page); Bay Area Discovery Museum is the standing exclusion.
- **Instagram, all at 5:00 PM PT (Alexandra: "Schedule everything for 5pm"), images verified by md5:**
  - Holiday weekend #3 (Dec 18-20, 27 events incl. 2350/2351), Wed Dec 16, Metricool **471755963**, `ig/holiday_weekend_dec18/`. Cover "Lights, carols and Santa's last stop."; first comment "Real talk: how many elves have moved in your house this week?" (a "five sleeps left" comment was dropped: wrong on Dec 16).
  - Emperor Tides flood post, Thu Dec 17, Metricool **470662096** (was 468356865 at 4:45 PM), `ig/emperor_tides_dec19/`.
  - Week ahead Dec 21-24, Sun Dec 20, Metricool **470662125**, `ig/week_ahead_dec20/`: solstice 2261, Social Klub 2194, and on Thursday "Pop-Up Pageant! Christmas Eve Children's Pageant at Church of Our Saviour" (2226; church's spelling), which replaced the Lark Nutcracker. First comment "Winter break, day one: are you a schedule family or a pajamas-till-noon family?"
  - Nothing scheduled after Dec 20; the four January reposts (tag posts, Hot Tips #7/#8) are still Metricool drafts.
- **Calendar:** "Visit with Mayza Wilson", Sat Dec 19, 8-9 AM, on Alexandra's Google Calendar; no invite sent (email unknown).
- Health: 563 events, max id 2351; all lints 0; duplicate scan 5 known findings (the 3 recurring pairs, 2059 vs 2347 two different Napa NYE parties, and 2308 vs 175 on Jan 9, open in the phone inbox).

## 2026-12-13 to 2026-12-15 (phone session)

- **Angel Island State Park 2027 'Sea You, Saturday!' (Instagram flyer, 2026-12-15):** Alexandra chose the kid-friendly ones only, all added now, cost Free: ids 2267 Second Day Bike (Jan 2), 2268 Island Scavenger Hunt (Feb 13), 2269-2271 4th of July Weekend (Jul 3-5), 2272 Kayaks & Harbor Seals (Aug 21), 2273-2274 Fleet Week Weekend (Oct 9-10). Time TBA on all: fill in times and details from events.parks.ca.gov as each is posted. Skipped as adult-leaning: baking class, Spanish-American War, film screening, State Parks Week, WWII, mahjong, art talk.

- **New optional event field `feature_window` {from, to}** (index.html `inFW()` in `selectFeatured()`, build 2026-12-15.1), approved by Alexandra 2026-12-15: inside the window the record gets a guaranteed Featured slot like a pin, skips the 6-day look-ahead and the 3-per-town cap, and keeps its real date on the card. First use: id 2266 (free JymBabies, Jan 27), window Jan 20-27 2027, plus featured:true. Tested headless on simulated dates in a normal and a crowded week (20 fake festivals): shown Jan 20-27 in both, gone Jan 28.

- **Emperor Tides flood post (Dec 19-27)** built and SCHEDULED Thu Dec 17, 4:45 PM PT, later moved to 5:00 PM (now Metricool 470662096; first id 468356865, images
  verified by md5; `ig/emperor_tides_dec19/`, builder `build_emperor_tides.py`, a copy of the Prince Tides builder).
  Cover "The ~~King~~ Emperor Tides are here." (King struck out in red), "Bigger than the November tides" (true: Dec peak
  8.5/8.6 ft vs Nov 8.3/8.4 ft), "could flood". Nine compact day rows per station, axis 6 AM-4 PM; every day floods at
  both spots. Toolkit slide "Thank yourself Christmas morning."; end slide is the Template A phone slide. Caption short,
  no heights; first comment "Santa's swapping the sleigh for a paddleboard this year. Do you have your canoe ready!?"
  **Alexandra's preferences for flood captions: short, say "could flood", no tide heights.**
- **JCC winter check (source #6, read raw):** JymBabies Mill Valley (59) got no-class ALERTs Jan 18, Feb 15, Apr 5;
  Family Connections Tu B'Shevat added (2264, Sun Jan 24, Mill Valley). Rachel Weiss answered Alexandra's email:
  MusicBabies San Rafael winter Mon Jan 11 - Mar 29 (954, skips Jan 18, Feb 15, $250 / $30 drop-in); Mill Valley
  MusicBabies cancelled (955 Inactive); Purim Palooza Sun Mar 21, likely 11-2 (2265, public note "time to be
  confirmed"); Jr Jews and JBaby Purim Fri Mar 19, 5 PM, held until confirmed. Mill Valley programs are at JCC South,
  36 Tiburon Blvd (Alexandra confirmed). Side by Side partnership offered (10% code): **skipped for now**.
- **OAA partnered event:** "Free JymBabies Indoor Play at JCC. OAA Partnered Event!" (2266, Wed Jan 27, 9:30-11 AM,
  San Rafael, free); regular JymBabies 58 skips that date.
- **Pricing:** JymBabies 58 showed $15 (cost and Spanish description); now $20 drop-in / $180 for 9 + 1 free, on 58
  and 59. Shabbat ShaBabies is always free (Alexandra): 1364-1367 changed from "Not listed" to Free.
- Health: 522 events, max id 2266; all lints 0; duplicate scan 3 known findings.

## 2026-12-09 to 2026-12-12 (phone session)

- **Instagram:** Holiday weekend #2 carousel (Dec 11-13, 47 events) published Wed Dec 9, 4:30 PM (Metricool 461263060, instagram.com/p/Dgv3y-NDN4V). Week ahead Mon Dec 14 - Thu Dec 17 scheduled Sun Dec 13, 4:30 PM (Metricool 463227090; events 2196, 2253, 2143; images checked by md5).
- **Template A end slide is now standard** (Alexandra 2026-12-10): the app inside a tilted phone on the right, logo, name, tagline and COMMENT "OUT" on the left. Builder, render script, logo and `app_screenshot.js` (retakes the home-page screenshot for a given date, so no stale ALERT shows) are in `templates/template_a/`.
- **Connect Claude to Instagram (Meta API):** no connector exists in the directory; the Meta developer app and token route is saved as a new open item for the desktop.
- **Phoenix:** partner events 2255 (En Plein Air: Historical Fiction Book Club, Tue Jan 19, 6:30 PM, Mill Valley TBA) and 2256 (So You Want to Write a Children's Book?, Wed Jan 27, session 1 of 3; Feb 24 and Mar 31 not listed separately, and no Artist's Way listings, Alexandra: skip).
- **Metta (item 58zzo):** the Dec 8 sweep's finding that Gentle Prenatal (2175) was missing from mettayogastudio.com/mama was wrong; the raw page lists "Gentle Prenatal, Mondays 6:45 pm in San Rafael". The sweep had used a summarizing fetch; read sponsor pages raw.
- **The Cave:** at Alexandra's request (their email), sweep source #56 (Kids' Night Out, Ninja Night, Sunday Open Gym; camps skipped) and partner listings 2257 (Kids' Night Out: Winter Wonderland Night, Sat Dec 19, 4:30-9 PM, Corte Madera), 2258 and 2259 (Open Gym, Sundays 9-11 AM, Corte Madera and San Rafael, 6+, $32.70). No 2027 Ninja Night dates posted yet. Alexandra is emailing them about holiday Sundays (Dec 20, 27), 2027 Ninja Night and Jan/Feb KNO dates, 25 vs 425 Dodie St, and open gym ages/price.
- **More events from Alexandra's Instagram screenshots (2026-12-10):** Bear Valley Holiday Open House (2260) and Light the Longest Night at the Point Reyes Lighthouse (2261), both Mon Dec 21, details from ptreyes.org; Liz & Megan's 12th Annual Holiday Toy Drive (2262, Sat Dec 12, The Village Italian Restaurant, Novato; flyer only, contact email in `contact`); Flannel Fest, Pladra's holiday open house (2263, Tue Dec 15, Mill Valley Lumber Yard; flyer only).
- **The Cave answered (2026-12-12, Kevin Bull):** holiday open gym Dec 20/27 is Corte Madera only (2259 skips both dates; dated ALERTs on 2258, checked with `getAlertNote`); 2027 Ninja Night dates not up yet; KNO dates post 2-3 weeks ahead; San Rafael is 25 Dodie St (425 on their contact-page map is a typo); Corte Madera sometimes appears as 405; open gym 6+ and $32.70 confirmed. Source #56 updated.
- **Lesson:** the container clock is UTC; at 4:37 PM Pacific it already read Dec 11, and the Cave work was first stamped with the wrong date. Fixed before sync. Always run `TZ=America/Los_Angeles date` before writing a date.

## 2026-12-06 (desktop sync)

- Phone inbox applied (item 15: the Dec 2 carousel, Dec 3 Prince Tides post and Dec 6 week-ahead post all PUBLISHED per Metricool; item 21 Metta 2222; rule 31 pill lint). Slides for flood_dec4 and week_ahead_dec7 copied to Dropbox Instagram slides. No stray post from the desktop's interrupted Dec 2 Metricool call (only 451496589 exists for the carousel).
- **The daily job removes a day's events while that day is still running in Pacific time.** `scraper.py` uses `date.today()` on the GitHub runner (UTC), and the runs land late in the Pacific day (Dec 6 01:36 UTC = Dec 5 5:36 PM PT; Dec 7 01:49 UTC = Dec 6 5:49 PM PT). The Dec 7 UTC run removed 31 events dated Dec 6 at 5:49 PM PT, including evening events still on (e.g. menorah lightings) and the phone's 2224 and 2225. **Fixed the same evening with Alexandra's sign-off ('Yes, push it'):** `scraper.py` now uses `pacific_today()` (America/Los_Angeles via zoneinfo, with a fixed-offset fallback) for the purge, the seasonal flip and the dates it writes. Replay of the Dec 7 01:49 UTC run: nothing removed; the same 31 go on Dec 7 Pacific. **Then (Alexandra: run the jobs earlier):** daily.yml moved to **1:17 AM PST (09:17 UTC)** with the backup at **7:17 AM PST (15:17 UTC)** (an hour later in daylight time; off the top of the hour, where GitHub queues scheduled jobs longest), the step filters updated to the new cron strings, and the freshness check, the 1st-of-month audit check and the commit message now use the Pacific date — the freshness check would otherwise have failed any run after 4 PM PT once scraper.py wrote Pacific dates. Why it surfaced now: of 159 runs Aug 1 - Nov 5, 13 landed after UTC midnight; of 58 runs Nov 6 - Dec 6, 24 did (daylight saving ended Nov 1, and GitHub began starting the scheduled runs hours late). Health after: 549 events, max id 2222.

## 2026-12-04 (phone session)

- Instagram (item 15): Alexandra skipped a Saturday Dec 5 post and chose a Sunday evening week-ahead post with three Mon-Thu events: Pet Nights with Santa (1743, Mon Dec 7), Fratello Marionettes (1805, Thu Dec 10) and the Nutcracker Puppet Show (2195, Thu Dec 10; swapped in for Hanukkah at Marin Country Mart). Template A, 5 slides. `build_template_a_4x5.py` is not in the repo, so the layout was rebuilt from the Nov 29 slides in `ig/week_ahead_dec7/build_week_ahead_dec7.py`. Scheduled Sun Dec 6, 4:30 PM PT, Metricool 454689227 (was 454688496 before the first comment was changed to "Pet photos with Santa: matching outfits for you and the dog, yes or no?").
- Ross Winterfest (2203): address set to Ross Common at Marin Art & Garden Center, 30 Sir Francis Drake Blvd, and the Pixie Park Winterfest Bake Sale (2:30-5:30 PM, proceeds to Pixie Park Co-op) added to both descriptions, from Boulevard Marin's Instagram post. Event time stays 2-5 PM per Ross Auxiliary. `ef42b63`.
- Marin, Local for the Holidays Market (1858): @thelocalhypegirl's last-minute call for a food vendor was not added (Alexandra: no change; the market is already listed).
- Marin Hiking Moms' December hike (Sat Dec 12, 8:30 AM, King Mountain Loop) from the group's WhatsApp: already covered by Monthly id 255 (second Saturday); no change.
- Added id 2225, Ceramics Open Studio & Holiday Market at Centered (Sun Dec 6, 11 AM-4 PM, 3020 Bridgeway Suite D, Sausalito), from Alexandra's screenshot of the flyer; free entry assumed (not on the flyer), no website found, `no_feature`. `7646328`.

## 2026-12-02 to 2026-12-03 (phone session, continued)

Health at the end: `events.json` 638 events, max id 2224; notes-lint, bilingual-lint, location-lint and the new
pill-lint clean; self-test 105/105; `check_docs.py` clean; duplicate scan 3 known findings.

- **Events added:** Path of Lights & Tree Lighting, Point Reyes Station (2220, Fri Dec 4, 4-8 PM, tree lighting 6 PM,
  toy drive); NPD vs NFD Battle of the Bells with Santa, Novato (2221, Sat Dec 12, 10 AM-1 PM, Santa 10-12).
- **Fixes:** Jolly Thursdays at Marin Country Mart (2141-2143) are 3-5 PM, not 11-5 (descriptions reworded, notes
  cleared); Downtown San Rafael storytime (24) skips Dec 18, Dec 25, Jan 1, Jan 8 (library flyer); Metta Mama costs
  shortened to "$35 drop-in or membership · first class free"; Little Angels (743, 744) ages "3mo-5yrs".
- **Tideline Marin (tidelinemarin.com)** added to Resources → Self Serve Resources (bilingual), build 2026-12-03.1
  (`9d4642b`), and to the Prince Tides toolkit slide.
- **Prince Tides flood post (`ig/flood_dec4/`, Dec 4-8)** scheduled **Thu Dec 3, 4:45 PM PT** (Metricool 453087652,
  images verified by md5). Closure bars are **the high tide −30 min to +90 min**, rounded to 5 min (Alexandra
  2026-12-03), on any day whose highest high is 6.9 ft or more as shown (+1.50 ft); time axis 7 AM to 12:30 PM.
- **Pills: max two rows on every card (rule 31, `--pill-lint`).** Alexandra asked that no card show more than two
  lines of pills (type, ages, cost). Measured every live card in headless Chromium with the Jost font at 375 px in
  both languages and shortened 16 records' ages/cost (detail moved to notes): 436, 735, 1166, 1445-1449, 1850, 1852,
  1956, 2167-2169, 2179; 1847 and 1852 times shortened too (`1355756`). **Her calls:** a "Happening now" / "Ended"
  status pill may make a third row (about 60 cards do while live); 360 px Android widths are not enforced (2170-2174
  and 26 wrap there). New `check_duplicates.py --pill-lint` models the card row in Python (Jost glyph widths,
  card-meta = 341 px minus the time column, pill = text + 28 px, gap 3 px); calibrated against the browser on all
  1,188 card views, never under-counts; flags 22 of the old 24 views (the other two: 735 is out of season, and a
  faithful render showed the old 1847 fitting after all). **If the card CSS changes, re-measure** with a headless
  render of `cardHTML()` inside a `.cards-body` div at 375 px. 4 self-tests.

- **Metta Winter Kids Yoga Series (PreK-3rd Grade), id 2222** (Alexandra 2026-12-03): Mondays 4:15-5:00 PM, Jan 25 - Apr 5
  2027, skip Feb 15 (ski week), ages 4-8, $35/class or $250/series (from mettayogastudio.com/events/sa-rafael-kids-series-kfwrg;
  $35 from Alexandra). Partner record copied from 2167. The fall series 2167 now also reads "$35/class or $250/series".
  The duplicate scan pairs 2167/2222 (same Monday slot, seasons do not overlap); CHECKED notes on both.
- **Sausalito Books by the Bay Annual Holiday Party, id 2223** (Sat Dec 5, 10 AM, free, every child gets a book; from the
  store's Nextdoor post and flyer, with Literacy by the Bay). The Fairfax Library toy & clothing swap (Dec 5) was
  already listed as 2006.
- **Bel Marin Keys Holiday Craft Fair, id 2224** (Sun Dec 6, 10 AM-2 PM, BMK Community Center, 4 Montego Key, Novato;
  confirmed on bmkcsd.us; free entry assumed; `no_feature`, a shopping event).

## 2026-12-01 to 2026-12-02 (phone session)

Health at the end: `events.json` 642 events, max id 2219; notes-lint, bilingual-lint and the new location-lint clean;
self-test 101/101; `check_docs.py` clean; duplicate scan 3 known findings.

- **Dapper Dog (2202):** the unnamed "great cause" question closed by Alexandra (not pursued; inbox entry for item 58).
- **Mill Valley storytimes indoors.** Alexandra spotted Toddler Storytime with Miranda (37) still showing the Outdoor
  Amphitheater in December. LibCal puts it and Ingrid's Spanish Storytime (16) in the **Creekside Room**; both moved
  (venue, notes, Indoor), 37's Spanish description no longer says outdoors, and both addresses no longer begin "Old Mill
  Park Amphitheater". Holiday cancellations from LibCal added as skips: 16 (Dec 21, 28, Jan 4, Jan 18 MLK closure),
  37 and 1417 (Dec 23, 30). **Left alone at Alexandra's call:** Family Storytime (18) has no Saturday sessions on LibCal
  in January, and Storyteller Spotlight (965) none on Jan 7; recheck next sweep.
- **Location audit and rule 30 (`--location-lint`).** Alexandra asked for an audit of card-vs-text location mismatches
  and a control. Found the same shape at San Anselmo: 21, 33 and 82 said in prose that they move to the Town Council
  Chambers November-March while the card said Imagination Park; moved for the winter (525 San Anselmo Ave, Indoor), with
  "back outside in Imagination Park from April" in both languages. New `check_duplicates.py --location-lint`
  (MOVED-PROSE and STALE-PROSE halves, address included), 9 new self-tests, replayed over all 606 saves of `events.json`
  (catches 16/37, id 41's South Novato and the Piccolo Pavilion leftovers). Written up as rule 30; added to the cloud
  and processing check lists. **April 2027 reminder** to move 16, 21, 33, 37, 82 back outdoors is in the phone inbox.
- **Children's Book Festival at Friends Books San Rafael** (2214-2217, Wed Dec 2 - Sat Dec 5, 10:30-4:30, 1016 C St,
  ages 0-12; cider and cookies Saturday), from a Nextdoor flyer, confirmed on friendsbookssanrafael.com/events (its
  "Tuesday, December 2" is a typo; the flyer says Dec 1-5, and Dec 1 was over when added).
- **Marin Mommies Dec 4-6 post** (discovery only, each item checked with the organiser): added Mayflower Chorus
  *Holidaze!* Sat 2 PM matinee (2218, Marin Center Showcase Theatre) and Marin Symphony Holiday Choral Concert by
  Candlelight Sun 4 PM (2219, St. Raphael Church). **Skipped by Alexandra:** Marin Ballet Nutcracker (Dec 5-6, 1 and 5 PM,
  Novato High; confirmed on marinballet.org/events via headless Chromium, Cloudflare blocks curl). Not added: The Secret
  Garden (only a senior matinee that weekend, ages 9+), out-of-county items. Fixes: Santa at West End Nursery (2011) now
  **Sun Dec 6, 1-3 PM** per the nursery homepage (was 11-2) and Free (Santa Cop toy drive photos); San Anselmo tree
  lighting (1946) mentions train rides from 4:30 PM.
- **Holiday weekend #1 carousel (`ig/holiday_weekend_dec4/`)**: now **45 events** (Fri 8, Sat 22, Sun 15): + Children's
  Book Festival (Fri, Sat), *Holidaze!* (Sat), candlelight choral (Sun), West End Santa moved to 1-3 PM. Builder tweaks:
  time column padding, a 37 px row height for 22 rows. Caption says 45; **first comment changed** to "Gift list status:
  not started, halfway, or wrapped and smug?" Still **not scheduled** (no time chosen).
  Later the same day (Alexandra): bigger text where there was room, Friday 32 px (35 and 33 wrapped names) and Sunday
  29 px, rows stretched so all three day slides end at the same place (`dayslide(..., rh=, fs=)` overrides); Saturday
  stays 25 px. Holiday lights about 60% bigger (thicker string) and the date-badge bow about 65% bigger.
  **Scheduled for Thu Dec 3, 4:30 PM PT** (Metricool 451376333, created 9:50 AM Dec 2); its five images, caption and
  first comment were checked against the final files (identical md5s). **Moved the same morning to Wed Dec 2,
  4:30 PM PT** (now Metricool 451496589) at Alexandra's request, to stay clear of SMMC's Thu Dec 3, 5 PM post.

## 2026-12-01 (desktop): weekly sweep, Dec 2 - Jan 4 (built, awaiting review)

- Phone sync first: nothing pending in the phone inbox; only the daily update and the Home Depot title change (435) since Nov 30.
- All 54 sources attested (`check_docs.py --attestation`: complete). Raw feeds wherever they exist (MCFL, both LibCals, BelTib, Strawberry, JCC, Marin Humane, Ronnie's, Reuse Alliance, Luma, Mill Valley and San Anselmo iCal); browsers for the Mart, Village, Klub, Marin Magazine, Kitsch (images), Glofox (week by week via the date picker) and both Sausalito list views (headless read them in full, not stripped); real Chrome for Barnes & Noble (every day cell, Nov 29 - Feb 6: no events) and the Klub/Kitsch Instagram.
- Not read in full: #1 (the Dec 4-6 Marin Mommies roundup is not published yet; Nov 27-29 read), #9 (Cloudflare), #42 (no December Learning Bus PDF yet).
- Workbook `daily_sweep_2026-12-01_review.xlsx`: 12 candidates (South Novato Ingrid Dec 23/30, Inverness Library 40th, Ross Winterfest, Nick's Cove Santa (Marin Mommies only), Call of the Sea Science Saturday, Slide Ranch Paper Making, Flora & Henri petting zoo at the Mart, four Lark Theater holiday screenings), 11 questions (BelTib Friday Toddler Storytime absent from the calendar, Novato Chess Club for Kids absent all window, FIT4MOM 2053 + new Playgroup/Hauke Park, Kitsch placeholders, Klub Bluey times, Metta comparison, JCC MusicBabies winter, the Lark as a source, two Holiday Happenings items, borderline candidates), 12 record fixes (holiday-break 'No session listed' alerts found by the MCFL reverse check, and a duplicate JymBabies alert).
- Venue check removed one would-be candidate: Goodie's Dec 12 holiday wreath is the 2nd-Saturday session of record 208.
- Dec 24/25/31 and Jan 1 gaps were not turned into fixes: the app's holiday banner already covers those dates.
- **Processed the same day** (`0c8347e`): 11 events — Ross Winterfest 2203, Nick's Cove Santa 2204, Call of the Sea 2205, Slide Ranch Paper Making 2206, Flora & Henri petting zoo 2207, Lark Theater 2208-2211, Metta Prenatal Sat 9 AM 2212 and Sun 1 PM Cloudbreak 2213 (her Q7 answer). Record fixes on 8 (old relocation note removed), 46, 494, 838, 859; 2053 Inactive. **Fix 14 was NOT applied and the Chess Club question was wrong**: both records (14 Mr. Brian, 873 Chess Club for Kids) are at South Novato, and the reverse check had compared them with the Novato branch; South Novato lists both on every date. Lesson: run the reverse check per record venue, not per town keyword. Source #55 The Lark Theater added; Holiday Happenings gained the Christmas House at West End Nursery and Santa's Mailbox in Ross. Held: Ingrid Dec 23/30 and Inverness 40th (blank decisions).

## 2026-11-30 (desktop): Belvedere Tiburon Library December newsletter

- Alexandra sent the library's December 2026 Kids Room newsletter (libraryaware.com) and said "Add all": Nutcracker Puppet Show (2195, Thu Dec 10, 4 PM), Holiday Cookie Decorating Crafternoon (2196, Tue Dec 15, 3:30 PM; weekly Crafternoon 39 skips that day), Pokémon Club (2197, Wed Dec 9, 3:30-4:30 PM), THE HANGOUT! Dec 2, 9, 16 (2198-2200, 2-4 PM), Mandarin Storytime Dec 30 (2201). Friday Toddler Storytime (5) back to Active (the Nov 26 sweep had paused it). Open: the Hangout and the Afterschool Lounge (1734, 1913, 1918) share Wednesday afternoons; the newsletter lists only the Hangout; recheck the library calendar next sweep.

## 2026-11-28 to 2026-11-30 (phone session)

Health at the end: `events.json` 622 events, max id 2194; notes-lint and bilingual-lint clean; self-test 92/92;
`check_docs.py` clean; duplicate scan 3 known findings.

- **Events added (all from organisers' own posts or pages):** Novato Holiday Crafts Faire (2180 Fri Dec 4, 6-9 PM;
  2181 Sat Dec 5, 10 AM-4 PM; Margaret Todd Senior Center; free assumed; novato.gov blocks automated access); American
  Red Cross Adult & Pediatric CPR, AED & First Aid (2183, Tue Dec 29, 9 AM-12 PM, Margaret Todd Senior Center,
  Grown-Ups Only!, 14+, cost "Paid · register" until the price is known); Chanukah Celebration at Strawberry Village
  (2184, Tue Dec 8, 4-6 PM, hosted by Jewish Tiburon); Night Lights at Piper Park (2185, Fri Dec 11, 5-8 PM, Larkspur
  Recreation); Santa Saturdays at Bon Air (2186-2188, Sat Dec 5, 12, 19, 12-3 PM; Dec 5 carries the St. Vincent de Paul
  comfort-kit donation ask); Latkes & Lights at Bon Air (2189, Wed Dec 9, 5:30 PM, from @bonaircenter's graphic;
  bonair.com/event-list still shows the 2025 date).
- **The Social Klub (sponsor, source #46), Nov 30:** Alexandra sent the Klub's December Instagram post and asked why
  none of it was in the app. Added as partner listings: Meet Bluey (2190, Fri Dec 11, 10 AM; Bluey also at 12:30 and
  3 PM; $30 open play), Gingerbread Decorating with Babaloo Bakes (2191 1:30 PM, 2192 3 PM, Fri Dec 18, $42 incl. open
  play; **times from the website**, the Instagram post said 2:30 and 3 PM; Alexandra chose the website), hiccapop Play
  Lab (2193, Mon Dec 14, 3-5 PM, free) and Free Play Day (2194, Tue Dec 22, 9/10/11 AM, free, bookings open Dec 20).
  The last two were on Instagram only, not the Klub's website. Santa's mailbox was already on Resources -> Holiday
  Happenings (Nov 26 sweep). Bluey and the gingerbread class were on the website on Nov 30 but no listing had been made
  in the Nov 26 sweep: why is for the desktop to check in that workbook (phone inbox), along with adding the Klub's
  Instagram to source #46.
- **Desktop check, 2026-11-30:** the Nov 26 sweep workbook (`daily_sweep_2026-11-26_review.xlsx`, Attestation Log row 46) read thesocialklub.com/events-and-activities in headless Chromium and recorded "none new: dated items are past (E is for Etiquette Nov 17, ceramics Nov 19, Hiccapop Play Lab Nov 23)"; Questions row 14 also says "No new dated Klub events are posted". So Bluey and the gingerbread class were not on the page the sweep saw. Either the Klub posted them after Nov 26 or the headless read stopped short of them; there is no way to tell now. Fix: source #46 now also reads @the.social.klub on Instagram every sweep, and the events page is read in a real browser and scrolled to the bottom.
- **Dec 1 (phone):** Muir Beach Holiday Arts Fair Sunday hours set to 10 AM-4 PM (2008, from the fair's flyer); 435
  retitled "Kids Craft Workshop @ Home Depot"; added Free Pet Photos with Santa at The Dapper Dog (2202, Sat Dec 5,
  10 AM-2 PM, Mill Valley). **Holiday weekend #1 carousel (Dec 4-6) drafted and approved**: 5 slides (cover, Fri, Sat,
  Sun, end; one slide per day, as the Halloween weekend post), cover "Holiday weekend #1 in Marin / Tinsel, trees and
  tons to do.", silver star, holiday-light garland; 41 events (2203, 2204 and 2208 from the desktop's sweep added at Alexandra's request). Staged in
  `ig/holiday_weekend_dec4/` with caption, first comment, event ids and builder. Not scheduled.
- **Already in the app, nothing changed:** Bouncy Ball New Year (923), the Civic Center Narnia movie (1726), Milkweed's
  Music with Megan Dec 5/19 (covered by 1353's 1st and 3rd Saturdays).
- **Skipped by Alexandra:** Ebb & Flow Collective Sunday Community Dips (Sausalito, 7 AM, adults; beach unknown);
  Pronzini Trees & Greens at Bon Air (a tree lot, not an event).
- **Rule (2026-11-26):** always use Pacific time, never UTC (CLAUDE.md cloud standing instructions).
- **Instagram:** the Sun Nov 29, 5 PM week-ahead post (Metricool 443737031) **did not publish**: Metricool returned
  "You have reached your Metricool account limit." Slides and caption were sent to Alexandra to post by hand. Giving
  Tuesday (Dec 1, 9 AM, 439872036) and the four later December posts still showed as pending on Nov 29.
- **Sponsors:** Alexandra asked on Nov 28 why the Metta and Phoenix cards were not showing; the desktop launched both
  the same day (section below).

## 2026-11-28 (desktop): The Phoenix and Metta Featured cards launched

- Alexandra: "launch everything for the Phoenix and Metta, now live."
- `ads.json`: Metta's start moved from 12/01 to 2026-11-28 (end 2027-02-28); new ad `phoenix-bookshop` (live 2026-11-28, no end), built from mockup v9.
- `index.html` (build 2026-11-28.1): optional ads.json `feature` block for a sponsor's featured event (tile name/meta, lead position, a top image in place of the logo, and a Featured event section with a Sign up button), shown until `feature.until`, then the normal card returns by itself; `tile_icon_fill` for a round logo that fills the icon. Phoenix's feature (The Artist's Way, Jan 12) runs to 2027-01-11. Checked on Nov 28 and Jan 15: no console errors.
- The phone inbox entry for the Phoenix card is applied.
- Later the same day: **Metta's live card did not match approved mockup v11** (it used the standard sponsor layout and I had dropped the $59 intro-offer line). Alexandra: "The purpose of the mockups are that they should look exactly like what is going to go live." Both sponsor cards rebuilt to match their mockups exactly (build 2026-11-28.3) with new optional ads.json fields: `order` (section order, incl. a separate `contact` section), `hours_style: "table"` (rows with `name`/`place`/`sub` give v11's four-column class table; rows without `name` give a two-column hours table), `locations` (several Where rows), `tag_style: "pill"` (outlined pills); Phoenix tile tint 0% (white, as v9). Checked side by side with the mockup PNGs.
- Then (Alexandra): Metta's $59 intro-offer line removed (mockup v12); offer wording now "reserve your spot on the schedule" (not all classes are in San Rafael); **Fri 9:15 AM Prenatal Yoga** added to the card and as partner event 2182 (mockup v13, live card checked against it). Build 2026-11-28.5.
- Earlier (Alexandra): on The Phoenix card, About moved directly below the Featured event (any ad with a live `feature` now shows About right after it); build 2026-11-28.2.

## 2026-11-27 (desktop): Metta Mama Yoga Studio goes live

- Alexandra approved all of it: the 12 weekly partner classes (ids 2168-2179, from mettayogastudio.com/mama), the Fall Kids Yoga Series (2167, added earlier the same day) and the v11 Featured card.
- Featured ad `metta-mama` in `ads.json`, live 2026-12-01 to 2027-02-28 (3-month Featured Partner).
- `index.html` (build 2026-11-27.1): new optional ad fields, all backward-compatible: `tile_border`, `tile_border_w`, `tile_tint`, `tile_glow` (per-sponsor tile styling), offer `url`/`url_label`, `about_strong` (bold About line), `tags_link` (link under Details). Checked with the date set to Dec 2: tile, card, both links, no console errors.
- Source #54 added to `sources/marin.md`: every week, check class times, days, locations and adds/removals, and propose new events from the page.

## 2026-11-27 (phone session, synced on the desktop)

- **Mill Valley Historical Society walks (Nov 27):** each start time split into its own listing (the 11 AM Sloughs to
  Streets walk; the 10 and 11 AM Downtown Landmarks walks), alongside 2136/2137; all past now and dropped by the daily update.
- **Added:** French Story Time @ Milkweed (2166, Fri Dec 4, 10 AM, Milkweed Kids, Mill Valley).
- **Rule:** always use Pacific time, never UTC, for today/tomorrow and dates (CLAUDE.md cloud standing instructions;
  memory note `oaa-pacific-time`).
- **Desktop, Nov 26 evening:** partner workbook brought current for every sponsor and prospect (Leadsheet notes column,
  five prospect rows, new Metta tab); Metta Featured card mockup v7 (9 weekly classes, memberships line and pill, pricing
  link, Offer section removed) for Metta's final confirmation; the local copy of the context-transfer skill was removed
  (the claude.ai plugin copy, identical, is the one to use).

## 2026-11-26: Marin weekly sweep (Nov 27 - Jan 4), processed the same day (`700a785`)

- **Instagram:** **2026-11-26: Thanksgiving-week Template A posts SCHEDULED (Alexandra approved, comment B on both):** weekend roundup **Fri Nov 27, 4 PM** (moved from 7 PM; Metricool 443739975, was 443737011; the storytime gift guide moved to **Fri 9 AM**, now 443739965: Hook at the Light Spectacular Sat, The Secret Garden family matinee Sun, Mart tree lighting + Nutcracker storytime Sun) and week ahead **Sun Nov 29, 5 PM** (443737031: Perry's tree lighting and Hot Cocoa PJ Reading Wed Dec 2, Sausalito tree lighting Thu Dec 3; cover label THE WEEK AHEAD). Builder `build_week_of_nov26.py`; slides staged `ig/week_of_nov26/` (md5-verified; delete after Nov 29). Captions use only 🤍/💙. Weekend roundup for Dec 4-6 not built yet.

- **Processed:** all 13 candidates approved, ids 2150-2162. Record fixes per Alexandra ("follow your recommendation"):
  Kitsch + Sync real times (2103, 2112, 2113, 2118, 2120, 2121); FIT4MOM 1449 Dec 5 ALERT removed; Bolinas 175/876 skips
  undone (876 now 10 AM - 12 PM), 176 skips Dec 7 + Jan 4; 1737 ALERT Dec 2; 18 skip Jan 2; 1 skip Jan 4; 25 Jan 2 skip
  removed; BelTib Friday Toddler Storytime (5) Temp. paused; 39 now 3:30-4:30; MAGC Bloom After Dark (2022) skips Dec 10.
  **Resources -> Holiday Happenings** gained the Marin Country Mart Giving Tree and The Social Klub's North Pole Mailbox
  (build 2026-11-26.1). Skipped as advised: Marin Ballet Nutcracker (item 58 zzh closed), Crown & Crumpet teas and Wee
  Yogis (sponsor prospects), the It's a Wonderful Life radio play; Phoenix workshops: nothing more for now.

- Workbook `OAA maintence and content\daily_sweep_2026-11-26_review.xlsx`: 53/53 sources attested (#9 Enjoy Mill
  Valley BLOCKED by Cloudflare, homepage read), **13 candidates**, 16 questions. Raw feeds for MCFL, libcal (Mill Valley,
  Larkspur), BelTib, SRPL, tribe (JCC, Humane, Strawberry), Luma, Reuse, Ronnie's; all 39 Marin Mommies day pages + the
  Nov 27-29 roundup; headless Chromium for the Mart (scrolled), Village, Klub, Kitsch graphics, Sausalito list views and
  the Glofox schedule; real Chrome for Barnes & Noble (no in-store events Nov 27 - Jan 10).
- Candidates: Novato Lego Club (Dec 17) and Messy Mayhem Craft Club (Dec 23, 30); Bolinas film screening (Dec 1);
  Mill Valley Books and Bites (Dec 17); Larkspur Chess Club (Dec 4, 11, 18); Sleepy Hollow Holiday Market (Dec 4);
  Winter Lights Lanterns at the Light Spectacular (Dec 5, 19); Junior Rangers: Nature Investigators (Dec 20);
  Blackstone Canyon walk (Dec 21).
- Questions include Kitsch + Sync placeholder times now posted (2103, 2112, 2113, 2118, 2120, 2121), FIT4MOM Dec 5
  ALERT and the dropped Fri Dec 4 class (2053), Bolinas skips to undo (175, 876), BelTib Friday Toddler Storytime (5)
  missing all December, MAGC Bloom After Dark Dec 10.

## 2026-11-25 (desktop, evening) and 2026-11-26

- **The Phoenix Featured card, round 3 (mockup v7-v9, not live):** the Featured tile now leads the strip with "The
  Artist's Way · Mill Valley" (Sponsored, The Phoenix · Jan 12) through early January while sign-ups are open, then their
  next event or the store. Their "Missing Your Creative Spark?" graphic (`artists_way_graphic.jpg`) replaces the wordmark
  at the top of the opened card; the Featured event text is The Phoenix's own (every other Tuesday 6:30-8 pm, The Phoenix
  Pop Up @ Mystic Mill Valley, 31 Sunnyside Ave, six sessions Jan 12 - Mar 23, $225 / $265 with book + journal, early-bird
  $195 / $235 through Dec 31); a Sign up button goes to phoenixusedbookshop.com/workshops; "Only 7 spots" kept
  (Alexandra). Mockup's day-list example now shows 2127's current title. ads.json waits for her go (live Dec 1).
- **Site privacy found and parked (open item 88):** GitHub Pages serves every repo file (outandaboutmarin.com/CLAUDE.md,
  /HISTORY.md, /events.json all HTTP 200) and the repo is public. Options recorded (publish only app files; private repo
  ~$4/month; copyright/terms line; Supabase paging); nothing changed.
- **Repo:** 12 local tide-post template mockups committed by accident in `4c51506` were untracked and added to
  `.gitignore` (`2aa51b8`); they stay on disk and in Dropbox.
- **Phone, 2026-11-26:** Sausalito Secret History Walking Tour (2149, Sat Nov 28, 10:30 AM, Ice House Museum, $20).
- **Instagram:** the Nov 25 turkey trots Story and the Thu Nov 26 Thanksgiving post (instagram.com/p/DgNnVMeiI5A)
  published; `ig/turkey_trots_story_nov25/` and `ig/thanksgiving_nov26/` deleted.

## 2026-11-25 (phone session, synced on the desktop the same day)

Health at the sync: `events.json` 627 events, max id 2148; notes-lint and bilingual-lint clean; duplicate scan 3 known
findings.

- **Events added:** Grinchmas Party: Free Screening of The Grinch, Dance Palace, Point Reyes Station (2146, Sun Dec 13,
  5 PM); "Caregiver & Me" Art Session: Clay Ornaments at The Shack (2147, Wed Nov 25, 10 AM-12 PM; Art & Affogato skipped
  that day); **Holiday Double Feature: The Grinch & Frosty's Winter Wonderland** at Marin Country Mart (2148, Fri Dec 18,
  5-8 PM, confirmed on the Mart site; source #10's page lazy-loads, so scroll to the bottom).
- **Corte Madera Turkey Trot (1422) canceled:** canceled banner on the record; the Nov 25 turkey trots Story says
  UPDATED / CANCELED.
- **Resources → Holiday Happenings:** added the Fairfax Gingerbread House Tour & Competition and the Sausalito Gingerbread
  House Tour.
- **Desktop sync (2026-11-25):** Metricool checked (8 posts pending, Nov 25 to Dec 16); phone inbox applied: open item 87
  Enable notifications (first on the list), item 15 schedule, item 21 Thanksgiving sponsor tags, item 58 zzh/zzi,
  item 79 reminder; memory notes for the Instagram design preferences and the Marin Country Mart browser rule.

## 2026-11-23 to 2026-11-24 (phone session)

- **Events added:** Holiday Sip & Shop, Stinson Beach (2134, Nov 28); Cheer on the Quad Dipsea (2135, Sat Nov 28,
  7:30 AM, Old Mill Park; confirmed on quad-dipsea.com, the unhyphenated quaddipsea.com does not resolve); Mill Valley
  Historical Society Day After Thanksgiving walks, two records because two start points (2136 Sloughs to Streets,
  Marin Theatre Company, 9 and 11 AM; 2137 Downtown Landmarks, Depot Clock Tower, 9/10/11 AM; $10, under 18 free);
  Marin Country Mart: **Photos with Santa at the Marin Country Mart** (2138-2140, Sat Dec 5/12/19, 10 AM-1 PM, cost
  assumed Free by Alexandra), **Jolly Thursdays** (2141-2143, Dec 3/10/17, 11 AM-5 PM, family fun 3-5 PM, per-date shop
  line-ups), **Hanukkah at Marin Country Mart** (2144, Wed Dec 9, 5-7 PM). **Happy Holidays with HeadsUp and West End Nursery** (2145, Sun Dec 13, 4-6 PM, free; HeadsUp
  Foundation fundraiser flyer reshared by @marin.dad; website set to westendnursery.com, no event page found). Source: marincountrymart.com/events (needs
  headless Chromium; WebFetch reads nothing).
- **Checked and not added:** Small Business Saturday Novato (already id 921). From Lindsay Kacer's "Marin County Winter
  Events" list, 10 of 16 were already live; Petaluma Riverboat and Dickens Fair out of region; Light Spectacular is on
  Resources. **Her "12/5 Larkspur Holiday Tree Lighting" is Larkspur, COLORADO** (larkspurchamberofcommerce.com, P.O. Box
  in Larkspur CO 80118): an aggregator list can pick up a same-named town in another state. Santa at Nick's Cove has no
  2026 date yet (open item 58). Marin Ballet Nutcracker Dec 5-6 (Novato HS) offered, not yet confirmed or added.
- **Instagram (all Metricool, brand 7335950):**
  - **New: Giving Tuesday, Tue Dec 1, 9 AM** (439872036), for the Postpartum Support Center, collaborator
    @postpartumsupportcenter (handle from PPSC's own site). Two slides in `ig/giving_tuesday_dec1/`, a **new navy
    Template A variant built in the session's scratchpad** (Hot Tip layout: brand top-left, MARIN COUNTY top-right, faint
    Marin outline, PPSC logo from their website on a white card). Cover: "Found a storytime, a festival, or a rainy-day
    rescue here? Pay it forward." (underlined). Slide 2: one-sentence description, four bullets, a white "Donate at
    postpartumsc.org/donate" button. Figures from PPSC's donate page ($25,000 match through Dec 31). Alexandra DM'd PPSC.
  - **Hot Tip #8 moved Wed Dec 2 → Wed Dec 16, 4 PM** (439877380), the last Wednesday before Christmas Eve; caption now ends
    "Find it all at outandaboutmarin.com 🔗". Its slide 3 still says "Link in bio" (left as is).
  - **Captions trimmed to exactly 3 hashtags** on Hot Tip #8 and #7 (#marincounty #marinkids #marinmoms; #7 Dec 9 is
    439878407) and both "Tag Out and About" posts (#marincounty #marinkids #marinevents; Dec 8 is 439878299, Dec 15 is
    439878354). Those three keep "Link in bio 🔗".
  - **New: Thanksgiving gratitude post, Thu Nov 26, 9 AM** (440747912), 6 navy slides in `ig/thanksgiving_nov26/`: cover,
    librarians + parks & rec, farmers markets, nonprofits (PPSC, Marin Foster Care Association @marinfostercare, SF-Marin
    Food Bank @sfmfoodbank, donate links), sponsors "for their support" (current plus past sponsor Golden Gate Mahjong; The
    Cave left off at Alexandra's request), "You" with COMMENT "OUT". Her design rules from this post: no colour emoji on
    slides (gray-blue line icons or plain dots only; no stars or hearts as bullets); caption emoji only 🤍/💙.
  - Alexandra posted a Story from The Social Klub ("Out AND About Marin Playdate at The Social Klub", mention sticker,
    emoji reaction sticker); no Metricool record.
- **Marin source #10 (Marin Country Mart)** now says to read marincountrymart.com/events in a browser every sweep (JS-rendered;
  WebFetch reads nothing), which is why its Santa, Jolly Thursdays and Hanukkah dates had been missed.
- **Open items (via phone inbox):** new top item **"Enable notifications"** (home-screen web push like tideroadwatch.com:
  needs a manifest, a service worker, a Supabase subscriptions table with GRANT, and an Edge Function; waiting on her
  answers: what to send, how often, who sends); Nick's Cove Santa under item 58; item 15 update.

## 2026-11-20 to 2026-11-22 (phone sessions, pulled in on the desktop 2026-11-22)

- **Resources → Holiday Happenings** (new, `#holidaySection`, below the tide table): a sideways-scrolling table of
  season-long holiday items kept out of the daily feed: the Phoenix's Marin Kids Winter Reading Challenge, the Marin
  Holiday Light Spectacular, the Downtown San Rafael Elf Hunt. Hides itself after Jan 31, 2027. Their event records are
  retired (1723/1724, 2130/2131; 2122/2123 already).
- **Events:** Holiday Magic on Magnolia, Larkspur (2128/2129, Dec 5-6); free Thanksgiving dance class, UU Marin
  (2132, Nov 26); French Market Marin Dec 13 at the VMA lot (1049) plus a monthly 2nd-Sunday record (2133).
- **The Phoenix:** Books-to-Movies Night (2126) retired, cancelled for low ticket sales; contact phone and info@ email on
  all listings; 2127 renamed The Phoenix at Marin Local for the Holidays. On the desktop (2026-11-22) the Featured card
  mockup got The Phoenix's feedback (About, phone, email, tags, circle poppy logo in the tile icon,
  `assets/ads/phoenix_circle_240.png`); then v6 added a **Featured event** section above About (The Artist's Way Group,
  Mill Valley, starts Jan 12, only 7 spots; sample text). Still a draft, not in ads.json; Alexandra sent v6 to The Phoenix.
- **Instagram status (Metricool, 2026-11-22):** rainy-day post published Sun Nov 22, 4 PM; no regular Sun Nov 22 weekly post;
  repo `ig/` folders of published posts deleted (12 folders).
- **Thanksgiving week kept quiet (Alexandra, 2026-11-22):** the Tue Nov 24 "Tag Out and About" post moved to Tue Dec 15, 5 PM
  (438303777) and Hot Tip #7 from Wed Nov 25 to Wed Dec 9, 4 PM (438303788); only the Fri Nov 27 storytime gift guide posts
  that week. The Phoenix's circle logo is committed as `assets/ads/phoenix_circle_240.png` (used only by the draft Featured card).
- **Instagram:** the storytime gift guide (Fri Nov 27, 4 PM) was reworked and rescheduled several times; final Metricool
  id 437734528 (bookstore and shop storytimes added, one-line layout, COMMENT "OUT" end slide).

## 2026-11-19 (evening): Napa sweep, Flood Watch, a new Instagram standard, and two sponsors' events

Health at the end: `events.json` 648 events, max id 2127; notes-lint and bilingual-lint clean; duplicate scan 4 known
split pairs (1716/1717, 1156/1158, 1770/1771, 1723/1724); `check_docs.py` clean.

- **Napa sweep (Nov 20 - Jan 3), processed (`bcb5ba0`, another session):** 42 events added (ids 2059-2100) from
  `napa_sweep_2026-11-19_review.xlsx`; 1817 renamed Moonflower; 904 Salvia Temp. paused. **Standing rule: nothing in Lake
  County** (Langtry Farms, Middletown, not added). Follow-ups are in open item 18.
- **Flood Watch on Resources is back for Nov 20-28 (`ee8464c`):** slides 1-4 of the King Tide Instagram post
  (`assets/flood/tide_nov20_1..4.jpg`); the section hides itself after Sat Nov 28.
- **Instagram (item 15):** the week's only regular post went out as one weekend post, **scheduled Fri Nov 20, 4:30 PM**
  (Metricool 435153693, comment A; Megan @ Milkweed, Workshop Wonderland Pop-Up, Gratitude Scavenger Hunt; `ig/week_of_nov19/`).
  **New Template A standards (Alexandra):** the **cover** (logo up top, white WEEKEND ROUNDUP label, "Three things you won't
  want to miss...", larger dates and Swipe arrow; `cover(..., label=)`) and the **end slide** (logo up top, "Your resource for
  family fun and local things to do with kids!", COMMENT "OUT" pill, "and we'll send you the link to the web app!",
  www.outandaboutmarin.com). Both live in `build_template_a_4x5.py`. **Mockup fix:** the navy slides used to collapse to a
  thin strip in the mockup page (9cqw padding measured the page); now `box-sizing:border-box` and `padding:0 9%`.
- **Kitsch + Sync December (sponsor):** 21 partner listings (2101-2121) from their emailed December list. Night events
  without a time carry a **5-8 PM placeholder** (2108, 2112, 2113, 2117); 2103, 2118-2120 say Time TBA. Sweep source #52
  now checks their site weekly and replaces placeholders (open item 58 zzg).
- **The Phoenix Used Bookshop: new sponsor, Featured Partner from Dec 1.** Partner listings with its logo
  (`assets/ads/phoenix_logo.png`, from the site header): 2124 Holiday Book Swap: En Plein Air (Dec 1, Internos Wine Bar),
  2125 Phoenix Noir: Mystery & Thriller Book Club (Jan 20, Mill Valley), 2126 Books-to-Movies Night: The Hunger Games:
  Sunrise on the Reaping (Nov 23, CinemaWest Larkspur), 2127 The Phoenix at the Shop Local Holiday Market (Dec 6, MAGC).
  **Titles and descriptions are Alexandra's exact wording** (Spanish titles identical). The Winter Reading Challenge
  (2122/2123) was removed at her request. Leadsheet row 9 and a new "The Phoenix" tab in the partner workbook; source #20
  now carries the partner rules and checks the homepage weekly. **Featured card (ads.json) still to build for Dec 1.**

## 2026-11-19: Marin weekly sweep (Nov 19 - Jan 3), processed the same day

Health after processing: `events.json` **579 events, max id 2058**; notes-lint and bilingual-lint clean; `check_docs.py`
clean; duplicate scan 4 findings (the known split pairs 1716/1717, 1156/1158, 1770/1771, 1723/1724).

- **Workbook** `OAA maintence and content\daily_sweep_2026-11-19_review.xlsx`: 53 of 53 sources attested (`attestation:
  complete`); **#9 Enjoy Mill Valley BLOCKED** (Cloudflare human check, homepage only). 16 candidate rows, 13 questions.
- **Added (f9d430d, df6c497, 992a8f6):** 2043 Stinson sewing workshop, 2044 Sloat Novato Winter Faire, 2045 Ingrid special
  Saturday storytime (skip Nov 28 on 14), 2046 Loch Lomond birding, 2047 Rodef Sholom Chanukah Shabbat, 2048/2051 Marin
  Humane mobile adoptions (Tiburon, Greenbrae), 2049 Novato Teen Area reveal, 2050 Stafford Lake Birds, 2052 Hamilton
  Wetlands Birds, 2053 Friday Dec 4 Stroller Strides (partner), 2054-2058 **Lark Theater family films** (Charlie Brown
  Nov 21/22, Thanksgiving Wizard of Oz, Popeye Nov 28/29). **750 Pottery Barn Kids storytime reactivated as Weekly
  Friday 11 AM** (Alexandra: "it is recurring"). Skipped: Happy Lane Wizard of Oz (4 shows).
- **Record fixes from the Questions tab** (all "follow your recommendation"): cancellation ALERTs on 10, 873, 59, 15
  (Larkspur closed all of Thanksgiving week), 1449 (Dec 5); FIT4MOM Dec 19/21/22/23 break ALERTs removed (Glofox lists
  classes again); **holiday-break skips** on 19 MCFL/San Anselmo/BelTib records and the San Rafael libraries' winter
  closure (25, 26, 824, 853, 1287; nothing listed Dec 20 - Jan 12); 1329 (cancelled) and 1756 (duplicate of 1647) Inactive.
- **Decisions to keep:** library programmes absent from their own calendar over the holidays get `skip:`; Dec 24, 25, 31
  and Jan 1 are left to the app's holiday banner (same as Thanksgiving). **Lark "Fun Family Movie" weekends are IN**:
  times come from each film's Agile Ticketing page (prod1.agileticketing.net, JS: read it in a browser). Skipped for good:
  West End Nursery Christmas House, Wee Yogis open play (paid drop-in), MAGC radio play, Joske Grove milkweed planting.
- **Route notes:** Mill Valley city month grids are JS-only now (read the iCal feeds, catID 25/54/14); Marin Mommies
  roundup that week was `/marin-bay-area-family-events-weekend-november-20–22`; Kitsch + Sync images still November only.

## What changed 2026-11-17 to 2026-11-19 (phone and desktop), in one pass

Health at the end of 2026-11-19: `events.json` **574 events, max id 2042**; self-test 92/92; notes-lint and bilingual-lint
clean; `check_docs.py` clean; duplicate scan 4 findings, all known New-Year or season splits (1716/1717, 1156/1158,
1770/1771, 1723/1724).

- **Events added (phone sessions):** Caring for Aging Loved Ones panel, Sausalito (2035, Nov 18); Rocking Holiday Art Show at
  Sweetwater (2036, Dec 5); Made in Marin Workshop Wonderland pop-up, Novato (2037, Nov 21); Santa Selfies & Hot Cocoa Bar at
  Fairfax Brewing (2038, Dec 5); Marin Dad Beer Launch Party at Tam Tavern (2039, Dec 13); **Elevated Holiday** pop-up,
  46 A Main Street, Tiburon (2040-2042, Dec 11-13; held on Nov 19 morning for hours, added that evening once the organiser
  sent them; item 58 zze closed).
- **Record fixes:** 2019 retired as a duplicate of the MAGC holiday market 1858 (Dec 6); Star Party at Memorial Park (1325)
  carries `ALERT[2026-11-19]` "Cancelled. The star party will be rescheduled." (watch for the new date).
- **Choose your own adventure:** Jump! City San Rafael added (`adventure.json`, slug override in `adventure_io.py`); the
  matching row was added to `Resources\create_your_own_adventure_v2.xlsx` on the desktop so the converter keeps it.
- **Resources tide table:** every station now NOAA **+1.50 ft** (Nov 19: +2.00 everywhere at 21:53 UTC, then +1.50; the
  per-station overrides Tam +1.80 / Corte Madera +2.20 are gone, `TIDE_ADJUST_BY_STATION` is empty). Red shading still 7.0 ft.
- **Instagram (item 15), all through Metricool:** rainy-day post "School's out. Rain's in. Grandma's here." scheduled Sun
  Nov 22, 4 PM (432433886); No-Stuff Gift Guide approved but unscheduled (new item 84, `ig/gift_guide_draft/`); library
  storytime gift guide "Dear Santa, more storytime, please." scheduled Fri Nov 27 (Black Friday), 4 PM (433889571, moved from
  Thu Nov 26); **King Tide post** "The King Tides are here." for Fri Nov 20 to Sat Nov 28 scheduled **Thu Nov 19, 4 PM**
  (434850197, desktop; `ig/king_tide_nov20/`, caption and six images verified identical). Style notes from the gift guides:
  no gold (use red), bows must look like real ribbon, clean stationery look over lined-paper handwriting.
- **Flood posts (item 78), Alexandra 2026-11-19:** the King Tide post used +1.50 ft and showed flooding for **any tide 6.9 ft
  or higher at both Manzanita and Lucky Drive** (was above 7.0 / 7.3), +90 min; she then made **6.9 ft the standard** for
  every future flood post. Nine-day closure slides, new scripts `*_nov20.py` in `OAA marketing\Instagram templates\Tide flooding\`.
- **Security (new item 86):** Apple Passwords flagged a "password leak" for the site and a user messaged Alexandra; she reset
  her PIN. The phone session checked read-only that the public key is still refused on `users` (item 24 lock holds). Likely
  cause: 4-digit PINs are on every leaked-password list. Plan in item 86; nothing changed in the app or Supabase yet.
- **New item 85:** a phone session pushed a stray `claude/main` branch (commit c46bec7, also on `main`); cloud sessions
  cannot delete branches.
- **New standing task (memory note, 2026-11-17):** when Alexandra asks how many clicks an event got, count `activity_log`
  `event_click` rows in her signed-in Supabase (first request: The Cave's Free Open Gym, 2031).
- **Phone inbox** applied twice on the desktop on Nov 19 (51bdcab, c3ec89b) and is empty.

## What changed 2026-11-08 to 2026-11-16 (phone and desktop), in one pass

Written 2026-11-19 from the commit log, `open_items.md` and `social_media_and_marketing.md` (this stretch had no log of
its own). Events added: ids **1970-2034**.

- **Nov 8 (phone):** Golden Gate Mahjong ended its sponsorship ("stopped for now"; Leadsheet gained a Status column, row
  marked Ended 11/08/2026; item 21). The Swel Club: Tiburon Turkey Walk (1970, Nov 26), Elf movie night now 4:30-6:30 (1767),
  Perfect Lie Golf, 49ers Watch Party, Pep Talk and Cooking Class (1971-1974).
- **Nov 9 (phone):** **CLAUDE.md rule 29: Ronnie's Awesome List is discovery only**; every event it lists is cross-checked
  against the organiser's own page (source #11; memory note). Added The Yard x Upside Turkey Trot 5K (1975, Nov 26), Chanukah
  Celebration of Light & Unity at Mill Valley Plaza (1976, Dec 6), MVLY Holiday Faire (1977-1979, Dec 11-13). Fixes: Santa
  visit on Winterfest (99); Makers Market (470) skips Dec 12; Winter Wonderland (1425) on 4th St between A St and Lootens Pl;
  Sausalito Winter Market (1257/1258) 10-4 everywhere; MYSTIC Holiday Market (1352) 10-2.
- **Nov 10 (phone):** Sausalito Lighted Boat Parade (1980, Dec 12) and Jingle Bell 5K & Kids Fun Run (1981, Dec 13); Marin
  Country Mart Tree Lighting and Nutcracker Storytime merged into one event, 4-7 PM (1912). **Kitsch + Sync's calendar became
  sweep source #52**; added Veterans Day Playdate, Friendsgiving Weekend and Pilates & Pours (1982-1986); Littles Music price
  (1969). Item 77 gained Milkweed, Toytopia and Depot Bookstore & Cafe.
- **Nov 11 (desktop): Marin weekly sweep processed** (`daily_sweep_2026-11-11_review.xlsx`, window Nov 12 - Dec 28; commit
  398d808): **27 events added (1996-2022)**, among them Tracy Tandy's monthly Sunday storytime, the Dance Palace craft fair,
  Muir Beach Holiday Arts Fair, Fairfax Chanukah Festival, Winter Market and Craft Faire, Read to a Dog Marin City, and Marin
  Art & Garden Center's Holidays in the Garden (Local Holiday Market Dec 6, Babaloo gingerbread, How to Warm a Dragon, Bloom
  After Dark; prices not published). Fixes: 1938/1939 retired as duplicates of 1721/1792; 1756 10:30-12; 1202 to Nov 27, $45;
  Winterfest (99) to 4:30; 1774 3-5 PM; FIT4MOM no-class ALERTs on 1445-1447 and 1449 (Thanksgiving week, Dec 19-23); id 15
  skips Dec 4. Le Petit Jardin's Teddy Bear Tea held back: Alexandra will ask them to sponsor (item 21).
- **Nov 11, sources:** every active sponsor now has its own numbered source, checked every sweep: #46 Social Klub, #52 Kitsch +
  Sync, **#53 FIT4MOM Marin**. Metta was added as #54 and removed the same day (Alexandra: not an approved source). Marin: 53
  sources.
- **Nov 11, other:** Nutcracker Decorating Workshop at Falkirk (1987/1988, Nov 18, 21); Christmas Caroling in Downtown San
  Rafael (1989, Dec 12); Sip & Shop pop-up behind MYSTIC (1990, Nov 12); Sausalito, Tiburon and Novato tree lightings
  (1991-1993); WET flood app talk at Stinson Beach Library (1994, Nov 14); Holiday Bazaar & Community Weave at Stellar Style,
  Sausalito (1995); Isabel Allende at Book Passage (2023, Nov 14). **Flood Watch hidden on Resources** (end date Nov 10). Dated
  "What changed" logs and old health snapshots moved from CLAUDE.md into this file. Phone inbox (Nov 8-10) applied.
- **Instagram, week of Nov 12 (item 15):** all three scheduled in Metricool on Nov 11 with first comments (Thu 425197927, Sat
  425197940, Sun 425197954); Thursday cover now "Three things you won't want to miss this weekend...". From the phone on
  Nov 12/13: Saturday rebuilt to lead with the Marin Hiking Moms hike (new id 425834893); **Sun Nov 15 became a one-off turkey
  trots post** ("Trot first, gobble later.", 7 trots, id 427425514, published 5 PM); the regular Sunday post went to draft
  (427425352) and on **Nov 15 was rescheduled for Mon Nov 16, 5 PM** (429530629).
- **Nov 12-13 (phone):** Ross Autumn Seasonal Showcase (2024), Kids' Night Out at Novato Gymnastics (2025), **Larkspur Landing
  parkrun, weekly Saturdays (2026)**, Bella Parent Party at Bon Air (2027), Sausalito Turkey Trot at Dunphy Park (2028), Saucy
  Turkey Trot 5K (2029), TCSD Community Game Night (2030, Nov 24; item 58 zzd). Hiking Moms (255) notes the 3-mile loop and
  coffee at Equator; Bolinas Winter Faire (1656-1658) Santa 12-4 PM; San Anselmo Chanukah Festival (1947) details.
- **Nov 13 (desktop):** **The Cave went live as a Community Partner**; first partner listing Free Open Gym (2031, Sun Nov 15,
  25 Dodie St, San Rafael; logo `assets/ads/the_cave_logo.png`). Not a sweep source yet (ask first). `check_duplicates.py`
  learned two confirmed-distinct pairs (1729/286, 1932/3). New folder `OAA marketing\QR code, logo, etc\` with the logo and
  site QR code.
- **Nov 14-16 (phone):** Mom Life on the Move walk (1619) cancelled Nov 14 for weather (ALERT); Marin County Free Day at Bay
  Area Discovery Museum (2032, Nov 15); Bungalow Kitchen Locals Night and Kitsch + Sync ribbon cutting (2033/2034, Nov 17).

## "What changed" logs and health snapshots, 2026-10-10 to 2026-11-07 (moved 2026-11-11)

Moved word for word from CLAUDE.md on 2026-11-11 to shorten the rulebook. Newest first, as they stood there.

### Health snapshots (START HERE, as of 2026-11-11)

**Health 2026-10-29 (end of day, after the Napa sweep)**: `events.json` is **644 events, max id 1853**; notes-lint and bilingual-lint clean; self-test 92/92; `check_docs.py` clean; duplicate scan 6 findings, all known (1643/1710/1778/1818 four Día de los Muertos in four towns, 1716/1717, 1156/1158, 1770/1771, 1723/1724, 1729 vs 286). **Health 2026-10-29 (after the Marin sweep)**: `events.json` is **601 events, max id 1810**; notes-lint and bilingual-lint clean; self-test 92/92 (the id 45 fixture now expects 3rd Wednesday; 1368 carries the last-weekday case); duplicate scan 6 findings, all known (1643/1710/1778 three Día de los Muertos in three towns, 1716/1717, 1156/1158, 1770/1771, 1723/1724, 1729 vs 286). **Health 2026-10-24**: `events.json` is **642 events, max id 1772**; notes-lint and bilingual-lint clean; duplicate scan 7 findings, all known (1770/1771 Sunday Football is a New-Year split pair like 1716/1717 and 1723/1724). **Health 2026-10-22 (end of day)**: `events.json` is **666 events, max id 1764**; notes-lint and bilingual-lint clean; duplicate scan 6 findings (the same ones reviewed after the sweep); self-test 91/91; `check_docs.py` clean. **Health 2026-10-22 (after the sweep)**: `events.json` is **658 events, max id 1756**; notes-lint and bilingual-lint clean; duplicate scan 6 findings, all reviewed (two genuinely separate same-afternoon library programs, three New-Year split pairs, 1643/1710). **Health 2026-10-21**: `events.json` is **628 events, max id 1711**; notes-lint and bilingual-lint clean; duplicate scan 3 findings; `check_docs.py` clean. **Health 2026-10-17 (end of day)**: `events.json` is **659 events, max id 1694**; notes-lint and bilingual-lint clean; duplicate scan 3 known findings. **Health 2026-10-16**: `events.json` is **640 events, max id 1666**; notes-lint and bilingual-lint clean; duplicate scan 3 known findings (1156/1158 and two Telluride room collisions); `check_docs.py` clean with **Marin at 49 sources**. **Health 2026-10-15**: `events.json` is **645 events, max id 1661**; notes-lint and bilingual-lint clean; duplicate scan 3 findings, all known (1156/1158 and two Telluride room collisions; the others dropped off as their dates passed). **Health 2026-10-14** (after the Oct 14 sweep): `events.json` is **664 events, max id 1650**; notes-lint and bilingual-lint clean; duplicate scan 6 findings, all known (1156/1158 and the 5 Telluride room collisions). **Health** (re-run and verified late 2026-10-10 from the NEW repo path `C:\Users\AWalter\Code\out-and-about-marin`): `events.json` is **665 events, max id 1614** (Marin 462, Telluride+ 160, Napa 43); self-test 91/91, notes-lint and bilingual-lint clean; duplicate scan 7 findings, all documented (1156/1158, the 5 Telluride room collisions, and 1612 vs 56, the deliberate Megan listing). Late 2026-10-09: **670 events, max id 1609**; self-test 91/91, notes-lint and bilingual-lint clean; duplicate scan shows 1156/1158 plus the 5 documented Telluride room collisions. (Earlier the same day: **510 events,
max id 1449**, all committed and pushed, level with `origin/main`.
`check_duplicates.py --self-test` is **91/91**; `--notes-lint --all` and `--bilingual-lint` are
clean; the duplicate scans show only the known, legitimate finding: the Pavilion Play Group's two
season halves 1156/1158 (the Southern Marin open houses 1153–1155 dropped off after their Oct 4 date). (464 events / max 1383 on 2026-10-06; 466 events / max 1350 on 2026-10-02 — the drop is the daily purge of past one-offs; 440 events /
max 1145 on 2026-09-10; 406 events / max 1097 on 2026-09-09. The count moves both
ways — the daily job purges expired one-offs, so a fall is the system working. **Re-run the scans
rather than trusting this sentence**; a hard-coded count in prose goes stale silently, and this
line has been wrong before.) GitHub Pages deploys off `main`, so **committing `events.json` IS
publishing** — there is no staging.

## What changed 2026-11-06/07, in one pass

- **Instagram rule (open item 15, Alexandra 2026-11-06):** every post now goes to her as slides + caption + **a funny, witty first
  comment ending in a brief question**, all approved together; the comment goes in Metricool `firstCommentText` and posts
  automatically. Hashtags stay as the caption's last line. First used on the Sat Nov 7 / Sun Nov 8 posts (new Metricool ids
  419514903 / 419515063). Spec in `social_media_and_marketing.md` (rule 12, Template A standard, section 3e).
- **Events added:** Craft Time with Tia at the Cabin, Tam Valley (1955 Nov 18, $15; 1956 Dec 16 save-the-date); TCSD Speaker
  Series on groundwater and sea-level rise (1957, Nov 17) and Breakfast with Santa (1958, Dec 12, times assumed from 2025);
  the six 2027 Marin repair fairs (1959-1964, Reuse Alliance). **Venue note:** the Cabin is 60 Tennessee Valley Rd; the Tam
  Valley Community Center is 203 Marin Ave. TCSD Game Night (Nov 24) and Mahj, Mingle & Jingle (Dec 2) wait for details
  (open item 58 zzd; Alexandra: wait for TCSD).
- **Sweep sources:** #20 The Phoenix now reads its non-profit book sale page too (sales = Community Events, held while "Date
  TBD"); **#51 Reuse Alliance** added (Marin repair fairs via `/events?format=json`). Source count 51.
- **Phone inbox applied twice** (item 58 zzc to-confirms; Kitsch + Sync hours in the Resources spreadsheet) and emptied.

## What changed 2026-11-04 (evening), in one pass

- **Instagram week of Nov 5 scheduled in Metricool** (Template A, `build_week_of_nov5.py`): Thu Nov 5 5 PM (417346028), Sat Nov 7
  7 AM (417346062), Sun Nov 8 5 PM (417346082); images staged at `ig/week_of_nov5/` (commit 0eee3b8), delete after Nov 8. Details in
  `social_media_and_marketing.md`, "The week of Nov 5".
- **New sponsor: Metta Mama Yoga Studio**, 3-month Featured + 8 weekly partner classes. Mockups approved and with Metta; nothing in
  `ads.json` or `events.json` yet. Waiting on Metta's feedback and start date (open item 21 has the full spec: times, $35/class,
  code `kidsyoga50`, @mettamamamarin, links to mettayogastudio.com/mama).
- **Open items:** 78 is now the flood Instagram template (sources copied to `OAA marketing\Instagram templates\Tide flooding	emplates\`);
  79 SMMC paid and submitted, posts run Dec 3; 59 gained to do 3, a Monday GA4 email (81 merged in).

## What changed 2026-11-04 (Marin sweep), in one pass

- **Sweep Nov 5 to Jan 10** (`daily_sweep_2026-11-04_review.xlsx`): 48 of 50 sources read; #9 Enjoy Mill Valley (Cloudflare check)
  and #47 Barnes & Noble (page renders only its shell) could not be read: open item 83 has alternatives. 83 candidate rows, 67
  approved; **70 events added, ids 1873-1942** (incl. the November Learning Bus, Holiday Light Spectacular film nights, Friends of
  China Camp walks, Marin Humane adoption Saturdays) and **18 record fixes** (ALERTs, skips, 985 to 3rd Friday, 1410 Puzzle Swap to
  Monthly, Carol-oke and French Market times). Commit 37f27e6.
- **New raw routes** written into `sources/marin.md`: LibCal JSON per day (#37, #41), tribe/events feeds (#4 Strawberry, #6 JCC),
  Ronnie's Awesome List JSON (#11), OneTam paged to the end (#13).
- **Rule 9a bit again:** "For 3rd to 5th graders" in a Monthly note made the parser read 2nd/3rd/5th Fridays (id 1892); caught by
  checking the parsed rule before committing. Keep ordinal-looking words out of Monthly notes.
- Health 2026-11-04: **634 events, max id 1942**; notes-lint and bilingual-lint clean; self-test 92/92; duplicate scan 8 findings,
  all explained (the 5 known, 1416/1941 and 1417/1942 New-Year split pairs, 1932 vs 3 two programmes in one BelTib slot).

## What changed 2026-11-02 to 11-04, in one pass

- **Tide table audit (Resources).** NOAA's predictions were re-downloaded and compared cell by cell: times and order
  matched, but `tides.json` stored heights pre-rounded to 0.1 ft, so adding +1.65 ft put 19 of 38 Lucky Drive cells
  0.1 ft off. Fixed: `generate_tides.py` keeps NOAA's 3 decimals (tides.json regenerated) and the page rounds with
  `_tideShown()` in whole thousandths, half up. Checked against exact arithmetic on all 11,284 tides for 2026-27.
- **Adjustments now per station** (`TIDE_ADJUST_BY_STATION`): Tam Junction +1.80 ft, Corte Madera / Lucky Drive +2.20 ft,
  Hwy 37 and Bolinas +1.50 (`TIDE_ADJUST_FT`). Footnote under the table says so in both languages. Red shading still
  starts at 7.0 ft shown. Commits 0e2548e, d243499, abba742.
- **Tide flooding Instagram post** "The tides are back!" (Wed Nov 4 to 11, six slides) scheduled Tue Nov 3, 5 PM
  (415760200); details and the slide method (cutoffs 7.0 / 7.3 ft, closures +90 min at the end, footnote) are in
  `social_media_and_marketing.md`, "Tide flooding post, Nov 3 2026". Flood Watch on Resources reuses four of the slides
  through Nov 11 (ebe3b64).
- **SMMC (item 79):** short link `smmc/index.html` committed and live (7614402); Dec 3, 5 PM confirmed with the collaborator
  tag and a Story link sticker; final files (graphic, caption, email, `post_mockup_dec3.png`) in `final_for_smmc_dec3\`.
- **Resources tab:** Flood Watch has arrow buttons and clickable dots on computers, hidden on touch screens (f392261); the
  Choose your own adventure card title is now "Too wet for the park? Too wild for the living room? Choose your own
  adventure...before your kiddo chooses one for you :-/" with a Spanish version (86d55b1).
- **Choose your own adventure:** the Bay Model Visitor Center (Sausalito, free, Tue to Sat) added: spreadsheet row 18 plus
  its `days`/`hoursEs`/`agesEs` in `adventure_io.py`; 23 places (68a3f3e). Its website blocks plain fetches (403); read
  it in a browser.
- **Phone sessions** (Nov 3-4) added 15 events, ids 1858-1872, straight to events.json; phone inbox empty.
- Health 2026-11-04: 564 events, max id 1872; self-test 92/92; `check_docs.py` clean; duplicate scan 5 findings, all
  known (1729 vs 286 among them).

## What changed 2026-10-28 to 2026-10-31 (phone sessions), in one pass

- **Events added from screenshots and links:** Social Klub partner events Meet Lulu Bird! (1773, Nov 3) and hiccapop Play
  Lab (1774, Nov 23, a disclosed product-feedback session), plus 1745 (Your Body After 40) corrected to 6-8 PM; Election
  Night Distraction / Hamilton Movie (1775, Marin City Library, Nov 3, title as Alexandra gave it); ¡Noche de Baile! (1776,
  Dance Palace, Oct 30; cost "Free entry; food & drinks for sale" assumed); Mill Valley City Hall Historic Plaque Unveiling
  (1854, Nov 2); Free Halloween Face Painting (1855/1856, Bahia park, Novato, Oct 30-31, from a neighbor's Nextdoor post);
  Bike Fest Marin City (1857, St. Andrew Presbyterian, Oct 31). Gingerbread House Decorating Party (100) cost now
  "$65 + fees ($71.21 on Eventbrite)". **Ids are reused:** `next_id()` is max + 1, so after the nightly purge removes
  the highest id, the next record takes its number (1773 was briefly an Art Barn event that expired). Search
  `internal_notes` dates, not ids, when tracing a record's history.
- **Passed:** the Get Ready for Super El Niño talks at Belvedere-Tiburon Library (all three dates had already
  happened). The **Napa sweep** was deferred from the phone and run on the desktop (see the Oct 29 entries).
- **Instagram, Sat Oct 31 post (Metricool 411930560, was 410788148):** slide 1 and the caption's first line now read
  "Need a break from Marinoween-Mania?" (Alexandra). The slide was edited in a cloud session without the Dropbox builder by
  overlaying one line on the existing PNG in headless Chromium (Playfair Display italic 71.6px, matched to the original
  pixel box); it is `ig/week_of_oct29/sat-1-marinoween.png`. **Trick worth keeping:** when GitHub Pages is slow to deploy,
  Metricool accepts the `raw.githubusercontent.com/<owner>/<repo>/<commit>/<path>` URL and copies the image into its own
  storage; download Metricool's copy afterwards and compare it to the file.
- **Instagram auto-DM to new followers (research only, nothing set up):** Metricool Flows has no new-follower trigger. The
  only approved route is ManyChat's "Follow to DM" (Pro, about $15/month), which Meta grants account by account and
  likely not below about 1,000 followers (the account had 256 on Oct 26); tools that scrape followers or log in with
  the password break Instagram's terms. Instagram's official follower list comes only from "Download your information".
  Open item 82 (via the phone inbox).
- Health 2026-10-31: 634 events, max id 1857; self-test 92/92; `check_docs.py` clean; duplicate scan the same 6 known
  findings.

## What changed 2026-10-29 (evening), in one pass

- **Instagram:** a one-off **Halloween weekend carousel** (30 Marin events, Halloween plus Día de los Muertos; builder
  `OAA marketing\Instagram templates\Halloween weekend\build_halloween_weekend.py`) published Thu Oct 29, 8:15 PM via
  Metricool (410775552). Then the **Sat Oct 31 7 AM** and **Sun Nov 1 5 PM** posts, with no Halloween content, were scheduled
  (410788148, 410788157; `build_week_of_oct29.py`). Details in `social_media_and_marketing.md`.
- **Hashtag rule (caption rule 12):** every Instagram post ends its caption with **exactly 3 hashtags**, no first comment.
  Alexandra first said "only 3 hashtags in the comments", which was read as the first comment and applied; she then asked
  for them back in the caption. The Halloween post went out with them in the first comment. Earlier-scheduled Hot Tips and Tag
  posts keep their ~10 caption hashtags (her call). **When a short instruction about placement is ambiguous, ask.**
- **Open items:** 56 (Choose your own adventure) closed; 59 retitled **Google Analytics ToDos** (two GA4 settings for her);
  new **80** Stack Sorted / Supplement Mgmt Business (own section; secure website domain); new **81** weekly Monday GA
  analysis email (not started); 77 gained Sausalito Library; 38 and the CLAUDE.md pick-up list now record the processed
  Napa sweep (`806f476`).
- **Folders:** `OAA Sponsorship and Partners` is for advertisers who pay her; `OAA marketing` is for placements she pays
  for. The SMMC post files moved to `OAA marketing\SMMC Add\SMMC social post\`. A stray partial copy of her Downloads folder
  (57 personal files) inside `SMMC Add` was traced to File Explorer on Oct 25, 3:00 PM (no Claude session touched it) and
  was gone by the time deletion was approved.
- Health unchanged: 644 events, max id 1853; duplicate scan the same 6 known findings; `check_docs.py` clean.

## What changed 2026-10-25 to 2026-10-29, in one pass

- **Oct 25-26 (app):** Choose your own adventure "Museum" became **Museum/Attraction** (TrainTown and Snoopy's Home Ice moved in, `a2b317b`); garbled Spanish accents fixed (`0ca438a`); **Self Serve Resources** links under the tide table (Manzanita webcam, WET tide app, King Tide Alert; `966882c`, enlarged in `fb02be1`); **bolder sponsor tiles** in the Featured carousel (3px outline, glow and tint in the sponsor's colour, `f240cb8`); CYOA header row locked while scrolling (`ab25352`). Open items 78 (flood resources post) and 79 (SMMC $250 sponsored post, waiting on SMMC to confirm 1080x1080 vs 1080x1350).
- **Marin weekly sweep, Oct 29 - Dec 15** (`daily_sweep_2026-10-29_review.xlsx`, 50 sources). Alexandra asked whether the MD files had been read and the process followed exactly; it had not, fully (MD files skimmed, some pages keyword-searched, library branch pages skipped, venue lists filtered). **A second pass re-read everything in full** and changed the result: two candidates were already in the DB (South Novato Ingrid Dec 23/30 = 1627/1628) and came out; one was missed (Novato's Skeleton Scavenger Hunt, because the MCFL feed carries multi-day events that START before the window, so filter on end date, not start date); San Anselmo Crafternoon's Nov 18 theme was its own slot (rule 27), so 45 was fixed to "Third Wednesday" instead; 626 (Fairfax parents' group) was a duplicate of 1157 after moving back to the Pavilion; the rule 24 reverse check found library dates with no session. **Lesson: the full read is not optional, and it is where the errors are.**
- **Processed the same day** (`14dc088`): **34 records added (ids 1777-1810)**, including Fairfax House by the Park as four dated one-offs (irregular 3rd/4th Fridays), Sausalito Books by the Bay storytime Weekly, Christmas Ceramics (Social Klub partner), Ukulele Jam Nov 20 (985's moved session). **25 record fixes:** 1193 and 626 retired; cancellation ALERTs on 58, 717, 1173; skips on 1108, 815, 985, 180, 1649; 1767 moved to Fri Dec 11 5-7 PM, $55; 1326 10:30; 45 third Wednesday; "No session listed" ALERTs (Alexandra's choice) on 838, 11, 876, 176, 175, 1182, 46. Library-event `website`s now use each event's own `marinlibrary.bibliocommons.com/v2/events/<id>` page, not the generic list (link rule). **The Record Fixes Decision column came back blank twice; Alexandra filled it on the third read.** Re-read the saved file after she says it is updated: Excel may still hold unsaved edits.
- **Napa weekly sweep, Oct 30 - Dec 15** (`napa_sweep_2026-10-29_review.xlsx`, 30 sources, attestation complete; **processed the same day, `79fec3a`**: Alexandra approved all 32 rows, so 43 records were added, ids 1811-1853, plus 5 fixes: 905-907 retired, 530 re-sourced, Hydro 510 Active again; both town farmers markets, Tuba Christmas Dec 19 and a new location group `Napa` for Napa-city events added at her request). 32 rows: for the first time **non-music family events** (Calistoga Halloween Parade, Lighted Tractor Parade, Merry & Bright Night; Yountville Town & Tree Lighting, Visits with Santa, Holiday Sing Along; St. Helena Día de los Muertos, Wine Barrel Tree Lighting, Old Mill Holidays; The Village Calistoga kids' nights), plus four Brannan concerts, two Clif Sip & Support dates, and weekly LAB Karaoke and Hydro Open Mic / Monflower Jazz Duo. **Findings:** the LAB source is a Pittsburgh brewery (Napa specifics); **Hydro's site is back** (Tritones Sundays 6 PM; propose 510 Active); Napa Vintners is blocked in all three tiers. New fetch routes are in `sources/napa.md`. Alexandra asked why Napa took far longer than Marin: Marin has raw feeds (MCFL, Marin Humane), while Napa's sources are script-built lists that need browser "Load more" clicks and one event page per item.
- **Housekeeping:** `check_duplicates.py --self-test` fixture for id 45 updated (now 3rd Wednesday; 1368 covers "last"). The Social Klub ad was checked against its site (matches; the site adds members-only 7-9 AM hours and "Saturday times may shift for private parties"; Alexandra: no change).

## What changed 2026-10-23/24, in one pass

- **Phone sessions, Oct 23** (pulled at start): the tide table's adjustment went from +1.07 to **+1.25 ft** (`2575516`);
  Free Story Time at Milkweed (1768); Kitsch + Sync Candy Comedown Playdate (1769, Nov 1, 9-11:30 AM) and **Sunday
  Football @ Kitsch + Sync** (1770/1771, split at New Year, to Jan 10); Bingo and Trivia reservations by email
  (info@kitschandsync.com, preferred not required); MarinHealth Mothers Support Group, online Thursdays (1772).
- **Phone inbox applied** (Oct 24): open item 75 (Context Transfer skill), 58zq address, 58zm closed, Kitsch + Sync notes
  in item 21. A Golden Gate Gymnastics item was added as 76 and then deleted by Alexandra ("this isn't correct"). The
  inbox had numbered it 74, which "Beyond Marin" already held: **check the highest item number in `open_items.md`
  before numbering a new one.**
- **King tide flood post** (Oct 25-30), drafted in a cloud session (`OAA maintence and content\HANDOFF_king_tide_post.md`)
  and finished here: times recomputed at the new +1.25 ft, a new slide 4 ("Want more *resources?*"), end slide reworded
  to "Family events in Marin, all in one place." (never "every" event), scheduled in Metricool for Sat Oct 24, 4 PM
  (id 405268548). Slide sources are untracked in `templates/tide_flood_*_oct25.html`.
- **Flood Watch on Resources** (`ecda119`, build 2026-10-24.1): slides 1-3 as a swipeable strip at the top of Resources,
  hiding itself after Oct 30 (`data-until`). See the Resources section.
- **Tide heights must round like the app.** `_tideCell()` uses `toFixed(1)`, which rounds the exact value half up (7.25
  shows as 7.3); Python's `round()` rounds half to even (7.2). Anything printed from `tides.json` for the public (slides,
  captions) must use Decimal ROUND_HALF_UP to match the table.
- **Choose your own adventure Phase 1A** (`452d48b`, build 2026-10-24.3): Cost column (sorts and filters on the lowest dollar amount in the cost text, bands in `ADV_COST_BANDS`), the table scrolls sideways inside `.adv-scroll` with a sticky Place column, and `adventure_io.py` writes every location group as `Marin/<group>` so Phase 2 can add `Sonoma/...`.
- **Choose your own adventure, same day:** open gym audit (`da04cb4`; Flying Dutchman toddler + all-ages in one row with Fri, Gravity Vault's age rule in its hours) and a "Days, Hours & Age" column (`4bf1532`, build 2026-10-24.4) showing `ages` / `agesEs` at the top of each cell. Spanish ages live in `adventure_io.py` `AGES_ES`; the sheet has English only.
- **Choose your own adventure, San Francisco (`a99bc24`, build 2026-10-24.5):** `adventure_io.py` now also reads the "Beyond Marin" sheet, keeping only rows whose Region is "San Francisco" (Sonoma stays out). Those rows name their category in a "Category" column (must be a CATEGORY_ES key; "Zoo" added) and get their location from `SF_AREA` ("San Francisco/<area>"). Put the child price first in a cost cell: the cost filter reads the first $ amount, and "Free" counts as 0.
- **Choose your own adventure, Sonoma (`c042d93`, 2026-10-25):** the Region filter was replaced by `BEYOND_LOCATION` (slug to "<Region>/<area>"): only Beyond Marin rows listed there are published, and `region` is the part before the slash. Five Sonoma places added; new categories "Ice skating" and "Rides & play park". **Excel COM from PowerShell 5.1:** a .ps1 with Spanish text must be saved as UTF-8 *with BOM*, or accents land in the sheet garbled ("bahÃ­a"); check with `grep -c "Ã" adventure.json`.
- Health: 642 events, max id 1772; notes-lint and bilingual-lint clean; duplicate scan 7 findings, all known (1770/1771 is
  a new New-Year split pair).

## What changed 2026-10-22, in one pass

- **Kitsch + Sync signed a 3-month Featured sponsorship (Leadsheet start 10/22/2026).** Live the same day (`5322dd0`,
  `4c6ac8d`): Featured ad `kitsch-sync` in `ads.json` (Oct 22, 2026 - Jan 21, 2027; bright yellow `#FFD200` tile border,
  logo `assets/ads/kitsch_sync_logo.png` + tile icon `kitsch_sync_mark.png`), 8 partner events from their flyers (ids
  1757-1764: Halloween week Oct 27-31, Dine & Donate Nov 4-6; ages Families, type Community Event, cost "Food/PlayZone
  passes for sale"), and the Oct 23 movie night (1748) made a partner record. Held: Candy Comedown Playdate (no time);
  left out: Football Is On.
- **Every Kitsch + Sync listing's public note ends "Socks required in the play zone."** (`493e413`; 1748 already had it).
- **Record fixes found while picking Instagram posts** (`e994fdc`): 476 Ross Valley Farm Walk (ends 1 PM; 2026 dates to Dec 27) and 1125 Evening at Roy's Redwoods (adults, registration required, 3:30-6:30 PM, event page as website).
- **Instagram week of Oct 22 scheduled in Metricool** (Thu 403646200, Sat 403646224, Sun 403646242); images staged at `ig/week_of_oct22/` (`91c65c0`).
- **Up to 9 sponsor tiles** (`MAX_FEAT_ADS`, build 2026-10-22.1). `withAds()` had a fixed cap of 2, so a third
  Featured sponsor got no tile and nothing said so. The strip stays at 12 cards; each ad takes an event's slot.
- **An ad page cannot list a sponsor's events.** A hand-typed "Coming up" list (code-less `offers`) was tried and
  removed at Alexandra's request because it goes stale. Making it automatic (read the sponsor's partner events) was
  offered and not taken.
- **`socials.facebook` needs a page slug.** A full `/people/<name>/<number>/` URL makes the Follow button read
  "people" (`index.html` takes the first path segment as the label). Kitsch + Sync has no slug, so their records carry
  Instagram only.
- **Instagram: Template A is the weekly standard** from the week of Oct 22, built with
  `OAA marketing\Instagram templates\Template A - Thu Sat Sun posts\build_week_of_oct22.py` (see
  `social_media_and_marketing.md`, "Template A standard").

- **Marin weekly sweep, Oct 22 - Dec 3** (workbook `daily_sweep_2026-10-22_review.xlsx`; all 49 sources, Ronnie's
  skipped at Alexandra's instruction). **41 records added (ids 1716-1756)**, among them: Mill Valley Shabbat ShaBabies
  (1716/1717), Marin Humane adoption events, Elf Hunt (1723/1724), Civic Center kids' movies, Fairfax DrawBridge, BelTib
  Afterschool Lounge, Tween D&D (Monthly, 1737), Village Santa photos and Pet Nights, Social Klub and Golden Gate Mahjong
  partner events, Kitsch + Sync movie night, Marinwood Night Camp (4 dates), and four December events found past the
  window (Rock and Roll Playhouse, Holiday Craft Fair, Menorah Lighting, JCC Chanukah). Record fixes applied: skips on 46,
  ALERTs on 815 and 861, 776 retired, San Anselmo storytimes (21/33/82) move to Council Chambers Nov-Mar, 1696 links to
  goldengatemahjong.com/play. The Record Fixes tab came back blank; Alexandra then said "apply all 11", and all 11 went
  live in `41e8f96` (cancellation ALERTs on 48/837, 1177 and 1313 retired, Winterfest and Winter Wonderland times,
  Gingerbread venue, Lego Saturdays Weekly, Larkspur storytime 10:30 AM, Social Klub free play 1-3 PM).
- **Golden Gate Mahjong titles end "w/ GG Mahjong"** (Spanish "con GG Mahjong"), ids 1696 and 1747 (`a3d65ab`); both link
  to goldengatemahjong.com/play. Search is region-scoped: a visitor whose last-tapped region is Telluride will not find
  Marin events until they switch back.
- **Pattern for a recurring program with irregular dates** (Alexandra asked for one recurring listing, not one-offs):
  Weekly on its weekday with `season_start`/`season_end`, **split at New Year (seasons do not wrap the year)**, every
  non-session date as `skip:`, and `expires` on the last date so the season does not come back next year. Same shape as
  Pavilion Playgroup (1156/1158). Used for ShaBabies Mill Valley, the Elf Hunt and Village Santa photos (daily: `day` lists
  all seven weekdays).
- **San Rafael Public Library moved to sanrafael.gov/events** (source #39 updated). Sausalito list views read fine in the
  in-app browser (sources #8/#40 noted).
- **Sponsorship (Oct 21-22):** Advertising Partners Upload now has `Kitsch + Sync` (Featured) and `The Cave` (Community)
  tabs; `Marin JCC` marked prospect; the Leadsheet lists all three as "(prospect)" with no live date.

## What changed 2026-10-21, in one pass

- **Phone sessions synced** (Oct 18-21, 25 commits by the phone and the nightly bot; listed in the repo log).
- **Three new sponsor prospects, mockups only; nothing about them is in `events.json` or `ads.json`.** All files are in
  `OAA Sponsorship and Partners\`, each vendor in its own subfolder, built in the app's own CSS and rendered with Edge
  headless. Each listing comes in two versions: `... mockup.png` has the review notes for Alexandra, and
  `... (for <vendor>).png` has no notes and is the one to send.
  - **Osher Marin JCC** (`JCC/`): JymBabies Mill Valley as a partner listing, built from the live record (id 59) with
    the JCC logo. The `Marin JCC` tab of `Advertising Partners Upload.xlsx` holds the 6 recurring JBaby programs plus
    the 2 ad hoc ones (Tot Pool Parties, Family Connections); Side by Side is left out (a pre-registered course). The tab
    was written via Excel COM, with time cells set to text (`NumberFormat '@'`) so "10:30 AM" is not converted.
    **Live-record fixes still owed:** 59's description says "Runs until 12:00 PM" (ends 11:00) and lacks the waiver
    note; 58's card shows $15 (now $20).
  - **Kitsch + Sync** (`Kitsch + Sync/`, family restaurant and play space, 1757 Grant Ave, Novato): Halloween Movie Night
    (The Haunted Mansion, Fri Oct 23, 5:00-6:30 PM, $18 with play and popcorn) as a partner listing, plus a **Featured
    carousel ad** modelled on the Social Klub ad, with a "Coming up" list of their events in place of offer codes.
    Their site sits behind a Cloudflare check: read it in the in-app browser.
  - **The Cave** (`The Cave/`, gymnastics, parkour and CrossFit; 412 Tamal Plaza, Corte Madera, and 25 Dodie St, San
    Rafael): three separate listings, Kids' Night Out (Halloween Night, Sat Oct 24, 4:30-9 PM, ages 5-12, $75.25 early
    bird / $86.20), Ninja Night (Sat Nov 14, 4:30-8:30 PM, ages 5-12, $99) and Sunday Open Gym (9-11 AM, ages 6+).
    inthecave.com reads fine with a plain fetch.
- **Logos saved to the shared `assets/` folder, at Alexandra's request:** `kitsch_sync_logo_long.png`,
  `kitsch_sync_logo_stacked.png` (their site serves WebP; converted to PNG) and `the_cave_logo.png`. The JCC logo
  (`marin_jcc_logo.png`) was copied there from the repo. The OAA logo was copied to
  `OAA marketing\Instagram templates\assets\`.

## What changed 2026-10-16/17, in one pass

- **Review workbook template standardised, with a new "Sources Used" tab** (Alexandra, Oct 17). Every region (Marin,
  Napa, Telluride) now uses the same four sheets and columns: Weekly Sweep (now with a `Source #` column), Questions,
  **Sources Used** (each source that produced a candidate, with the events it gave), Attestation Log. See "Review
  workbook format". `check_docs.py --attestation` now checks the Sources Used sheet too (`--partial` for a one-source
  review); self-test 12/12.
- **Telluride source #10, Visit Telluride's Festivals & Events calendar** (`4e1fa44`): first pass approved in full, 16
  events (ids 1679-1694: Pumpkins & Peaks, Adventures in Acting, Mountain Sprouts party, Mountainfilm for Locals, KOTO Ski
  Swap x3, Young Frankenstein x3, Lamplight Cemetery Tour x2, Ski Resort Opening Day, Freeski Film Night, gondola notice).
  Alexandra: Telluride content will skew more adult. The page must be read in a browser (see `sources/telluride.md`).
- **Housekeeping, later on Oct 17:** the leftover phone-session branch `claude/push-events-marin-app-cz0p19` was deleted
  from GitHub (everything on it was already in `main`; only `main` and `lockdown-edge-functions` remain). In open items:
  the GitHub / cloud-session issue is **closed** (Alexandra confirmed phone sessions read, commit and push); new **item 73,
  "Apply for the Anthropic startup program"** (name only so far); and Telluride items **66-70 merged into item 66**
  (entries 66a-66e; numbers 67-70 retired).
- **The Telluride partner is now named: Lee Shea** (Alexandra, Oct 17; "Lee Shea" is her first name, so use both words, corrected Oct 20), in this file, item 72 and `Telluride\PARTNER_SETUP.md`.
  The section title "Telluride partner sweep" is unchanged on purpose: Lee Shea's start-up prompt names it.
- **Search results now run soonest first** (`970fb94`, build 2026-10-17.1, tried locally by Alexandra first).
  `searchEvents()` sorts by next occurrence date (new helper `getNextOccurrenceDate()`, also used by
  `getNextOccurrenceLabel()`), then start time, then name; events with no upcoming date go last. "and", "&" and "+"
  now match each other. Search also skips retired (Inactive) records, which it had been showing (the same
  `shouldShowEvent` fix the Featured strip got on Oct 13). **To try a change locally**: the `oaa-local` preview needs a
  saved profile, or the app stops at sign-up; set `localStorage.oaam_user` in that localhost tab only.
- **Also added:** Pottery Barn Kids Halloween Craft Event, Sat Oct 24, 10 AM (id 1676, `af602a6`). The pull hook's
  time limit is 20 seconds (Alexandra).
- **First phone (cloud) sessions** (Oct 16-17). Events added from the phone: **1667** Coffee + Community @ Creekside Bakery
  with The Local Hype Girl (Wed Oct 21, 10-11:30 AM, Novato; retitled once; street address and audience still open, item
  58zq); **1668/1669** Marin Ski & Snowboard Swap (Sat Oct 17 / Sun Oct 18, 10 AM-4 PM at Alexandra's instruction though
  the flyer says 9-4, Demosport, 1101 Francisco Blvd. E, San Rafael; "Free entry" and indoors approved assumptions);
  **1670** Black Canyon Model Garden Railroad Open Day (Sat Oct 17, 10 AM-3 PM, 35 Bradcliff Court, San Rafael, from
  bsrr.net). New CLAUDE.md section **"Phone / cloud sessions (Claude Code on the web)"** explains how they work.
- **Phone sessions can now push to GitHub.** Reconnecting GitHub in claude.ai settings did not fix it; **installing the
  Claude GitHub App on the repo did.** (Details in the Phone / cloud sessions section.)
- **Desktop sessions now pull first, automatically:** a SessionStart hook in the Dropbox project folder's
  `.claude/settings.json` runs `git -C "C:\Users\AWalter\Code\out-and-about-marin" pull --ff-only` when a session starts.
  It never merges or overwrites: if the local repo has its own commits or conflicting edits, the pull just stops and
  says so, and the session carries on. Remove the hook from that file to turn it off.
- **The Village at Corte Madera** (`448f182`): Pottery Barn Kids storytime ends Oct 31 and the Mahjong Social (Thursdays,
  11-1) ends Oct 29. Both are now dated one-offs (1671-1674); seasonal 750 retired so it does not return next summer. There
  was no Village mahjong record before.
- **The Social Klub refreshed** (`448f182`): new The Awakening Breathwork (Oct 29, 1675, Grown-Ups Only!); 1334 now
  7-8:30 PM, $35 / $60 for two; 1648 (Sausalito Thrive free play) now says it includes a presentation and Q&A and that
  booking is for Sausalito voters.

## What changed 2026-10-16, in one pass

- **5 events added** (ids 1662–1666, `1787396`): Trick or Treating with Horses at Halleck Creek Ranch (Sat Oct 24, 4-7 PM,
  RockRose Ranch, 3311 Nicasio Valley Rd; flyer from Instagram, confirmed on halleckcreekranch.org/events); Citrine free
  community class, Guided Hypnosis & Sound (Thu Oct 22, 6:30 PM, Larkspur, Grown-Ups Only!, from its Momence page, read in
  the in-app browser while Chrome was disconnected); Katie Mae's free Zoom parent sessions (Coaching Conversations Oct 20
  and Nov 17, Conscious Parenting Lab Nov 12; type Community Event, `Virtual`).
- **New Marin source 49: Katie Mae, withkatiemae.com/events** (Alexandra: "free events from here and add to source list").
  Free events only; the $35 workshops are left out. `sources/marin.md` Source count is now **49**, so the next Marin
  sweep workbook needs 49 Attestation Log rows or `check_docs.py --attestation` will fail.

## What changed 2026-10-15, in one pass

- **11 events added from Alexandra's screenshots** (ids 1651–1661, `7718b72`): Pini Kid's Club Halloween sun catchers
  (Oct 17, San Marin store; the flyer graphic said Sept 17, the caption Oct 17, caption used), Free Art Lessons / ArtBridge
  kickoff with CoachArt (Oct 17, MV Community Center, ages 6-15), Sing! Marin World Singing Day (Oct 17, Marin Country
  Mart), Michaels Halloween Fest (Oct 17, San Rafael, the only Marin Michaels; national promo, "call ahead" in notes),
  thRED TENT pop-up sale (Oct 18, Green Door Design, Community Event), Sound Bath with Blue Muse Healing (Oct 22, Church
  of Our Saviour, Grown-Ups Only!, time TBA), Jewelry Pop Up Fundraiser for Fire Foundation (Oct 25, Lumber Yard, title
  as the maker asked), Witch's Brews and Stews (Oct 31, Toby's Feed Barn, WMI PTSA), Bolinas Winter Faire x3 (Dec 11-13,
  all expire Dec 13; Santa Sunday Dec 13 2-4 PM in the Dec 13 record).
- **Updated 1160 Downtown Getdown** (Oct 17): ends 6:00 PM, not 6:30; band Danny's Live Dead. **Not added:** the Play-Well
  Haunted House LEGO workshop, already id 1215.
- **Assumptions to confirm** (in open items 58zp): Pini Kid's Club cost set to Free (not stated); Sound Bath time and price
  unknown; Michaels details not confirmed by the San Rafael store.

## What changed 2026-10-14, in one pass

- **Marin weekly sweep, Oct 14 - Dec 1** (workbook `daily_sweep_2026-10-14_review.xlsx`, attestation 48/48). Alexandra's
  decisions applied in `8f4ba49`: **27 events added** (ids 1624–1650: Marin Girls Chorus, Indigenous Storytelling x2, South
  Novato Ingrid Dec 23/30, Belvedere-Tiburon crafts / Sewing Bee / THE HANGOUT x4, Larkspur Chess Club x3, San Rafael extra
  Sing-Along and Books Beyond Borders, San Anselmo Read to a Dog Nov 4 and Seed Fair, Summit Sips hike, San Rafael Day of
  the Dead, Bolinas Día de los Muertos, Veterans Day program, Pink Halloween Tea, JCC Shabbat Shmooze (monthly) and
  Festival of Lights, Social Klub free play, Mill Valley Panel to Panel). **Record fixes:** 980 D&D Fairfax made Monthly
  (3rd Wed); 1156/1158 playgroup no-class skips; 829 retired, 830 retitled Thankful Bellies; 1124 wait-list note; 1419 time
  5 PM; 951 time 6-7:30 PM; 474/475, 707, 129 retired (no longer listed); Dec cancellation ALERTs on 6 and 7.
- **Fetch routes learned, now written into `sources/marin.md`:** Sausalito city and library calendars must be read in
  **list view** (the month grid hides events behind "+2 more"); Marin Humane has a raw JSON events feed; MCFL's
  `gateway.bibliocommons.com` API is the raw route for all ten branches; Barnes & Noble needs real Chrome and a
  click on each day; FIT4MOM's schedule is a Glofox frame; Mill Valley's calendar IDs changed again (source 7).
- **Marin Mommies proved mostly a cross-check this week:** the roundup and all 14 days gave one new event; nearly
  everything else was already in the database. Two of its listings were wrong (a Monday Graveyard Stroll that does not
  exist; Hauke pop-up storytime shown on Thursdays), caught by checking the organiser.
- **Open items:** 58zm (Nicasio movie night, organiser unconfirmed), 58zn (Elf Hunt 2026 dates), 58zo (Instagram:
  highlight the Sausalito Thrive free play), 58m updated.

## What changed 2026-10-13, in one pass

- **Bug fix: the Featured carousel could show retired events** (e.g. id 789, a misdated movie night retired Sep 8). It now skips anything the main list hides. See the Featured strip section.

- **Featured carousel: 12 cards and a "Community Resources!" card** (Marin view) that opens the Resources tab at the top (`57f0796`, build 2026-10-13.1). See the Featured strip section.

- **Kids Eat Free listings removed from the event feed** (`4362c54`): ids 1118 (Hotboys), 1119 (Finnegan's),
  1356/1357 (Asian Box), 1369 (Amici's) set Inactive. The deals stay on the Resources dining table (starred rows);
  rule added to the dining section so a sweep does not re-add them.

## What changed 2026-10-12, in one pass

- **9 events added from screenshots and a link** (ids 1615–1623, commits `2e04846`, `3dc40b9`): Lair of the Dragon Queen
  haunted house (Stinson Beach, Oct 31), Move Better, Live Better (Mill Valley Downtown Plaza, Oct 15), Free estate planning
  talk / Numbered with the Saints (Church of Our Saviour, Nov 1, Grown-Ups Only!), Novato Mothers Club family hike (Nov 7,
  meeting place unknown: item 58zl), Walk: Mom Life on the Move Walk (Dr. Insomniac's, Nov 14), Blood Drive at the Bay Model
  (Nov 19, Grown-Ups Only!), and three Our Sisters Keeper December events in Marin City (wreath making Dec 14, pajama sip &
  paint brunch Dec 16, Christmas Eve toy drive; website = their Upcoming Events page, as Alexandra asked).
- **Not added because already covered:** Sausalito Art & Harbor Days Oct 24 (id 97, 4th Saturday) and the Marin Hiking Moms
  hike Nov 14 (id 255, 2nd Saturday). **Held:** Our Sisters Keeper's Dec 30 movie day (no time; public access unclear).
- **Undated organiser page:** Our Sisters Keeper lists dates with no year; held until Alexandra confirmed 2026 (the
  stale-year rule). Assumptions to verify are in each record's `internal_notes` (Stinson Beach Community Center address,
  the blood drive's sign-up site).
- **Retitled at Alexandra's request (`a6e6f41`):** "Walk: Mom Life on the Move Walk" and "Free estate planning talk /
  Numbered with the Saints" (cost now "Free (lunch included)" to match).
- Health: `events.json` 640 events, max id 1623; checks clean apart from the documented findings.

## What changed 2026-10-11, in one pass

- **Fixes from the 2026-10-11 test run** (report: `Downloads\telluride_partner_sweep_chat_test_2026-10-11.md`). Alexandra tested the partner prompt in **Claude Chat** by
  mistake; the partner uses **Claude Code** desktop (confirmed). Chat's cloud workspace cannot reach the library feeds or
  Dropbox, so those findings do not apply. Kept: retry each download up to 3 times, 30 s apart, before stopping (GitHub
  answered one 429); `check_docs.py` now says a missing region file probably means a failed download; neutral wording
  (`python`/`python3`, `/` or `\`, browsers named by what they are); setup page says use the prompt as written, in Claude
  Code. **New rule for every region: feeds (iCal, JSON APIs, long paged lists) must be read raw and in full; a
  summarizing fetch never counts, and an unreadable feed is attested INCOMPLETE while the sweep finishes** (Alexandra:
  record and finish).

**Older "What changed" logs, the 2026-08-21 state of play and the documentation-drift notes are in `HISTORY.md`.**
- **Sponsor Leadsheet** (night of 2026-10-10): new first tab `Leadsheet` in
  `OAA Sponsorship and Partners\Advertising Partners Upload.xlsx` listing sponsors that are live on the site:
  Golden Gate Mahjong (09/28/2026, Community), The Social Klub (09/30/2026, Community + Featured), FIT4MOM Marin
  (10/09/2026, Community + Featured). See "Where the non-repo files live".

## What changed 2026-10-10, in one pass

- **Colorado events seen in a Marin feed: not a data bug.** The live data and code were clean (0 Telluride records in the
  Marin view across 9 weeks). The cause was a tab still running the pre-Telluride page against the new `events.json`.
  **Fix shipped: auto-update** (`05dc754`). Open tabs read `version.json` when they return to the foreground (and every 30
  min) and reload once if `APP_BUILD` differs. **Run `python bump_build.py` after any `index.html` change** (Git workflow
  section). Region stays in localStorage: Alexandra wants returning visitors to reopen on the region they last chose, and
  first visits default to Marin. An attempt to reset everyone to Marin each visit was started and reverted at her request
  before shipping.
- **Kid-Friendly Dining table now 17 rows:** added Boudin (The Village, not Town Center as given), El Huarache Loco and
  Souvla (Marin Country Mart), Blue Barn Novato, Pond Farm; Gott's patios and parklet; Hook Fish Co. at Tam Jct.;
  **asterisk + footnote** on kids-eat-free restaurants (Resources section).
- **Events:** Peace, Love & Lullabies (Social Klub partner, Nov 28, id 1610), Belvedere Halloween Carnival (Oct 25, 1611),
  Music with Megan @ Marin Country Mart (Oct 10, 1612, a deliberate duplicate of the id 56 slot), Bay Club Free Tour Day
  (Oct 17 and 18, 1613/1614, Bay Club Marin, 10-4, other locations named in the description).
- **Naming rule:** every Megan Schoenbohm event is titled `Music with Megan @ <venue>` (ids 1353, 1382, 1383 renamed).
- **The Dropbox move** (night of 2026-10-10): see the top of "Where things live" and the full record in
  `OAA maintence and content\Dropbox_move_plan_2026-10-10.md`. 3,111 files checksum-verified; repo pushed from its new path.
- **Claude sidebar:** all OAA sessions are filed under a custom group "Out AND About" (new sessions must be filed by hand).
- **Metricool:** the first auto-publish (Sat Oct 10, 7 AM) went out as planned.
- **Docs restructured late 2026-10-10 (commit `f310731`, Alexandra):** one rulebook for every region. CLAUDE.md now holds
  every rule plus the single "Weekly sweep" procedure and "Processing an approved sweep" (merged from `run-sweep.md` and
  `process-sweep.md`, now two-line pointers). Region source lists are in `sources/marin.md` (49 since 2026-10-16), `sources/napa.md` (30,
  rewritten from one paragraph into a numbered list) and `sources/telluride.md` (9), all in one fixed header + numbered
  format that **`check_docs.py`** enforces (`--self-test` proves it catches 5 kinds of breakage). Dated stories moved to
  `HISTORY.md`. CLAUDE.md went from 180 KB to 152 KB; all 1,477 old lines were checked against the new files.
- **Telluride sweeps move to Alexandra's partner, Lee Shea:** her own Claude Code works in the shared Dropbox `Telluride` folder with
  fresh downloads of the rulebook, tools and event list each sweep (no Git), saves `Telluride\Sweeps\telluride_sweep_YYYY-MM-DD_review.xlsx`, and
  renames it `…_APPROVED.xlsx` after review. Only Alexandra's Claude Code processes and commits. Setup page:
  `Dropbox\01. Out AND About Files\Telluride\PARTNER_SETUP.md`. **Rule:** a region never gets its own rule; a rule that
  seems region-specific is changed in CLAUDE.md for everyone, with Alexandra's OK.
- **Partner sweep made self-contained, and a completion check added (late 2026-10-10):** her start-up prompt is now five
  sentences that download CLAUDE.md and point to the new subsection "Telluride partner sweep", which holds every
  partner-specific step (downloads, `OAA-rules` as `<repo>`, the Claude in Chrome extension for tier 3, save, stop).
  **New `check_docs.py --attestation <workbook>`** confirms one Attestation Log row per source in the region file, each with
  a Result and none banned; it runs at the end of every sweep (procedure step 5) and before processing (step 0), for
  every region. Self-test covers it; verified on the real Telluride (9/9) and Marin Oct 8 (48/48) workbooks.
- **Partner prompt carries the dates (Alexandra, late 2026-10-10):** she writes today's date and the sweep period
  ("Today's date is MM/DD/YYYY, and the sweep should cover MM/DD/YYYY - MM/DD/YYYY") as its first sentence; "Telluride
  partner sweep" step 2 takes the window from those dates and asks her if they are missing or look wrong. The full
  six-line prompt is on `Telluride\PARTNER_SETUP.md`; keep that page and this section in step.

## 2026-12-15 (weekly sweep, desktop)

- **Marin weekly sweep, window Dec 15 – Jan 18. PROCESSED 2026-12-15 (script `sweep_tools/apply15.py`).** Review file `daily_sweep_2026-12-15_review.xlsx` (Dropbox, OAA maintence and content; builder `sweep_tools/build15.py`): 49 candidate rows, 19 record fixes, 23 questions, Metta comparison, 56-row attestation (`--attestation` complete). **Result:** 46 events 2283-2328, all 19 record fixes (853 as an alert, not a skip), January 'No session listed' alerts on 8 Belvedere-Tiburon records, 1935 and 1926 Inactive, Phoenix Noir seat $12, Social Klub holiday hours on its card. Skipped: Larkspur Chinese Mahjong, CircleMoms, the two Sweetwater evening shows. Added separately the same day: Metta events 2276-2279, Littles Music 2280-2282; Metta's fertility series 2179 deleted. The Artist's Way (2315) is on both the card and the feed: the row said 'put on feature card', Question 2 said yes to going live.
- **Not read:** only #9 Enjoy Mill Valley (Cloudflare, not bypassed). Claude in Chrome never connected; the in-app browser read what used to need Chrome (B&N both months, Instagram for #46 and #52, the Lark showtimes calendar). Not published yet: January Learning Bus PDF, January Marin Magazine, January Kitsch + Sync calendar; county, San Anselmo and BelTib January library listings are partial.
- **The Lark's `/showtimes/` calendar lists films its Holidays page omits** (Prince of Egypt, extra Nutcracker dates, the Studio Ghibli series): read it every sweep. Its ticket host (agileticketing) is blocked, so prices come from the film pages only.
- **Marin Mommies' next weekend post can be open at its guessable URL before the homepage links to it, and can still hold last year's items:** the Dec 18-20 page listed The Gift of Nothing, which marintheatre.org shows ran Dec 13-23, 2025. Confirm each item with the organiser and re-read once linked.
- The holiday banner covers Dec 24, 25, 31 and Jan 1, so missing library sessions on those days get no ALERT (her Nov 19 decision).

## 2026-12-17 (phone session)

- **Metta Family Yoga added (ffb4eb3):** ids 2352-2357, Family Yoga with Michelle Wing / It's Yoga Kids, Sundays 11 AM-12 PM
  at Metta Yoga San Rafael: Jan 17 (MLK Day), Feb 14, Mar 14, Apr 18, May 9, Jun 13 2027. $50/family or $120 3-pack. Source
  `mettayogastudio.com/events/family-yoga`; Ashley (Metta) had texted that she emailed the Jan-June family classes. Partner
  records, website = /mama. The Winter Kids Yoga Series (2222) was re-checked against its page: matches.
- **Source #54 (Metta) rewritten** at Alexandra's request: the old text named 2168-2179 (2179 was deleted Dec 15), left out
  2212/2213, still named the ended fall series 2167 and an "open as of 11-28" list that had been resolved. It now lists all 14
  weekly classes (matching the card's 14 `hours` rows), 2222, 2352-2357 and 2276-2279, keeps her settled skips, adds the two
  series pages to step 2, a rule to confirm Ashley's texts/emails on Metta's page, and a renewal reminder (card ends Feb 28).
  CLAUDE.md "Where to pick up" items 3 and 6 corrected to match.
- Ashley also asked Alexandra for a short video for Metta's Instagram (how she took classes at Metta and started the site).
  A ~20-second script was drafted in chat; Alexandra will record it herself.
- **Kitsch + Sync times confirmed by email (Alexandra's screenshot):** 2108 Holiday Family Karaoke Fri Dec 18 now 5-7 PM (was
  placeholder 5-8), 2117 Grinch Pajama Movie Night Wed Dec 23 5-6:30 PM (was 5-8), 2119 Shake Off the Sugar Sun Dec 27
  5-7 PM (was TBA); placeholder warnings removed from their notes. 2109 Solstice Jingle + Mingle (Dec 20, 5-7) and 2121
  Noon Year's Eve (Dec 31, 11-12) confirmed still on; 2121's note now advises arriving 11-11:30 AM. Item 58 zzg fully
  answered: its other question, 1864 (Happy Talk Holiday Pop-Up, Tue Dec 8), lapsed when the event passed and the
  nightly cleanup removed it on Dec 9.
- **Kitsch + Sync open items reorganized (Alexandra):** open: card renewal by Jan 21, 2027; prices for 2110/2111 (Dec 21);
  January event list. Closed: brand colour (#FFD200 already on the card) and the sweep-source question (#52 since Nov 10).
  open_items.md and the dashboard are updated from phone_inbox.md at the desktop.
- **Marin Buzz weekend roundup (Alexandra's screenshots), applied at her numbered call:** added 2358 Christmas Jug Band's 50th
  Sleigh Ride (Sweetwater, Mon Dec 21, 7 PM, $34; confirmed on Sweetwater's calendar, price from Marin Buzz), 2359 Jingle
  Mingle with Santa (Stinson Beach Community Center, Sun Dec 20, 4-6 PM; unconfirmed), 2360 Holiday Craft Fair at Toby's
  Feed Barn (Sat Dec 19, 10-4, Santa 2 PM; unconfirmed), 2361 King Tide Kayak Tour (Sea Trek, Tue Dec 22, 9-noon, 14+;
  confirmed on seatrek.com). 1929 Charlie Brown Christmas: red Sold out banner for Dec 20. 2351 Frozen: cost $23 adults /
  $18 kids (Marin Buzz). Skipped by Alexandra: Makeroom Santa's Workshop (no address found), Fath Chamber Players
  (no 2026 date found), The Fly story slam. Nine other Marin Buzz items were already in the app.
- **Week ahead post (Sun Dec 20, 5:00 PM PT) updated to v2** at Alexandra's request: the Point Reyes solstice slide (2261) replaced by the King Tide Kayak Tour (2361, Tue Dec 22); new caption line "Tue: paddle the king tide in Sausalito (ages 14+)."; first comment unchanged. Metricool 470662125 is now **473585531**; all five images checked by md5. Original `ig/week_ahead_dec20/` kept; new version in `ig/week_ahead_dec20_v2/`.
- **Kitsch + Sync Parent Cheat Sheet (Instagram, Dec 18 - Jan 4) applied** (Alexandra approved): all 12 times matched. Holiday events marked as free (cost "Free", "Food and play passes for sale." moved to notes, because only an exact "Free" counts for the Free filter): 2108-2110, 2112-2115, 2118-2121. Grinch movie night 2117 now "$19 non-member · $6 member", sign up, title "The Grinch (2018)". Cookie decorating 2111: sign up and pay on the Sugar and Spice Novato site (price still unknown). Trivia 2113 and White Elephant 2118 need sign-up; White Elephant gift is $15. Parents' Happy Hour Thu Dec 24 (2116) retired: the sheet lists Tue/Wed only and they close at 2 PM that day. Holiday hours added to the Kitsch + Sync card (`ads.json` hours_note; remove after Jan 4).
- **Tam Junktion Holiday Open House added (922e504):** id 2362, Grown-Ups Only!, Mon Dec 21, 6-8 PM, 256 Shoreline Hwy, Mill Valley (the flyer's address; the Luma map pin said 256 Almonte Blvd), free, RSVP on Luma.

## 2026-12-18 to 2026-12-19 (phone session, continued)

- **Metta Instagram Reel (Featured Partner package): mockups v1-v16 built in the phone session's scratchpad (not the repo).**
  Plan agreed with Alexandra: a Collab Reel with @mettamamamarin, posting late January 2027; goal = new app sign-ups; call
  to action = Metta's free first class; audience prenatal to young children; English only; casual phone-shot style. v16 is
  ~49 seconds: four still photos with a sepia wash and an AI voice (edge-tts, Ava), captions burned in. (1) Metta's own
  Yoga Nidra photo (K. Fox Photography, fall 2025 shoot, from mettayogastudio.com), cropped to the bump with the head out,
  heading "PREGNANT → BABY → TODDLER. ONE STUDIO. METTA MAMA YOGA."; (2) Alexandra's own photo with her baby on a bed, a
  small smiley over his face; (3) her son in downward dog; (4) the Template A end slide from `ig/week_ahead_dec20_v2/slide-5.png`
  (says COMMENT "OUT"). Final script: "I'm Alexandra, a local Mom and Founder of Out AND About Marin, and I started at Metta
  Mama when I was pregnant with my son." / "Then came baby yoga, where we both tried to touch our toes. Nobody cared if he
  cried." / "Now we practice downward dog side by side. His lasts about four seconds before he's running laps... and nobody
  cares!" / "Out AND About Marin is a free web app for family programming across Marin, featuring storytimes, fitness
  classes and community events. I built it so moms and caregivers can easily sort and find all the best things to do with
  their kiddos in one spot, including the over 10 weekly classes at Metta. So sign up at outandaboutmarin.com, and don't
  forget that your first class at Metta is free." **Deliberately not committed:** the family photos must stay out of the
  public repo. Open: ask Metta's permission for their photo; Alexandra records her own voiceover; whether the end slide
  should say "First Metta class free" instead of COMMENT "OUT".
- **Osher Marin JCC: partnership contact handed from Rachel Weiss to Kaitlyn, Director of Marketing & Communications.**
  Kaitlyn emailed 2026-12-19 offering complimentary JymBabies sessions for Out AND About families a few times a year
  (San Rafael and Mill Valley) in exchange for awareness, and asked for a call. Alexandra replied the same day (draft from
  this session): yes to a call; Jan 27 (id 2266, time/place assumed 9:30-11 AM San Rafael) as the first free session,
  asked her to confirm; proposed one free session per quarter alternating sites; OAA gives a Partner badge, an Instagram
  post and a weekly-roundup mention; asked what the JCC can share back (newsletter, social, front-desk flyers). The paid
  Featured Partner card is held for the call (mockups ready).
- **Larkspur Library Preschool Storytime** (WhatsApp screenshot): already in the app as id 2275 (Thursdays 3:30 PM,
  Jan 28-Feb 25 2027). The flyer confirms "best for children ages 3-5 and their caregivers"; end time, room and
  registration still unknown (next sweep). The Friday 10:30 AM storytime it mentions is id 15, which matches.

## 2026-12-20 (phone session)

- **Flood Watch on Resources now shows the Emperor Tides post** (Alexandra: "add the flood slide to the top of the
  resources page temporarily"): slides 1-4 of `ig/emperor_tides_dec19/` (cover, Manzanita, Lucky Drive, Flood Toolkit)
  saved as `assets/flood/tide_dec19_1..4.jpg`, replacing the Nov 20 king tide images in `#floodWatch`; new alt text;
  `data-until` 2026-12-27, so the box hides itself from Dec 28. Build bumped (2026-12-20.1). Checked headless at 390 px:
  shows on Dec 20 with all 4 images loaded, hidden on Dec 28. The Nov images stay in `assets/flood/`.

## 2026-12-20 to 2026-12-21 (phone session, continued)

- **Little Village Marin playdate** (Mon Jan 11, 9:30-11 AM, JymBabies Mill Valley, free, RSVP): Alexandra sent the
  flyer, then said "Stop, don't include." Not added; do not re-propose.
- **Metta Mama Instagram Reel, v17 and a change of direction (item 21).** Alexandra recorded the script herself (one
  Voice Memo, clean take, about 45 s). v17 used it in place of the AI voice: cleaned up (high-pass, light noise
  reduction, compression, loudnorm to -16 LUFS), split at her pauses, captions timed from a word-level transcript
  (faster-whisper, installed in the session). She then rejected the still-photo Reel: "very janky and unprofessional",
  and asked for other directions. Diagnosis given: four different looks in 45 s, stills in a motion format, visible
  workarounds (emoji over a face, cropped head). Options offered: **A** designed collab carousel in Template A style
  with Metta's professional photos; **B** screen-recording Reel of the app (Fitness filter → Metta card → class
  schedule → first class free) with her voice; **C** Metta films 10-15 s of class footage, she adds voice; **D** her on
  camera, 15-20 s; **E** hire a local creator or Metta's photographer. Recommended **A + B** (carousel as the collab
  launch, the app Reel a week later). **Waiting on her choice.** The recording, v17 and the photos stay out of the repo.
- **Pony rides, Marin Country Mart, Sun Dec 27, 11 AM-3 PM** (from a Marin Magazine Instagram roundup): not on the
  Mart's own events page (rendered in a browser on 2026-12-21). Summer record 127 (Seasonal, ended Sep 27) stays as it
  is. Alexandra: skip for now, she will confirm with the Mart.
- **Mart Littles Yoga on Sundays**: the Mart's events page lists Mart Littles Yoga at Love Story Yoga on Saturdays 9:30
  AM **and Sundays 10:30 AM**; the app has only the Saturday class (1201). Asked Alexandra whether to add Sunday; not
  answered yet.
- **Thursday Marin Farmers Market moved to Wed Dec 23** (`7d154f9`), confirmed on agriculturalinstitute.org's banner
  ("No market on Thursday, December 24"): one-off **2363** (Wed Dec 23, 8 AM-1 PM) and `ALERT[2026-12-24]` on weekly
  65. Checked headless: the alert shows on Dec 24 only; Dec 17 and 31 are normal. All lints clean; the duplicate scan's
  5 findings are all older and unrelated.

- **Sign-in changed (Alexandra, 2026-12-21, build 2026-12-21.1):** the login asks for "Your 10-Digit Number" (any 10 digits; phone recommended so the PIN can be reset by text), not "Phone Number". Sign-up already accepted any 10 digits and rejected a taken number, so no Supabase change. The Forgot PIN sheet says reset only works for a mobile phone that gets texts; the taken-number message points to Forgot PIN; the sign-up help suggests a 555 number when not using a phone. The sign-in, sign-up (both steps) and PIN reset screens are now fully in Spanish, including for signed-out visitors whose language is Spanish.

## 2026-12-21 to 2026-12-24 (phone session, continued)

- **Noon Year's Eve at Bay Area Discovery Museum added (2365, Thu Dec 31, 9 AM-2 PM, $35, members $10, tickets
  required)** from Marin Mommies' New Year's Eve roundup, confirmed on the museum's own page (`e3caed4`). The other
  Marin items in that roundup were already in the app.
- **One-source sweep of Marin Mommies' weekend roundup for Dec 25-27: nothing new to add.** Checked against organisers:
  the Light Spectacular movies are 5:30 and 7 PM per the county page (1930/1931 already right); Miracle on 34th Street
  is Sun 3:15 PM per the Lark's ticket page (2249 right). Winter Wonderlab at BADM left out (drop-in programme rule).
- **Holiday Happenings: the Sausalito Gingerbread House Tour row removed** (`8cdf777`, build 2026-12-24.1). Alexandra:
  voting is over; the SurveyMonkey ballots were confirmed closed (voting ended Dec 12, not Dec 31 as the row said).
  Checked headless: 8 rows remain, no errors.
- **Instagram, three posts scheduled (Template A, Metricool images checked by md5 each time):**
  - **Holiday Weekend #4, Christmas weekend Dec 25-27: Thu Dec 24, 4:00 PM PT (483773872)**, `ig/holiday_weekend_dec25/`.
    Cover "Presents opened. *Now what?*" (headline 118 px, matching weekend #2); each event carries a gray "what it is"
    line (e.g. "a holiday movie at the Lark"); 10 outings; Gingerbread Tour taken off (voting closed). First comment:
    "Pajama day or out the door? Which team are you on this weekend?"
  - **Winter break rainy-day post: Sat Dec 26, 5:00 PM PT (483785544)**, `ig/winter_break_rain_dec26/`. A refresh of the
    Nov 22 "School's out. Rain's in." post: kicker WINTER BREAK, "No school. No sun. *No problem.*", "23 indoor escapes
    for the week after Christmas", rainy window with a wreath and holiday lights, "WINTER BREAK PLAN" pill, note "Holiday
    hours vary. Check before you go, especially Dec 31 and Jan 1." Towns Z to A (Sausalito first), places A to Z; same
    23 places (Marin 14, Sonoma 5, SF 4). **Holiday hours of the 23 places were not checked.** First comment: "Tell us
    your secret rainy-day spot. We might add it to the list!"
  - **"Happy Noon Year, little ones!" (New Year's Eve ideas, replaces the Sun Dec 27 week-ahead): Sun Dec 27, 5:00 PM PT
    (483821141; was 483801552 before the cover swap)**, `ig/noon_year_dec31/`. Events in her order: Bouncy Ball New Year
    923 (Novato, noon), Kitsch + Sync Noon Year's Eve Balloon Drop 2121 (11-noon; free per their Parent Cheat Sheet,
    "FREE except where noted"; the sheet does not say whether a play pass is needed, told her so), BADM 2365. Cover went
    through several rounds: final layout (Alexandra asked "you are a creative I hired, how would you arrange this?") is a
    small logo + name line, "NEW YEAR'S EVE · THU, DEC 31", a big three-line headline, "(Find a New Year's party that
    ends before naps...)" in light italics, a gray-blue **ringing alarm clock** line drawing (she chose option 11 of 12
    drawn: clock, balloons, sun in a party hat, bouncy balls, ball drop, "12:00", party horn, confetti popper, countdown
    crown, fireworks, alarm clock, "2027"), and SWIPE. Live cover file `slide-1b.png` (source `cover.html`); the first
    cover is kept as `slide-1_old_cover.png`. First comment: "What's your family's New Year's tradition with little ones?
    Share it below!" (her pick, option 5).
- **Login change** (10-digit number, Spanish) is recorded in the section above.

## 2026-12-24 (desktop): Belvedere-Tiburon recheck applied, phone inbox processed

- **Nine one-offs added (2366-2374)** from the Belvedere-Tiburon calendar (source #26, read to Feb 28), approved by Alexandra: Afterschool Lounge Jan 20 and 27, Hootenanny Jan 22, Ukulele Jam Jan 22, French Storytime Jan 27, THE HANGOUT! Jan 27, Puzzle Swap Jan 30, Zebra Day storytime Jan 31, Teddy Bear Tea Feb 27 (tickets Jan 12, price not published).
- **Corrections:** Ukulele Jam 985 skips Jan 15; Baby Bounce 1 and Mosaic Monday 180 skip Jan 18 (closed, MLK Day); Chess Club 951 and THURS-DIY 984 skip Dec 31 (closes 1 PM). On Dec 21 the outdated January 'No session listed' warnings came off seven records.
- Phone inbox (Dec 21-24) applied to open_items.md and emptied; the three scheduled posts' slides copied to Dropbox.

## 2026-12-26 (desktop): Napa sweep Dec 27 - Jan 31 processed

- `napa_sweep_2026-12-26_review.xlsx`, 32 sources read, attestation complete. **19 added (2407-2425)**: First Day Hike, EcoFitness Hike (now Monthly, replaces expired 2072), Brannan Center x4, five Nimbus workshops, Napa Lighted Art Festival (two Weekly rows, 2412/2414, Jan 16 - Feb 14), Merryvale trivia Jan 22, Beringer Lunar New Year, The Village's Sensory Session and After School Club, Teen Wednesdays, re:fresh.
- 2338 became the weekly Teen Tuesdays listing (to Mar 2); 2339/2340 Inactive. 518 and 519 (The Saint) Temp. paused. 833 skips Jan 1.
- All 8 record fixes applied: balloon drop 2063 ends 12:30 PM, rink 1847 opens 11 AM, Nimbus address 649 Main St, 2337 retitled, market link 2073/2074.
- **Season trap:** the app matches `season_start`/`season_end` by whole week and in the year of that week's Monday. A mid-week start needs `skip:` dates (2412/2414), and a Jan 1-3 half of a split season never renders (1848), so 1847's `expires` now runs to 2027-01-03.
- Held: Sock Monkey Workshop (Nimbus page gives two locations). Sources 31 (Nimbus) and 32 (The Village Calistoga) added to `sources/napa.md`.

## 2026-12-27 to 2026-12-29 (phone session)

- **Choose your own adventure:** The Cave's Sunday open gym added to `adventure.json` as two rows, Corte Madera and San Rafael (`1bbe34a`). They are not in the Dropbox sheet yet, so the next `adventure_io.py` run would drop them: the phone inbox has the rows and OVERRIDES to add first.
- **Events:** Gear Demo Day @ Milkweed, Sat Jan 9 2027, 9 AM, added as 2426 (`059750a`). Home Depot Kids Workshop: 435's notes tidied (first Saturday of each month, 9 AM to noon, register for a kit), and a Napa copy added as 2427 (The Home Depot, 225 Soscol Ave, Napa; `519b24a`); both render Jan 2, Feb 6, Mar 6. 435's `internal_notes` asks for the extra Nov 20, 2027 workshop to be added later.
- **Instagram, published:** holiday weekend #4 (Thu Dec 24, 4 PM; Metricool id is now 484842395, re-created on Dec 24, instagram.com/p/DhWcmIdCNcl), winter break rainy-day (Sat Dec 26, 5 PM, 483785544, instagram.com/p/Dhbs5qeiNwD), Happy Noon Year (Sun Dec 27, 5 PM, 483821141, instagram.com/p/DheR1kdjPUo). Their `ig/` folders stay until Alexandra approves deleting them; `holiday_weekend_dec25/` must stay while the Raincation builder reads it.
- **Instagram, scheduled: "Raincation guide"**, outdoor rainy-day spots, Tue Dec 29, 5:00 PM PT (Metricool 492683110), `ig/rain_outdoors_draft/`. Companion to the Dec 26 indoor post. 6 slides: cover (v10: navy, flat yellow rain boots and a lemon with a stem at one end, "When life gives you lemons, make lemonade. / When Marin gives you rain, go outside.", "21 outdoor spots"), Southern / Central / West / Northern Marin lists with an approximate walking distance under each town, and the tilted-phone end slide. No safety slide (her call). Credits in the caption: @em_jazzzy and @candaceinseason. First comment: "Did we miss your family's go-to rain spot? Drop it below!"
- **Rhubarb Trail added 2026-12-29 (Meg's WhatsApp tip): 22 spots** (`45c79ac`): new Southern Marin row "Rhubarb Trail, Woods and meadows, with tall trees for cover, Mill Valley, ~1.6 mi" after Tennessee Valley (7 rows, row height 100px); cover and caption now say 22. **Metricool post 492683110 was NOT updated**: it still has the 21-spot images and "21 of them" in the caption (the phone session was cut off at the update). To use the new version, update the post with the 6 `ig/rain_outdoors_draft/slide-N.png` images and "22 of them" before 5:00 PM PT.
  - Cover took ten versions; her rules from it: boots must look like classic kids' rain boots (not socks, not Santa boots), a lemon's stem goes at one end, flat art rather than shading. Earlier covers are kept as `slide-1_v6.png` to `slide-1_v10.png`; `VERSION` in the builder picks one.
  - Two different Cascade Falls (Mill Valley, Cascade Dr; Fairfax, Cascade Canyon) are both listed, with the town in the name. Old Mill Creek salmon are occasional (Chinook seen Dec 2024, Mill Valley StreamKeepers), so the slide says "some winters". Distances checked on park pages for Rush Creek (flat, up to ~3.8 mi), Stafford Lake (~1.7 mi loop) and Olompali (~2.5 mi Miwok Loop); the rest are general estimates.
  - "Miller Grove", from her first list, was never identified and is not on the slides.
- Health 2026-12-29: 521 events, max id 2427; notes, bilingual, location and pill lints 0; duplicate scan 5 findings, none new (e.g. 2308 vs 175, Bolinas Jan 9); `check_docs.py` clean.

## 2026-12-29 (desktop, phone sync)

- Phone inbox applied. The Cave's two rows added to the adventure sheet and `adventure_io.py` (sheet Program `Sunday Open Gym`, mapped to Open Gym); rebuild gives the same 26 places. Raincation slides and builder copied to Dropbox `Instagram slides\raincation_dec29`.

## 2026-12-29 (desktop): sponsor review

- All six sponsors checked against their sites, Instagram and live schedules. The Social Klub, FIT4MOM, Kitsch + Sync and The Cave match. Alexandra approved the rest ('Yes, make them').
- **Metta:** added 2428, 2429 (Mindful Dads, May 2 and Oct 17 2027) and 2430 (Infant Massage, May 8 2027); 2174 skips Sat Jan 9.
- **The Phoenix:** added 2431 (pop-up grand opening, Sat Jan 16, Time TBA); 2125 ends 8 PM; Featured card has a 'January 4 - 10: Closed' hours row. **`hours_style: table` cards never show `hours_note`**, so put closures in the hours table.
- **Reading tips:** Metta's live schedule is public JSON, one week per request: `mettayoga.marianatek.com/api/customer/v1/classes?min_start_date=&max_start_date=&page_size=200` (max 7 days). Glofox's day view can show the previous day's class for a moment: wait and re-read before reporting a change.
- **Listings fixed:** 2241 linked to a book club (event 2812); now the hike's own page. 2267 has its time (11 AM - 2 PM), email RSVP and what to bring. Holiday weekend #5 scheduled Thu Dec 31, 4 PM (492923841).
- **Privacy:** sponsor terms removed from the public files at Alexandra's request; they now live only in the private sponsor workbook. Rule added to CLAUDE.md.

## 2026-12-29 (desktop): sponsor invoicing

- Invoicing tracker set up; see the sponsor folder in Dropbox. Next steps are in `open_items.md` item 22. Nothing private is recorded here (privacy rule in CLAUDE.md).

## 2026-12-31 to 2027-01-01 (desktop)

- **Marin sweep Dec 31 - Feb 1** processed (commits e23b3d5, 9fe27cb): 44 events (2438-2481) and all 30 record fixes. Skipped by Alexandra: Senior Stroll ("our demographic is young families"), JCC yoga Jan 24 and 29, Larkspur D&D (ages 12-18). Waiting: Swel Club "Pep" Talk address, San Rafael Lunar New Year hunt 2027.
- **Sources not fully read:** Enjoy Mill Valley (#9, human check) and the Learning Bus January schedule (#42, not posted).
- **Lark times:** its ticket calendar (`larktheater.net/agile/calendar/wp-lark-agiletix-global.min.html`) and its film page disagreed for Feb 7, 14 and 20; the ticket calendar was used. The dog film festival (2481) has no price yet.
- **Phone sync, Dec 31:** The Phoenix entry applied to open item 21 and the inbox emptied. **Full sync, Jan 1:** the phone had nothing waiting and no branch held unmerged work.
- **Overnight, Jan 1:** the daily update removed 14 ended events and switched 1416 and 1417 to Seasonal - Inactive, because their placeholder season ended Dec 31. That is normal: 1941 and 1942 are their January continuations, so never reactivate 1416/1417 alongside them.
- **Jan 1, approved by Alexandra:** 1941 and 1942 extended to Apr 6 and Apr 7 (the last dates on LibCal); The Artist's Way (2315) early-bird price removed.

## 2026-12-30 to 2026-12-31 (phone session)

- **Kitsch + Sync January partner listings** (d73a235, 46872d6): 2432 Sensory-Friendly Play Evening (Jan 11, "Price TBA"), 2433 and 2436 Pure Barre Pop-Up with babysitting (Jan 15 and 28, $20 with promo code PopUp, code approved by Alexandra for publishing), 2435 Littles Music with Laurynn (Jan 28). 2434 (Our Lady of Loretto Dine & Donate, Jan 21) set Inactive at her request.
- **First Day Hikes** (069aef6), checked against the State Parks events feed (ArcGIS layer `CSP_Events_v1.2_PublicGroupedList`, filter county LIKE '%Marin%'; it carries each event's status): China Camp sunrise hike 2241 moved to Sat Jan 2 (the Friends of China Camp page says RESCHEDULED); added 2437, First Day Hike on Angel Island (Jan 1, 10:45 AM, 10 AM Tiburon ferry). Mt Tam's New Year's Day hike and Olompali's were Cancelled, so neither was added.
- **Holiday weekend #5** re-decorated for New Year (confetti, fireworks, sparkles in place of bows and lights) and updated in Metricool (495119668); published Dec 31.
- **The Phoenix** (4a17704): the Featured card leads with "New year, new books" until Jan 16 (their square graphic, shown uncropped by extending its backgrounds to 3:2), The Artist's Way kept as an "Also coming up" offers box, "Reopens Wednesday, January 13" hours row, Mystic pop-up under Where. 2431 notes the Jan 13 reopening. Only the Phoenix block of `ads.json` was rewritten; the other sponsors' hand formatting is untouched (re-dumping the whole file with json.dump reformats every card).
- **Osher Marin JCC (Kaitlyn Norman):** she confirmed the free JymBabies session Jan 27 (2266), offered a sign-up form, a collab post, and asked for the logo. Alexandra decided she does not want a JCC form: families should sign up for the app instead. A reply-all was drafted in chat (not sent; the thread is not in the connected Gmail): newsletter mention, preschool parent emails, a permanent website link, a first class free for app members with a QR sign at the front desk, the collab post on both accounts around Jan 18-20, and a call about the Featured Partner card. Alexandra said "Wait for now": listing 2266 is unchanged, and no logo or QR was sent. Background: the app lists 15 JCC programmes for free, including three paid drop-in classes (JymBabies x2, MusicBabies).

## 2027-01-01 (desktop, second phone sync)

- Phone inbox applied (JCC reply on hold; Kitsch + Sync price question).
- **Mistake: 2438 (Olompali New Year's hike) was added from the Dec 31 sweep after State Parks had cancelled it on Dec 30.** It showed from the evening of Dec 31 until the afternoon of Jan 1, past its start time; now Inactive. The phone session had already found the cancellation but its notes had not been pushed. Before adding any State Parks event, check its `status` in the feed (`CSP_Events_v1.2_Public`, layer 0); the grouped list drops cancelled events.
- **Logos with the name (Jan 1):** `brand/oaa_logo_name_navy.png` / `_white.png` (shape beside the name, 1201 x 380) and `brand/oaa_logo_stacked_navy.png` / `_white.png` (shape above the name, 900 x 732), transparent PNGs in Playfair Display Bold; rendered in headless Chromium with Google Fonts because the font file could not be downloaded. The phone inbox asks the desktop to copy all four into `OAA marketing\QR code, logo, etc\`.
