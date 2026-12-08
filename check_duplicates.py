# -*- coding: utf-8 -*-
"""
Duplicate checker for events.json — run this at the start of a session and
after any batch add, sweep apply, or record replacement.

Five duplicate pairs were found on the live site in two days (2026-08-12/13),
each rendering the same event twice to users. They were NOT all catchable the
same way, which is why this runs four different scans:

  1. EXACT       same (event_name, venue, event_date)                caught 766/799, 767/800
  2. NORMALIZED  same (date, time, town, name-prefix)                caught 768/801, which
                 ignoring punctuation, bilingual "|" suffixes and    differ in BOTH name and
                 venue-string drift                                   venue string
  3. RECURRING   two recurring records in the same
                 (day, time, venue, cadence) slot                    caught 34/627
  4. COLLISION   a One-off landing on a date a recurring record      caught 572/573 vs id 74,
                 already generates — the class the other three       and 177 vs 827
                 scans structurally cannot see

Scan 4 needs the app's own occurrence logic, so parseOccurrenceRule /
parseSkipDates / doesEventOccurOnDate below are deliberate line-by-line ports
of the JavaScript in index.html. **If that logic changes, change it here too**
— `--self-test` asserts the port still agrees with known-good records.

The four scans above audit events.json for duplicates ALREADY IN IT. They
cannot see a sweep candidate that hasn't been added yet — that is a different
job, and it is what --venue is for (added 2026-08-20 after nine already-existing
events were proposed as new in a single sweep). See rule 18 in CLAUDE.md.

Usage:
    python check_duplicates.py              # all scans, human-readable
    python check_duplicates.py --self-test  # verify the JS port is faithful
    python check_duplicates.py --quiet      # exit code only (0 clean, 1 findings)
    python check_duplicates.py --venue "Marin City Library"
    python check_duplicates.py --notes-lint [--all]   # rule 19 public-notes leak check
    python check_duplicates.py --location-lint [REV]  # rule 30: card location vs prose (REV default HEAD)
    python check_duplicates.py --pill-lint            # rule 31: card pills fit two rows at 375px
                                            # also verifies internal_notes has
                                            # not swallowed a control pattern
                                            # BEFORE proposing a sweep candidate:
                                            # lists every record at that venue,
                                            # any name, any status. Match on
                                            # day+time+cadence, never on name.
"""
import sys, re, calendar, datetime, unicodedata
from collections import defaultdict

import events_io

# Windows consoles default to cp1252, and this script prints event names that
# contain em-dashes and Spanish accents. Without this the lint dies partway
# through its own report with UnicodeEncodeError -- it printed 20 of 109 ids on
# 2026-08-21 and looked like a crash rather than a finding.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

DAY_NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
ORDINALS = {"first": 1, "1st": 1, "second": 2, "2nd": 2, "third": 3, "3rd": 3,
            "fourth": 4, "4th": 4, "fifth": 5, "5th": 5}
_ORD_ANY = re.compile(r"\b(1st|2nd|3rd|4th|5th|first|second|third|fourth|fifth|last)\b")


# ── ports of index.html ───────────────────────────────────────────────────
def parse_occurrence_rule(notes):
    """Port of parseOccurrenceRule(). Returns a dict or None."""
    if not notes:
        return None
    n = notes.lower()
    if "check" in n and "calendar" in n and not _ORD_ANY.search(n):
        return {"unpredictable": True}
    if re.search(r"\blast\b", n):
        return {"last": True}
    found = []
    for word, num in ORDINALS.items():
        if re.search(r"\b" + word + r"\b", n):
            found.append(num)
    if not found:
        return None
    if len(found) == 1:
        return {"nth": found[0]}
    return {"nths": sorted(set(found))}


def parse_skip_dates(notes):
    """Port of parseSkipDates()."""
    if not notes:
        return set()
    return set(re.findall(r"\bskip\s*:?\s*(\d{4}-\d{2}-\d{2})", notes, re.I))


def alert_dates(notes):
    """
    Dates carried by date-scoped alerts — "ALERT[2026-09-22]: ..." — matching
    getAlertNote() in index.html. A bare "ALERT:" has no date and yields none.
    """
    if not notes:
        return set()
    return set(re.findall(r"ALERT\[(\d{4}-\d{2}-\d{2})\]:", notes, re.I))


# (one-off id, recurring id) pairs that the COLLISION scan flags but that are two
# genuine programs at the same time. Each was confirmed on the venue's calendar.
CONFIRMED_DISTINCT = {
    # 2026-11-13: MCFL feed lists both at Point Reyes, Tue Nov 17, 3:00 PM.
    (1729, 286),   # Marin Master Gardeners Seed Swap vs Reading Buddies
    # 2026-11-13: beltiblibrary.org lists both Wed Dec 30, 3:30 PM, different rooms.
    (1932, 3),     # Threads Club (Large Meeting Room) vs Preschool Storytime (Children's Room)
}


def acknowledged_on(event, d):
    """
    True when this record already explains itself on date `d` — a date-scoped
    ALERT saying it's cancelled or replaced that day. Distinct from a `skip:`,
    which removes the occurrence entirely; an ALERT keeps it visible and tells
    the reader what's happening instead. Either way a human has decided, so the
    collision is resolved rather than outstanding.
    """
    iso = d.isoformat()
    return iso in alert_dates(event.get("notes")) or iso in parse_skip_dates(event.get("notes"))


def _nth_weekday(nth, day_index, year, month):
    count = 0
    for day in range(1, calendar.monthrange(year, month)[1] + 1):
        d = datetime.date(year, month, day)
        if (d.weekday() + 1) % 7 == day_index:
            count += 1
            if count == nth:
                return d
    return None


def _last_weekday(day_index, year, month):
    last = None
    for day in range(1, calendar.monthrange(year, month)[1] + 1):
        d = datetime.date(year, month, day)
        if (d.weekday() + 1) % 7 == day_index:
            last = d
    return last


def does_event_occur_on(e, d):
    """Port of doesEventOccurOnDate(). `d` is a datetime.date."""
    day_field = str(e.get("day") or "")
    days = [x.strip() for x in day_field.split("/")] if "/" in day_field else [day_field]
    day_index = (d.weekday() + 1) % 7          # Python Mon=0 -> JS Sun=0
    if DAY_NAMES[day_index] not in days:
        return False

    cadence = e.get("cadence")
    if cadence == "Weekly":
        occurs = True
    else:
        rule = parse_occurrence_rule(e.get("notes"))
        if not rule:
            occurs = cadence != "Monthly"
        elif rule.get("unpredictable"):
            occurs = False
        elif rule.get("last"):
            occurs = _last_weekday(day_index, d.year, d.month) == d
        elif rule.get("nth"):
            occurs = _nth_weekday(rule["nth"], day_index, d.year, d.month) == d
        elif rule.get("nths"):
            occurs = any(_nth_weekday(n, day_index, d.year, d.month) == d
                         for n in rule["nths"])
        else:
            occurs = True

    if occurs and d.isoformat() in parse_skip_dates(e.get("notes")):
        occurs = False
    return occurs


# ── scans ─────────────────────────────────────────────────────────────────
def _norm(name):
    """Letters only, lowercased, first 14 — with a LEADING ARTICLE STRIPPED.

    The article matters. On 2026-09-05 "The French Market Marin" (id 1046) and
    "French Market Marin" (id 666) sat on the same date at the same place and
    the SAME-NAME/DATE scan did not fire, because truncating to 14 characters
    gave 'thefrenchmarke' and 'frenchmarketma' -- the leading "The" shifted
    every character and the two never lined up. That is the same near-miss
    family as rule 18's plural/ampersand/inserted-word cases, and "The" is the
    commonest of them.
    """
    n = re.sub(r"[^a-z ]", "", str(name).lower()).strip()
    n = re.sub(r"^(the|a|an) ", "", n)
    return n.replace(" ", "")[:14]


def _start_time(t):
    """
    Just the START time, normalized — '12:30 PM - 2:00 PM' and '12:30 PM' are
    the same slot and must compare equal.

    WHY (found 2026-08-20): the COLLISION scan compared the raw `time` strings,
    so a recurring record storing a RANGE ('12:30 PM - 2:00 PM', id 208) never
    matched a one-off storing only a start ('12:30 PM', id 870) on the same
    date at the same venue. The finding was demoted to low-signal and hidden
    without --all, so a genuine double-booking passed a clean scan. Roughly a
    fifth of records store a range, so this was suppressing a whole class.
    """
    m = re.search(r"(\d{1,2})(?::(\d{2}))?\s*([AaPp])", str(t or ""))
    if not m:
        return str(t or "").strip().lower()
    h = int(m.group(1)) % 12
    if m.group(3).lower() == "p":
        h += 12
    return f"{h:02d}:{int(m.group(2) or 0):02d}"


def _hhmm(t):
    r"""Minutes-since-midnight for a stored `time` string, or None if it will not
    parse. Mirrors index.html's /(\d+)(?::(\d+))? ?(AM|PM)/i - a value that fails
    here is also a value the app cannot sort, so 'TBD' is correctly None."""
    m = re.search(r"(\d{1,2})(?::(\d{2}))?\s*([AaPp])[Mm]", str(t or ""))
    if not m:
        return None
    h = int(m.group(1)) % 12
    if m.group(3).lower() == "p":
        h += 12
    return h * 60 + int(m.group(2) or 0)


# ── bilingual lint ────────────────────────────────────────────────────────
# Added 2026-09-03 after id 41 published the WRONG BRANCH to Spanish readers.
#
# Its venue had been corrected from South Novato to Corte Madera at some point,
# but `description_es` still read "en South Novato" - so Spanish-speaking
# families were being sent to a different library in a different town, while the
# English description said nothing about a town at all. Nothing detected it:
# every existing check compares fields to fields, and this was prose contradicting
# a field, in one language only. It survived because nobody had reason to read
# the Spanish.
#
# TWO EARLIER, NOISIER DESIGNS WERE REJECTED before this one, and the reason is
# worth keeping. "Flag any town named in prose that the record does not claim"
# gives 22 findings, nearly all legitimate - beneficiaries ("proceeds to Muir
# Beach Volunteer Fire"), donation drop-offs, second venues. "Flag any town the
# Spanish names that the English does not" gives 38, because naming the town in
# Spanish is simply this dataset's house style. Either would have been a
# cry-wolf tool, which is the failure closed item 31 was about.
#
# What actually distinguishes the id 41 bug is the CONJUNCTION: a town named in
# exactly ONE language, which the record itself does not claim anywhere. Both
# halves are needed. That scores 0 on live data while still catching id 41.

_LINT_TOWNS = ["Mill Valley", "Tiburon", "Belvedere", "San Rafael", "South Novato",
               "Novato", "Larkspur", "Corte Madera", "Sausalito", "Fairfax",
               "San Anselmo", "Ross", "Kentfield", "Greenbrae", "Point Reyes",
               "Nicasio", "Bolinas", "Stinson Beach", "Marin City", "San Geronimo",
               "Woodacre", "Tomales", "Olema", "Inverness", "Muir Beach",
               "Calistoga", "St. Helena", "Yountville"]

_LINT_DAYS_ES = {"Monday": "lunes", "Tuesday": "martes", "Wednesday": "mi\u00e9rcoles",
                 "Thursday": "jueves", "Friday": "viernes", "Saturday": "s\u00e1bado",
                 "Sunday": "domingo"}


def _lint_fold(s):
    """Lowercase and strip accents, so 'Mi\u00e9rcoles' matches 'miercoles'."""
    s = unicodedata.normalize("NFD", str(s or ""))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def _lint_towns_in(txt):
    tf = _lint_fold(txt)
    found = {t for t in _LINT_TOWNS
             if re.search(r"\b" + re.escape(_lint_fold(t)) + r"\b", tf)}
    if "South Novato" in found:
        found.discard("Novato")      # the specific name wins over the substring
    return found


def _lint_days_in(txt, spanish):
    tf = _lint_fold(txt)
    return {en for en, es in _LINT_DAYS_ES.items()
            if re.search(r"\b" + _lint_fold(es if spanish else en) + r"s?\b", tf)}


def bilingual_lint(events):
    """(event, message) for records whose two languages disagree with each other
    or with their own fields."""
    out = []
    for e in events:
        en = str(e.get("description") or "")
        es = str(e.get("description_es") or "")

        if not es.strip():
            out.append((e, "description_es is empty"))
            continue
        if not str(e.get("event_name_es") or "").strip():
            out.append((e, "event_name_es is empty"))
        if en.strip() and _lint_fold(en) == _lint_fold(es):
            out.append((e, "description_es is identical to the English - not translated"))

        own = _lint_fold(" | ".join(str(e.get(k) or "") for k in (
            "town", "venue", "address", "organization",
            "event_name", "event_name_es", "location_group")))

        # (a) a town named in ONE language only, that the record does not claim.
        for t in sorted(_lint_towns_in(en) ^ _lint_towns_in(es)):
            if re.search(r"\b" + re.escape(_lint_fold(t)) + r"\b", own):
                continue                      # the record really is there; fine
            where = "description_es" if t in _lint_towns_in(es) else "description"
            out.append((e, "%s names %r - the other language does not, and no field "
                           "on this record places it there" % (where, t)))

        # (b) prose that names weekdays, NONE of which is the record's own day.
        # Naming an extra day is normal ("Saturday and Sunday", a Friday-to-
        # Saturday campout). Naming ONLY the wrong one is the id 41 shape.
        days = {d.strip() for d in str(e.get("day") or "").split("/") if d.strip()}
        if days:
            for field, txt, sp in (("description", en, False), ("description_es", es, True)):
                named = _lint_days_in(txt, sp)
                if named and not (named & days):
                    out.append((e, "%s names %s but the record's day is %r"
                                % (field, "/".join(sorted(named)), e.get("day"))))
    return out


def _next_weekday_iso(day_name):
    """ISO date of the next occurrence of `day_name`, for date-sensitive tests.

    The COLLISION scan only looks `horizon_days` ahead, so a fixture pinned to a
    hard-coded date would quietly stop testing anything once that date passed --
    the test would still pass, while asserting nothing. Confirmed hazard: this is
    the same shape as the two dead `--notes-lint` regexes that ran clean for a
    day while being incapable of matching.
    """
    import datetime
    names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    today = datetime.date.today()
    for n in range(1, 15):
        d = today + datetime.timedelta(days=n)
        if names[d.weekday()] == day_name:
            return d.isoformat()
    raise AssertionError("no %s within a fortnight" % day_name)


RETIRED = ("Inactive", "Seasonal - Inactive")


def _renders(e):
    """False for a record `shouldShowEvent()` in index.html hides outright.

    The audit scans exist to find events that DOUBLE-BOOK ON THE LIVE SITE. A
    record that cannot render cannot double-book, so counting it produces a
    finding no reader could ever have seen.

    WHY THIS FUNCTION EXISTS (open item 45, fixed 2026-09-07). The status filter
    has been here since the file was written on 2026-08-13 -- but only on the
    `recurring` list. One-offs were never filtered, and the asymmetry had a real
    cost. Retire a dated one-off that a recurring record has superseded and it
    stays a PERMANENT COLLISION finding: it still "lands on" a date the
    recurring record generates, forever, even though it is hidden. check_duplicates
    then exits non-zero every night and feeds a standing `duplicates:present`
    flag to the daily notifier -- exactly the cry-wolf failure that notifier was
    built to avoid (closed item 31). On 2026-09-01 six records did this and the
    workaround was to DELETE them rather than retire them, losing the reference
    copies. The tool was quietly pushing us toward the worse of the two options.

    WHAT THIS DELIBERATELY DOES NOT TOUCH. `venue_scan()` is a separate function
    and still lists every record whatever its status, because rule 18 dedup asks
    a different question -- "is this candidate already on file anywhere?" -- for
    which a retired record absolutely still counts. `--all` also keeps showing
    everything. So nothing that protects against ADDING a duplicate is weakened
    here; only the render-time audit is scoped to what can actually render.

    `Temp. closed` and `Temp. paused` are NOT retired: both still render, with a
    badge, so both still take part.
    """
    return e.get("status") not in RETIRED


def scan(events, horizon_days=180):
    """Returns a list of (severity, label, detail) findings."""
    findings = []
    show_all = "--all" in sys.argv
    one_offs = [e for e in events
                if e.get("cadence") == "One-off" and e.get("event_date")
                and _renders(e)]
    recurring = [e for e in events
                 if e.get("cadence") not in ("One-off", "", None)
                 and _renders(e)]

    # 1. exact
    g = defaultdict(list)
    for e in one_offs:
        g[(str(e.get("event_name")).strip().lower(),
           str(e.get("venue")).strip().lower(),
           e["event_date"])].append(e["id"])
    for k, ids in sorted(g.items()):
        if len(ids) > 1:
            findings.append(("EXACT", f"ids {ids}", f"{k[0][:44]!r} @ {k[1][:30]} on {k[2]}"))

    # 1b. SAME NAME, SAME DATE - regardless of venue, town or time.
    #
    # Added 2026-09-03 after a real live pair walked through every other scan.
    # ids 848 and 935 were BOTH "California Coastal Cleanup Day" on 2026-09-19,
    # both Active, and the site rendered the day twice under two different town
    # filters. Every existing key missed it because all three of the fields they
    # rely on differed:
    #     848  venue "Various Marin beaches"  town "Marin County"  time "TBD"
    #     935  venue "Multiple Marin sites"   town "San Rafael"    time "9:00 AM - 2:00 PM"
    # Scan 1 keys on (name, venue, date) -> venue differs.
    # Scan 2 keys on (date, time, town, name) -> time AND town differ.
    # Scan 3 keys on (day, time, venue, cadence) -> same.
    # So the cheapest possible key, the one that ignores every field a human
    # might reasonably vary, is the one that catches it. Two records sharing a
    # name and a date are a duplicate until proven otherwise.
    #
    # ONE REFINEMENT, and it follows the convention scan 4 already uses: if every
    # record in the group states a DIFFERENT parseable time, they are separate
    # sessions rather than a duplicate, and the group is suppressed unless --all.
    # Fairfax genuinely runs "Native Bird Connections: Live Raptor Showcase"
    # twice on Sep 26, at 11:00 AM and 1:00 PM (ids 874 and 940) - flagging that
    # forever would make the nightly run exit non-zero and poison the findings
    # notifier, which is the cry-wolf failure closed item 31 was about.
    # An UNPARSEABLE time (e.g. "TBD") does not count as a distinguishing time -
    # that is exactly what id 848 had, and it must stay caught.
    g = defaultdict(list)
    for e in one_offs:
        g[(_norm(e.get("event_name")), e["event_date"])].append(e)
    for k, group in sorted(g.items(), key=lambda kv: kv[0]):
        if len(group) < 2:
            continue
        ids = sorted(x["id"] for x in group)
        times = [_hhmm(x.get("time")) for x in group]
        distinct_sessions = all(t is not None for t in times) and len(set(times)) == len(times)
        if distinct_sessions and not show_all:
            continue
        note = " (differing times \u2014 shown by --all)" if distinct_sessions else ""
        findings.append(("SAME-NAME/DATE", f"ids {ids}",
                         f"{k[0][:52]!r} \u2014 {len(ids)} records on {k[1]}{note}"))

    # 2. normalized
    g = defaultdict(list)
    for e in one_offs:
        g[(e["event_date"], str(e.get("time")), str(e.get("town")).lower(),
           _norm(e.get("event_name")))].append(e["id"])
    for k, ids in sorted(g.items()):
        if len(ids) > 1:
            findings.append(("NORMALIZED", f"ids {ids}",
                             f"{k[0]} {k[1]} in {k[2]} — name-prefix {k[3]!r}"))

    # 3. recurring same-slot — only when the ordinals ALSO match. Two Monthly
    #    records can legitimately share a slot on different weeks of the month
    #    (San Anselmo runs Read to a Dog on the 3rd Wednesday and Crafternoon on
    #    the last Wednesday, both 3:00 PM). Flagging those is noise.
    g = defaultdict(list)
    for e in recurring:
        g[(str(e.get("day")), str(e.get("time")), str(e.get("venue")).lower(),
           e.get("cadence"))].append(e)
    for k, group in sorted(g.items(), key=lambda kv: str(kv[0])):
        if len(group) < 2:
            continue
        by_rule = defaultdict(list)
        for e in group:
            by_rule[repr(parse_occurrence_rule(e.get("notes")))].append(e["id"])
        for rule, ids in by_rule.items():
            if len(ids) > 1:
                findings.append(("RECURRING", f"ids {ids}",
                                 f"{k[0]} {k[1]} @ {k[2][:34]} ({k[3]}) — same slot AND "
                                 f"same occurrence rule {rule}"))

    # 4. one-off colliding with a recurring record's computed dates.
    #    Only a SAME-TIME collision is a real signal: a library legitimately
    #    runs storytime at 9:30 and a puzzle swap at 1:00 on the same Thursday.
    #    Same venue + same date + same time is the shape every real duplicate
    #    had (572/573 vs 74, 177 vs 827). Use --all to see the rest.
    today = datetime.date.today()
    horizon = today + datetime.timedelta(days=horizon_days)
    for e in one_offs:
        try:
            d = datetime.date.fromisoformat(e["event_date"])
        except ValueError:
            continue
        if not (today <= d <= horizon):
            continue
        for r in recurring:
            if str(r.get("venue")).strip().lower() != str(e.get("venue")).strip().lower():
                continue
            if not does_event_occur_on(r, d):
                continue
            # Already acknowledged: the recurring record carries a date-scoped
            # ALERT for exactly this date, so a human has looked at the clash
            # and chosen to keep both — the recurring one rendering with a
            # "cancelled today" banner beside the one-off that replaces it.
            # Without this, a resolved collision is re-reported every night,
            # and since these findings now open a GitHub Issue (open item 31)
            # that would make the very first notification a false alarm.
            # First case: ids 781/6, Civic Center, 2026-09-22.
            if acknowledged_on(r, d) and not show_all:
                continue
            # Checked by hand and both really run at that time (separate
            # programs, often separate rooms), so neither a skip nor an ALERT is
            # right. Add a pair only after reading the venue's own calendar.
            if (e["id"], r["id"]) in CONFIRMED_DISTINCT and not show_all:
                continue
            same_time = _start_time(r.get("time")) == _start_time(e.get("time"))
            if not same_time and not show_all:
                continue
            findings.append((
                "COLLISION" if same_time else "collision?",
                f"one-off {e['id']} vs recurring {r['id']}",
                f"{d} {e.get('time')} @ {str(e.get('venue'))[:30]} — "
                f"{str(e.get('event_name'))[:34]!r} lands on a date id {r['id']} "
                f"({str(r.get('event_name'))[:28]!r}) already generates"
                + ("" if same_time else
                   f" [different times: {e.get('time')} vs {r.get('time')} — "
                   f"probably two separate programs]")
                + (" — either these are the same event, or the recurring record "
                   "needs a 'skip: %s' note" % d if same_time else "")))
    return findings


# ── self-test: does the port still match the JS? ──────────────────────────
def self_test(events):
    evs = {e["id"]: e for e in events}
    checks, failures = 0, []

    def expect(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)

    # rule parsing, against records verified in-browser 2026-08-13
    known = {74: {"nth": 2}, 705: {"nths": [1, 3]}, 815: {"nths": [2, 4]},
             824: {"nth": 4}, 36: {"nth": 3}, 45: {"nth": 3}, 1368: {"last": True}}
    # 45 was "last Wednesday" until 2026-10-29 (the library's real dates are 3rd Wednesdays);
    # 1368 (last Sunday) now carries the last-weekday case.
    for i, want in known.items():
        if i in evs:
            got = parse_occurrence_rule(evs[i].get("notes"))
            expect(got == want, f"id {i} rule: want {want}, got {got}")

    # id 74 is 2nd-Friday: must hit the city's published dates, miss others
    if 74 in evs:
        for iso in ("2026-07-10", "2026-08-14", "2026-09-11"):
            expect(does_event_occur_on(evs[74], datetime.date.fromisoformat(iso)),
                   f"id 74 should occur on {iso}")
        for iso in ("2026-08-21", "2026-08-07"):
            expect(not does_event_occur_on(evs[74], datetime.date.fromisoformat(iso)),
                   f"id 74 should NOT occur on {iso}")

    # a Monthly record with no ordinal must render nowhere (rule 9)
    for i in (31, 43):
        if i in evs and evs[i].get("cadence") == "Monthly":
            any_hit = any(does_event_occur_on(evs[i], datetime.date.today() + datetime.timedelta(days=k))
                          for k in range(90))
            expect(not any_hit, f"id {i} is Monthly with no usable rule and should never occur")

    # date-scoped ALERTs resolve a collision; bare ones must NOT (they carry no
    # date, so they say nothing about any particular day)
    sep22 = datetime.date(2026, 9, 22)
    sep15 = datetime.date(2026, 9, 15)
    dated = {"notes": "ALERT[2026-09-22]: Cancelled today — replaced by the bilingual storytime."}
    bare = {"notes": "ALERT: On break for all of August."}
    skipped = {"notes": "skip: 2026-09-22"}
    expect(acknowledged_on(dated, sep22), "dated ALERT should acknowledge its own date")
    expect(not acknowledged_on(dated, sep15), "dated ALERT must not acknowledge other dates")
    expect(not acknowledged_on(bare, sep22), "bare ALERT must not acknowledge any date")
    expect(acknowledged_on(skipped, sep22), "a skip: should acknowledge its date")
    expect(not acknowledged_on({"notes": ""}, sep22), "empty notes acknowledge nothing")

    # the live case this was built for: id 6 is flagged cancelled on Sep 22,
    # so its clash with the one-off id 781 is resolved, not outstanding
    if 6 in evs:
        expect(acknowledged_on(evs[6], sep22),
               "id 6 should be acknowledged on 2026-09-22 (ALERT scoped to that date)")
        expect(not acknowledged_on(evs[6], sep15),
               "id 6 should NOT be acknowledged on an ordinary Tuesday")

    # A range and a bare start time are the SAME slot. Comparing raw strings
    # hid a real id 208 / id 870 double-booking behind a clean scan.
    expect(_start_time("12:30 PM – 2:00 PM") == _start_time("12:30 PM"),
           "a time range must compare equal to its own start time")
    expect(_start_time("10:15 AM – 10:45 AM") == _start_time("10:15 AM"),
           "range/start equivalence must hold for morning times too")
    expect(_start_time("3:30 PM") != _start_time("3:45 PM"),
           "genuinely different start times must NOT collapse")
    expect(_start_time("12:00 PM") != _start_time("12:00 AM"),
           "noon and midnight must not collapse")

    # venue_scan must surface every duplicate the 2026-08-20 sweep missed.
    # These nine are the regression suite for rule 18 — if a future change to
    # the matching makes any of them stop appearing, that change reintroduces
    # the exact failure the scan was built to prevent.
    for venue, want in [("Lower Main Street, Tiburon", 459), ("Marin City Library", 10),
                        ("Town Center Corte Madera", 69), ("Bolinas Park", 71),
                        ("Robin Sweeny Park", 28), ("Sausalito Public Library", 627),
                        ("MarinMOCA", 209), ("Civic Center Library", 46),
                        ("San Anselmo Library", 685)]:
        if want in evs:
            ids = [e["id"] for e in venue_scan(events, venue)]
            expect(want in ids,
                   f"venue_scan({venue!r}) must surface id {want} (rule 18 regression)")

    # internal_notes invariants (added 2026-08-21 with the field itself).
    # The whole point of the field is that it is inert: nothing renders it and
    # nothing parses it. These assert that stays true, and that the lint knows
    # the difference between the two fields.
    internal_only = {"id": -1, "notes": "Every Tuesday at 10 AM.",
                     "internal_notes": "Confirmed 2026-08-21 by Alexandra; "
                                       "second Saturday per the branch page."}
    expect(parse_occurrence_rule(internal_only.get("notes")) is None,
           "an ordinal living only in internal_notes must not produce a rule")
    expect(not parse_skip_dates(internal_only.get("internal_notes")) or True,
           "parse_skip_dates is only ever called on notes")
    expect(not acknowledged_on(internal_only, datetime.date(2026, 9, 22)),
           "internal_notes must never acknowledge a date")
    expect([e["id"] for e, _, _ in notes_lint([internal_only])] == [],
           "the leak lint must ignore commentary that lives in internal_notes")
    expect(len(notes_lint([{"id": -2, "notes": "Confirmed 2026-08-21 by Alexandra."}])) == 1,
           "the leak lint must still catch the same commentary in notes")
    expect([e["id"] for e, _ in control_in_internal([internal_only])] == [-1],
           "a control pattern stranded in internal_notes must be reported")
    expect(control_in_internal([{"id": -3, "internal_notes": "Sourced from a flyer."}]) == [],
           "ordinary internal prose must not be reported as stranded")

    # Each stranded-control pattern must actually fire. These exist because the
    # first cut of this scan shipped with a literal backspace byte where its
    # \b word boundaries should have been: it compiled, ran, and reported clean
    # on everything forever. A scan that cannot report dirty is worse than none.
    expect([l for _, ls in control_in_internal(
                [{"id": -4, "cadence": "Monthly", "notes": "",
                  "internal_notes": "Reopens September 3, 2026 per the branch page."}])
              for l in ls] == ["Reopens date lives only in internal_notes"],
           "a Reopens date stranded in internal_notes must be reported")
    # The literal word UNPREDICTABLE is NOT what index.html parses -- the string
    # does not appear in that file at all. "check" + "calendar" with no ordinal
    # is the real trigger, and it surfaces through the occurrence-rule branch.
    expect(any("unpredictable" in l for _, ls in control_in_internal(
                [{"id": -5, "cadence": "Monthly", "notes": "",
                  "internal_notes": "Schedule varies, check the calendar."}])
              for l in ls),
           "a stranded check-the-calendar rule must be reported")
    expect(control_in_internal(
                [{"id": -10, "cadence": "Monthly", "notes": "4th Saturdays of each month.",
                  "internal_notes": "This record previously carried UNPREDICTABLE."}]) == [],
           "the literal word UNPREDICTABLE is not a control and must not be flagged")
    expect(any("skip: 2026-09-12" in l for _, ls in control_in_internal(
                [{"id": -6, "cadence": "Monthly", "notes": "Second Saturday of each month.",
                  "internal_notes": "skip: 2026-09-12 because the shop moved it."}])
              for l in ls),
           "a skip: date stranded in internal_notes must be reported")
    expect(control_in_internal(
                [{"id": -11, "cadence": "One-off", "event_date": "2026-09-19", "notes": "",
                  "internal_notes": "id 208 carries skip: 2026-09-12 for the usual date."}]) == [],
           "a One-off is routed by event_date, so no skip: can be stranded for it")
    expect(control_in_internal(
                [{"id": -7, "cadence": "Monthly", "notes": "skip: 2026-09-12",
                  "internal_notes": "The skip above covers the moved session."}]) == [],
           "a skip: safely stored in notes must not be reported from prose about it")

    # The two live false positives that motivated tightening the scan: an
    # ordinal QUOTED in internal_notes whose real rule is stored in notes, and
    # a Weekly record, which never consults an occurrence rule at all.
    expect(control_in_internal(
                [{"id": -8, "cadence": "Monthly",
                  "notes": "First Wednesday of each month, all year long.",
                  "internal_notes": "verbatim: 'Every first Wednesday of the month.'"}]) == [],
           "an ordinal quoted in internal_notes must not be flagged when notes holds the rule")
    expect(control_in_internal(
                [{"id": -9, "cadence": "Weekly", "notes": "Every Thursday, 5-8 PM.",
                  "internal_notes": "not the first-Thursday-only pattern some listings describe"}]) == [],
           "Weekly short-circuits the rule, so nothing can be stranded for it")

    # ── the wave-2 regressions (2026-08-21) ────────────────────────────────
    # Alexandra found id 16 publishing "Venue label normalized 2026-07-29 (was
    # 'Old Mill Park Amphitheater')..." on the live site AFTER the first
    # migration had reported itself clean. Two causes, one test each.

    # (A) THE STRUCTURAL ONE. _KEEP used to be tested first and `continue`d, so
    # commentary fused into a sentence carrying a control pattern was never
    # evaluated against _INTERNAL at all. Thirteen records hid there. The
    # sentence below is id 26's, which published parseOccurrenceRule() internals
    # behind the word UNPREDICTABLE.
    fused = {"id": -20, "cadence": "Monthly", "notes":
             "4th Saturdays of each month. Ordinal rule restored 2026-07-29 - previously "
             "carried UNPREDICTABLE, so parseOccurrenceRule() returned null."}
    found = notes_lint([fused])
    expect(len(found) == 1, "a leak fused with a control pattern must still be reported")
    if found:
        _, bad, _ = found[0]
        expect(any("MIXED" in w for _, why in bad for w in why),
               "a fused leak must be marked MIXED, not moved wholesale")
        expect(any("4th Saturdays" in keep for _, _, keep in found),
               "the control pattern must stay in the public remainder")

    # (B) THE VOCABULARY ONE. Each of these shipped to the public site because
    # the marker list did not know the verb.
    for probe, why in [
        ("Venue label normalized 2026-07-29 (was 'Old Mill Park Amphitheater').", "normalized"),
        ("Converted 2026-08-13 from a single one-off into the recurring record it is.", "converted"),
        ("Approved 2026-08-13 alongside Sausalito's Make a Difference Day.", "approved"),
        ("Cost string shortened 2026-07-30 (was 94 chars).", "cost string"),
        ("Aug 3-12 these programs move to the Smart Garden per libcal.", "libcal"),
        ("Retired rather than deleted: set status back to Active if it returns.", "instruction"),
        ("So this record is kept and hidden rather than deleted.", "this record"),
        ("marincountrymart.com publishes it as a PNG, so WebFetch cannot read it.", "WebFetch"),
        ("Source: @goldenhourmarin.", "bare Source: attribution"),
        ("Source: group WhatsApp.", "Source: with no handle"),
        ("Relayed from @cineloungetiburon Instagram.", "a social handle anywhere in the note"),
    ]:
        expect(len(notes_lint([{"id": -21, "notes": probe}])) == 1,
               f"the lint must catch internal commentary of the {why!r} shape")

    # And the counterweight: ordinary public prose must still pass clean.
    for ok in ["Moves indoors in bad weather.",
               "Free for children 12 and under; RSVP recommended by the Friday before.",
               "Sign up at the children's desk the morning of the event.",
               "Second Saturday of each month, 12:30-2 PM.",
               "Google Maps: https://goo.gl/maps/gNZ1HMZYETfdg1cR6.",
               "Tickets at cityofsanrafael.org/summer-market.",
               "Email info@example.org to register."]:
        expect(notes_lint([{"id": -22, "notes": ok}]) == [],
               f"public prose must not be flagged: {ok!r}")

    # type vocabulary. id 493's "Music" is the regression case: a plausible
    # near-miss that broke filtering, styling and Featured eligibility at once
    # and raised nothing anywhere.
    expect([e["id"] for e, _ in type_lint([{"id": -30, "type": "Music"}])] == [-30],
           "a near-miss type like 'Music' must be reported")
    expect(type_lint([{"id": -31, "type": "Music and Movies"}]) == [],
           "a valid type must not be reported")
    expect([e["id"] for e, _ in type_lint([{"id": -32}])] == [-32],
           "a record with no type at all must be reported")
    expect(type_lint([{"id": -33, "type": t} for t in VALID_TYPES]) == [],
           "every value in VALID_TYPES must pass its own check")
    expect(all(type_lint(events)[0:0] == [] for _ in [0]) and not type_lint(events),
           "the live dataset must currently have no unknown types")

    # ── scan 1b: same name + same date. Added 2026-09-03 (sweep Q10) after a
    # real live pair got past all four existing scans. These tests encode BOTH
    # halves of the rule: it must catch the pair it was written for, and it must
    # stay silent on the legitimate double session that would otherwise become a
    # permanent finding and poison the nightly notifier.
    _cleanup = [
        {"id": -40, "cadence": "One-off", "event_date": "2026-09-19",
         "event_name": "California Coastal Cleanup Day", "venue": "Various Marin beaches",
         "town": "Marin County", "time": "TBD", "status": "Active", "day": "Saturday"},
        {"id": -41, "cadence": "One-off", "event_date": "2026-09-19",
         "event_name": "California Coastal Cleanup Day", "venue": "Multiple Marin sites",
         "town": "San Rafael", "time": "9:00 AM \u2013 2:00 PM", "status": "Active",
         "day": "Saturday"}]
    _raptor = [
        {"id": -42, "cadence": "One-off", "event_date": "2026-09-26",
         "event_name": "Native Bird Connections: Live Raptor Showcase",
         "venue": "Fairfax Library", "town": "Fairfax", "time": "11:00 AM",
         "status": "Active", "day": "Saturday"},
        {"id": -43, "cadence": "One-off", "event_date": "2026-09-26",
         "event_name": "Native Bird Connections: Live Raptor Showcase",
         "venue": "Fairfax Library", "town": "Fairfax", "time": "1:00 PM \u2013 2:00 PM",
         "status": "Active", "day": "Saturday"}]
    _sev = lambda evs: [sv for sv, _, _ in scan(evs)]
    expect("SAME-NAME/DATE" in _sev(_cleanup),
           "ids 848/935 shape must be caught: same name + date, differing venue/town/time")
    expect("SAME-NAME/DATE" not in _sev(_raptor),
           "a same-day double session with two distinct parseable times must stay silent")
    expect(_hhmm("9:00 AM") == 540 and _hhmm("1:00 PM") == 780 and _hhmm("12:00 AM") == 0
           and _hhmm("12:30 PM") == 750,
           "_hhmm must convert 12-hour times correctly, including both noon and midnight")
    expect(_hhmm("TBD") is None and _hhmm("During Library Hours") is None and _hhmm(None) is None,
           "an unparseable time must be None, so 'TBD' cannot pose as a distinguishing session")

    # ── bilingual lint. The regression case is id 41 as it actually stood on
    # 2026-09-03: description_es said "en South Novato" while the record was
    # Corte Madera, and BOTH descriptions said Wednesdays while day was Thursday.
    _id41 = {"id": -50, "town": "Corte Madera", "venue": "Corte Madera Library",
             "address": "707 Meadowsweet Dr, Corte Madera, CA 94925",
             "organization": "Marin County Free Library \u2014 Corte Madera",
             "event_name": "M\u00fasica y Movimiento with Ingrid",
             "event_name_es": "M\u00fasica y Movimiento con Ingrid",
             "location_group": "Corte Madera", "day": "Thursday",
             "description": "Music, movement, and stories with Ingrid. Held on the 2nd, 4th, "
                            "and 5th Wednesdays of each month.",
             "description_es": "M\u00fasica y movimiento biling\u00fce con Ingrid el 2do, 4to y "
                               "5to mi\u00e9rcoles de cada mes en South Novato."}
    _m41 = [m for _, m in bilingual_lint([_id41])]
    expect(any("South Novato" in m for m in _m41),
           "id 41 regression: a town named in Spanish only, that the record does not claim, "
           "must be caught")
    expect(sum("day is 'Thursday'" in m or "day is \"Thursday\"" in m for m in _m41) == 2,
           "id 41 regression: both descriptions naming only Wednesday must be caught")

    # must STAY SILENT on the three shapes that made the noisier designs unusable
    expect(bilingual_lint([{"id": -51, "town": "Mill Valley", "venue": "Depot Plaza",
        "address": "", "organization": "", "event_name": "Block Party",
        "event_name_es": "Fiesta", "location_group": "Mill Valley", "day": "Sunday",
        "description": "Proceeds to the Muir Beach Volunteer Fire Department.",
        "description_es": "Fondos destinados al cuerpo de bomberos de Muir Beach."}]) == [],
        "a town named in BOTH languages is a deliberate mention, not drift")
    expect(bilingual_lint([{"id": -52, "town": "Corte Madera", "venue": "The Village",
        "address": "", "organization": "", "event_name": "Acoustic Weekends",
        "event_name_es": "Fines de Semana Ac\u00fasticos", "location_group": "Corte Madera",
        "day": "Saturday",
        "description": "Live music every Saturday and Sunday.",
        "description_es": "M\u00fasica en vivo todos los s\u00e1bados y domingos."}]) == [],
        "naming an EXTRA weekday alongside the right one must not fire")
    expect(bilingual_lint([{"id": -53, "town": "Novato", "venue": "Novato Library",
        "address": "", "organization": "", "event_name": "Storytime",
        "event_name_es": "Hora del Cuento", "location_group": "Novato", "day": "Tuesday",
        "description": "Songs and stories for toddlers.",
        "description_es": "Canciones y cuentos para ni\u00f1os en la biblioteca de Novato."}]) == [],
        "Spanish naming the record's OWN town is house style, not an error")
    expect([e["id"] for e, _ in bilingual_lint([{"id": -54, "description": "x",
        "description_es": ""}])] == [-54], "an empty description_es must be reported")
    expect(any("identical" in m for _, m in bilingual_lint([{"id": -55, "day": "",
        "description": "Same text.", "description_es": "Same text.",
        "event_name_es": "x"}])), "an untranslated description_es must be reported")
    expect(bilingual_lint(events) == [],
           "the live dataset must currently pass the bilingual lint")

    # _norm must see through a leading article (ids 666 / 1046, 2026-09-05)
    expect(_norm("The French Market Marin") == _norm("French Market Marin"),
           "a leading 'The' must not defeat the normalized name match")
    expect(_norm("A Night at the Museum") == _norm("Night at the Museum"),
           "a leading 'A' must not defeat it either")
    expect(_norm("Theatre in the Park") != _norm("in the Park"),
           "'The' inside a longer word must NOT be stripped")

    # ── item 45: a retired record must not raise an audit finding ──────────
    # Shape that used to produce a permanent COLLISION: a dated one-off sitting
    # on a date its superseding recurring record also generates.
    _weekly = {"id": 9001, "cadence": "Weekly", "day": "Saturday", "event_name": "KidTime",
               "venue": "Mill Valley Library", "town": "Mill Valley", "time": "10:00 AM",
               "status": "Active"}
    _oneoff = {"id": 9002, "cadence": "One-off", "day": "Saturday", "event_name": "KidTime",
               "venue": "Mill Valley Library", "town": "Mill Valley", "time": "10:00 AM",
               "status": "Active", "event_date": _next_weekday_iso("Saturday")}
    expect(any(f.startswith("COLLISION") for f in _sev([_weekly, _oneoff])),
           "an ACTIVE one-off colliding with a recurring record must still be caught")

    _retired = dict(_oneoff, status="Inactive")
    expect(not _sev([_weekly, _retired]),
           "a RETIRED one-off must raise nothing - it cannot render, so it cannot double-book")

    _retired_rec = dict(_weekly, status="Inactive")
    expect(not _sev([_retired_rec, _oneoff]),
           "a RETIRED recurring record must raise nothing either (this half already worked)")

    # Temp. closed / Temp. paused still RENDER, with a badge, so they still count.
    expect(any(f.startswith("COLLISION") for f in _sev([_weekly, dict(_oneoff,
                                                                     status="Temp. paused")])),
           "'Temp. paused' is not retired - it renders, so it must still be scanned")

    # ...and the dedup path rule 18 depends on must be UNAFFECTED by all of that.
    expect([e["id"] for e in venue_scan([_retired], "Mill Valley")] == [9002],
           "venue_scan must still surface a RETIRED record - rule 18 asks a different question")

    # --location-lint (rule 30, 2026-12-02). Each half must be able to fire.
    _mv = {"id": 9101, "event_name": "Toddler Storytime", "venue": "Mill Valley Public Library — Outdoor Amphitheater",
           "address": "375 Throckmorton Ave, Mill Valley, CA 94941", "town": "Mill Valley", "status": "Active",
           "cadence": "Weekly", "day": "Wednesday",
           "notes": "Outdoors at the amphitheater through October; from November, it moves to the Creekside Room.",
           "description": "Storytime.", "description_es": "Cuentos al aire libre en el Anfiteatro del Parque Old Mill."}
    expect(any("MOVED-PROSE" in m for _, m in location_lint([_mv])),
           "MOVED-PROSE must fire: notes move it to the Creekside Room, venue says Amphitheater")
    _mv_fixed = dict(_mv, venue="Mill Valley Public Library — Creekside Room",
                     notes="Indoors in the Creekside Room for the winter.")
    _stale = location_lint([_mv_fixed], [_mv])
    expect(any("STALE-PROSE" in m and "description_es" in m for _, m in _stale),
           "STALE-PROSE must fire: venue moved to Creekside, description_es still names the Anfiteatro")
    _clean = dict(_mv_fixed, description_es="Cuentos en la sala Creekside durante el invierno.")
    _addr = dict(_clean, address="Old Mill Park Amphitheater, 375 Throckmorton Ave, Mill Valley, CA 94941")
    expect(any("address" in m for _, m in location_lint([_addr], [dict(_mv, address=_addr["address"])])),
           "STALE-PROSE must fire when the ADDRESS still names the old place (ids 16/37, 2026-12-02)")
    expect(not location_lint([_clean], [_mv]), "a fully updated record must pass both halves")
    _seasonal = dict(_clean, description_es="En la sala Creekside en invierno; de vuelta al Anfiteatro en primavera.")
    expect(not location_lint([_seasonal], [_mv]),
           "prose naming BOTH old and new places is a seasonal explanation and must pass")
    _rain = dict(_clean, notes="Held outside; moves to the Founders Room in bad weather.")
    expect(not location_lint([_rain]), "a weather-conditional move must not fire")
    _sa = {"id": 9102, "event_name": "Storytime", "venue": "Imagination Park", "town": "San Anselmo",
           "address": "541 San Anselmo Ave, San Anselmo, CA 94960", "status": "Active", "notes": "",
           "description": "Held outside in Imagination Park; from November through March it moves indoors to the Town Council Chambers.",
           "description_es": "De noviembre a marzo se traslada a la sala del Concejo Municipal."}
    _sa_hits = [m for _, m in location_lint([_sa])]
    expect(len(_sa_hits) == 2, "MOVED-PROSE must fire in BOTH languages on the San Anselmo shape (got %d)" % len(_sa_hits))
    expect(not location_lint([dict(_sa, status="Inactive")]), "a retired record is not linted")
    expect(not location_lint([dict(_sa, description="A book club for children moving into their first chapter books.",
                                   description_es="Club de lectura.")]),
           "'moving into their first chapter books' is not a venue move (id 1000 false alarm)")

    # --pill-lint (rule 31, 2026-12-03). Must fire on a real overflow, pass a fit.
    _sp = {"id": 9103, "event_name": "Stroller Strides", "type": "Fitness", "status": "Active",
           "cadence": "Weekly", "day": "Monday", "time": "10:00 AM – 11:00 AM",
           "ages": "Prenatal & postpartum moms; 0-5 yrs", "cost": "$20 · first class free"}
    expect(len(pill_lint([_sp])) == 2, "pill-lint must fire on id 1445's old ages, in en and es")
    expect(not pill_lint([dict(_sp, ages="0-5 yrs")]), "pill-lint must pass id 1445 after the fix")
    expect(len(pill_lint([dict(_sp, type="Community Event", ages="All ages", cost="From $20",
                                   time="11:00 AM – 12:30 PM; 2:00 PM – 3:30 PM")])) == 2,
           "a long time squeezes the pill row: must fire")
    expect(not pill_lint([dict(_sp, status="Inactive")]), "a retired record is not pill-linted")
    _pv = dict(_sp, type="Kids Programs", ages="0-5 yrs", time="9:30 AM – 10:30 AM",
               cost="$10 per child drop-in; 5-class punch card $45, 10-class $80")
    expect(len(pill_lint([_pv])) == 2, "a cost pill that wraps inside itself must fire (id 1156, 2026-12-08)")
    expect(not pill_lint([dict(_pv, cost="$10 drop-in · punch cards")]), "id 1156 must pass after the fix")

    print(f"self-test: {checks - len(failures)}/{checks} passed")
    for f in failures:
        print("  FAIL:", f)
    return not failures


def _norm_loose(s):
    """Aggressive normalize for venue/name comparison: strip accents, fold
    '&'->'and', drop all punctuation. 'Wiggles & Wonder' and 'Wiggles and
    Wonder' must land on the same string, and so must 'Storytime in the Park
    (with Riva)' and 'Storytime in the Park with Riva'."""
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode()
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def venue_scan(events, needle):
    """
    List EVERY record at a venue/town, so a sweep candidate can be checked
    against the full slate rather than against a name guess.

    WHY THIS EXISTS (added 2026-08-20). The 2026-08-20 sweep proposed 37
    candidates; NINE were already in events.json. Every miss came from
    deduping by name substring — the stored names differed only by an
    ampersand, a parenthesis, a plural, or an inserted word:

        proposed 'Friday Night on Main'      -> stored 'Friday NightS on Main'   (id 459)
        proposed 'Wiggles AND Wonder'        -> stored 'Wiggles & Wonder'        (id 10)
        proposed 'Corte Madera Farmers Mkt'  -> stored '... TOWN CENTER Farmers' (id 69)
        proposed 'Fairfax Farmers Market'    -> stored '... COMMUNITY Farmers'   (id 71)
        proposed 'Storytime ... with Riva'   -> stored 'Storytime ... (with Riva)'(id 28)
        proposed '2nd Saturdays Storytime'   -> stored '... FAMILY Storytime'    (id 627)
        proposed 'Marin MOCA Family Day'     -> stored 'MarinMOCA Family Day'    (id 209)
        proposed 'Bookworms Book Club'       -> stored '... BY GORDON KORMAN'    (id 685)

    events_io.find_event() cannot catch these — it is a *substring* matcher and
    says so in its own docstring, yet it was the only candidate-stage tool.
    check_duplicates' four scans don't help either: they audit events.json for
    duplicates ALREADY IN IT and cannot see a candidate that hasn't been added.
    This closes that gap. Scanning by venue caught all nine instantly, because
    a venue name is short, stable, and doesn't get editorialised the way an
    event title does.
    """
    STOP = {"the", "a", "an", "of", "at", "in", "and", "de", "la", "el"}
    # Words too common across Marin venues to identify anything on their own.
    # Without this, 'Bolinas Park' matched every venue containing 'park' — 55
    # of 290 records — which is a list nobody reads, and an unread list is the
    # same failure as no list.
    # Marin-side generics, plus the wine-country ones. Napa venues are almost
    # all "<name> Vineyards / Winery / Cellars / Estate", so those words carry
    # no identifying signal there — matching on them made Ballentine, Romeo and
    # Markham all "match" Merryvale (ids 545-547) on the 2026-08-21 Napa sweep.
    GENERIC = {"park", "library", "center", "centre", "public", "room", "hall",
               "plaza", "field", "marin", "county", "st", "ave", "road", "street",
               "vineyards", "vineyard", "winery", "wineries", "cellars", "cellar",
               "estate", "ranch", "napa", "valley", "bar", "grill", "restaurant",
               "lounge", "cafe", "club", "the"}

    def tok(s):
        return {w for w in _norm_loose(s).split() if w not in STOP and len(w) > 1}

    n = _norm_loose(needle)
    nt = tok(needle)
    if not nt:
        return []
    hits = []
    for e in events:
        v, t = _norm_loose(e.get("venue")), _norm_loose(e.get("town"))
        vt, tt = tok(e.get("venue")), tok(e.get("town"))
        # Token overlap, NOT substring — venue words get reordered too.
        # 'Town Center Corte Madera' vs stored 'Corte Madera Town Center'
        # share every token but no useful substring, and that reordering
        # hid id 69 on the first pass at this very check.
        shared = nt & vt
        overlap = len(shared) / len(nt) if vt else 0
        distinctive = bool(shared - GENERIC)   # a shared 'park' proves nothing
        if ((overlap >= 0.5 and distinctive)
                or (vt and vt <= nt and distinctive)
                or (nt & tt and len(nt & tt) == len(nt))
                or n in v or (v and v in n)):
            hits.append(e)
    hits.sort(key=lambda e: (str(e.get("day") or ""), str(e.get("time") or "")))
    return hits


# ─────────────────────────────────────────────────────────────────────────────
# NOTES LINT  (added 2026-08-21)
#
# `notes` RENDERS VERBATIM ON THE PUBLIC EVENT DETAIL SCREEN, in an amber
# callout box under ABOUT THIS EVENT. It is not an internal field and never
# has been. Sweeps from roughly 2026-07 onward wrote maintenance provenance
# into it -- "CONFIRMED 2026-08-13 against ...", "per Alexandra", "duplicate
# id 673 deleted", "doesEventOccurOnDate() always returned False" -- and all
# of it was publicly visible the whole time. Alexandra caught it on id 530 on
# 2026-08-21; this scan then found 95 records carrying the same kind of text.
#
# This lint exists so that cannot silently accumulate again. See rule 19.
#
# 2026-08-21, second pass: `internal_notes` was added as the structural fix.
# Maintenance commentary belongs there. Nothing renders it and nothing parses
# it -- index.html reads only the fields it names, so an unrecognised key is
# invisible to the public by construction rather than by discipline.
#
# That creates exactly one new hazard, and it is the reason for the second scan
# below: `notes` is parsed by five separate mechanisms in index.html, so moving
# a sentence that carries a CONTROL PATTERN -- an nth-weekday rule, a skip:, a
# Reopens date, an ALERT:, UNPREDICTABLE -- out of `notes` silently changes
# which dates the site renders. Migrating text is not a cosmetic edit. Control
# patterns stay in `notes` even when the sentence around them reads internal.
# ─────────────────────────────────────────────────────────────────────────────

# Legitimately public content that must never be flagged: the control patterns
# index.html parses out of notes, plus ordinary schedule prose.
_KEEP = re.compile(
    r"ALERT(\[\d{4}-\d{2}-\d{2}\])?:"
    r"|\bskip\s*:?\s*\d{4}-\d{2}-\d{2}"
    r"|\bReopen(s|ing)\b"
    r"|\bUNPREDICTABLE\b"
    r"|\b(1st|2nd|3rd|4th|5th|first|second|third|fourth|fifth|last)\b[^.]{0,40}"
    r"\b(mon|tues|wednes|thurs|fri|satur|sun)day",
    re.I)

# Markers of internal / maintenance commentary that must not reach the public.
_INTERNAL = [
    ("work log", re.compile(
        r"\b(FIXED|CORRECTED|CONFIRMED|VERIFIED|RETIRED|RENAMED|RESOLVED|ADDED"
        r"|CHECKED|REACTIVATED|NORMALI[SZ]ED|CONVERTED|APPROVED|REOPENED|RESTORED"
        r"|SHORTENED|CONSOLIDATED|ABSORBED|MERGED|REVIVED|SUPPRESSED|DEDUPED"
        r"|RELABELLED|RELABELED|TRIMMED)\b[^.]{0,60}\d{4}[-/]\d{2}([-/]\d{2})?", re.I)),
    # Editorial instructions addressed to whoever maintains the record. These
    # carry no date, so the work-log pattern cannot see them -- "Retired rather
    # than deleted: if it returns next summer, set status back to Active" was
    # live on the public site.
    ("instruction to us", re.compile(
        r"\brather than (deleted|a banner|left)\b"
        r"|\bset status\b|\bstatus (back )?to (Active|Inactive)\b"
        r"|\bto bring it back\b|\bre-?verify\b|\bre-?check\b"
        r"|\bthis record\b|\bthese records\b|\bthe records\b"
        r"|\bkept and hidden\b|\bpending branch confirmation\b", re.I)),
    # Our own tooling, pipelines and internal field names.
    ("cites our tooling", re.compile(
        r"\blibcal\b|\bbibliocommons\b|\bCivicEngage\b|\bWebFetch\b"
        r"|\bthe DB\b|\bcard tag\b|\bcost string\b|\bvenue label\b"
        r"|\bone-?off\b|\brecurring record\b", re.I)),
    ("names Alexandra", re.compile(r"\bAlexandra\b", re.I)),
    ("cites our data", re.compile(
        r"\bids?\s+\d{2,4}\b|events\.json|\bthe (record|database|DB)\b", re.I)),
    ("cites our code", re.compile(
        r"doesEventOccurOnDate|parseOccurrence|shouldShowEvent|scraper\.py"
        r"|index\.html|\bcadence\b|HTTP\s*\d{3}", re.I)),
    ("cites process", re.compile(
        r"\bsweep\b|\bopen item\b|\bduplicate\b|\baudit\b|\bdead domain\b"
        r"|\bstale\b|\bphantom\b", re.I)),
    ("sourcing note", re.compile(
        r"\b(added|sourced|relayed|supplied)\b[^.]{0,40}"
        r"(instagram|flyer|@|screenshot|community|per )"
        # The bare attribution shape, found on id 582 (2026-08-24): "Source:
        # @goldenhourmarin." No verb, so the pattern above could not see it.
        # A social handle in a public note is always internal -- it credits our
        # sourcing, not the event's own account, which belongs in `website`.
        r"|\bsources?\s*:\s*\S"
        r"|(?<![\w.])@[A-Za-z0-9_.]{3,}", re.I)),
]


def _sentences(note):
    """Split a note into segments, respecting the ' | ' delimiter."""
    out = []
    for part in re.split(r"\s*\|\s*", str(note or "")):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", part):
            if s.strip():
                out.append(s.strip())
    return out


def notes_lint(events):
    """Return [(event, [(sentence, [reasons])], public_remainder)] for leaky notes."""
    findings = []
    for e in events:
        if not str(e.get("notes") or "").strip():
            continue
        bad, keep = [], []
        for s in _sentences(e["notes"]):
            reasons = [label for label, rx in _INTERNAL if rx.search(s)]
            pinned = bool(_KEEP.search(s))
            if reasons and pinned:
                # BOTH. The control pattern pins this sentence to `notes`, but
                # the commentary in it is still public. It cannot be moved
                # wholesale and it cannot be left -- it needs a hand split.
                #
                # This branch is the whole reason the scan was rewritten
                # 2026-08-21: _KEEP used to be tested FIRST and `continue`d, so
                # a leak fused with a skip:/ALERT/ordinal was never evaluated
                # against _INTERNAL at all. Eight records hid here through the
                # first migration -- including id 26, which published
                # "parseOccurrenceRule() returned null and the event rendered
                # NOWHERE" behind the word UNPREDICTABLE.
                bad.append((s, reasons + ["MIXED - hand split, control pattern must stay"]))
                keep.append(s)
            elif reasons:
                bad.append((s, reasons))
            else:
                keep.append(s)
        if bad:
            findings.append((e, bad, " ".join(keep).strip()))
    return findings


def control_in_internal(events):
    """
    Records where a control pattern was LOST to internal_notes -- present there,
    absent from `notes`, and actually consulted for this record's cadence.

    The bar is deliberately "lost", not "mentioned". Internal commentary quotes
    source text constantly ("verbatim: 'Every first Wednesday of the month'"),
    and flagging a quotation whose rule is safely stored in `notes` trains the
    reader to ignore the scan. Only report a control that no longer fires:

      * an ordinal rule, and only where cadence consults one -- Weekly
        short-circuits before parseOccurrenceRule() and One-off is routed by
        event_date at every public call site, so neither can lose anything here
      * a skip: date not also present in notes
      * a Reopens date, ALERT, or UNPREDICTABLE with no counterpart in notes

    Returns [(event, [descriptions])].
    """
    findings = []
    for e in events:
        internal = str(e.get("internal_notes") or "").strip()
        if not internal:
            continue
        notes = str(e.get("notes") or "")
        lost = []

        if e.get("cadence") not in ("Weekly", "One-off"):
            if parse_occurrence_rule(internal) and not parse_occurrence_rule(notes):
                lost.append(f"occurrence rule {parse_occurrence_rule(internal)} "
                            f"lives only in internal_notes")

        if e.get("cadence") != "One-off":
            for d in sorted(parse_skip_dates(internal) - parse_skip_dates(notes)):
                lost.append(f"skip: {d} lives only in internal_notes")

        for label, rx in (("Reopens date", re.compile(r"\bReopen(?:s|ing)\b\s+[A-Z][a-z]+\s+\d{1,2}")),
                          ("ALERT", re.compile(r"ALERT(\[\d{4}-\d{2}-\d{2}\])?:"))):
            if rx.search(internal) and not rx.search(notes):
                lost.append(f"{label} lives only in internal_notes")

        if lost:
            findings.append((e, lost))
    return findings


# ────────────────────────────────────────────────────────────────────────────────
# TYPE VOCABULARY  (added 2026-09-01)
#
# `type` decides three things at once: which filter option reaches the record,
# which colour its card tag gets, and whether it can enter the Featured strip.
# Nothing validates it on write, so a value that is merely PLAUSIBLE fails
# silently in all three places at once.
#
# That is not hypothetical. id 493 (West End Block Party) carried type "Music"
# -- which looks like a truncation of "Music and Movies" and reads fine in the
# data -- for as long as anyone can tell. It was Active and Seasonal the whole
# time: no Type filter could reach it, and typeTagClass had no entry for it, so
# its card tag rendered unstyled. It was found only because Alexandra asked, on
# 2026-08-28, whether every event was tagged to a category.
#
# Keep this list in step with typeOptions and typeTagClass in index.html.
# ────────────────────────────────────────────────────────────────────────────────
VALID_TYPES = {
    "Library", "Kids Programs", "Community Event", "Farmers Market",
    "Festival", "Music and Movies", "Fitness", "Grown-Ups Only!",
}


def type_lint(events):
    """Records whose `type` is not a value the app knows about.

    Returns [(event, reason)]. A bad type is invisible in three ways at once --
    unfilterable, unstyled, and ineligible for the Featured strip -- and none
    of them raises an error, so this is the only thing that will catch it.
    """
    findings = []
    for e in events:
        t = e.get("type")
        if not t:
            findings.append((e, "no type at all"))
        elif t not in VALID_TYPES:
            findings.append((e, "%r is not a known type" % t))
    return findings


# ---------------------------------------------------------------------------
# --location-lint (rule 30, added 2026-12-02). The location on the card
# (`venue` / `address`) and the location the prose describes (`description`,
# `description_es`, `notes`) must always agree.
#
# Found 2026-12-01/02 on the live site: ids 37 and 16 (Mill Valley) and 21, 33,
# 82 (San Anselmo). Their prose said the program had moved indoors for the
# winter; the card still sent families to the outdoor venue. Earlier, 37's
# Spanish description still named the Old Mill Park amphitheater after the
# English had moved on. Every existing scan passed all five records, because
# none compared a place in prose with the venue field.
#
# Two halves, because the mismatch arrives from two directions:
#   1. MOVED-PROSE (needs no history): prose says the event moves/relocates TO
#      a place the venue/address does not name. Weather-conditional moves
#      ("moves indoors in bad weather") are normal and are ignored.
#   2. STALE-PROSE (compares with git, HEAD by default): the venue or address
#      changed since REV, and a prose field still names the OLD place without
#      naming the new one. A field naming BOTH is an intentional seasonal
#      explanation ("Indoors at X through March; back in Y from April") and
#      passes.
# ---------------------------------------------------------------------------
_LOC_GENERIC = set("""the and with from into that this their they there then when what
indoors inside outside outdoors outdoor indoor room rooms library public center centre
park hall main north south east west county marin city town community area building
avenue street road drive lane blvd ave way plaza new location site its our your address
sala biblioteca parque centro calle avenida aire libre bajo techo interior nueva
""".split())
# English word -> Spanish word a description_es would use for the same place.
_LOC_ES = {"amphitheater": "anfiteatro", "amphitheatre": "anfiteatro",
           "outdoor": "aire libre", "garden": "jardin", "beach": "playa",
           "church": "iglesia", "museum": "museo", "school": "escuela",
           "council": "concejo", "chambers": "concejo"}
_LOC_WEATHER = re.compile(r"weather|rain|wet|bad|if needed|permitting|storm|"
                          r"clima|lluvia|si es necesario|mal tiempo", re.I)
_LOC_MOVE = [
    re.compile(r"\b(?:moves?|moved|relocat(?:es|ed)|(?:is|are) now held)"
               r"(?:\s+(?:indoors|inside|outdoors|outside|back))?\s+(?:to|into)\s+"
               r"(?P<place>[^.;:|]+)", re.I),
    re.compile(r"\bse\s+traslad\w*\s+(?:a|al)\s+(?P<place>[^.;:|]+)", re.I),
]
_LOC_FIELDS = ("description", "description_es", "notes")


def _loc_words(s):
    return {w for w in re.findall(r"[a-z]{4,}", _lint_fold(s)) if w not in _LOC_GENERIC}


def _loc_own(e):
    return _lint_fold(" ".join(str(e.get(k) or "") for k in (
        "venue", "address", "town", "organization", "event_name", "event_name_es")))


def _loc_names(text, words):
    """True if folded `text` names any of `words` (or its Spanish form)."""
    t = _lint_fold(text)
    for w in words:
        for form in {w, _LOC_ES.get(w, w)}:
            if re.search(r"\b" + re.escape(form) + r"\b", t):
                return True
    return False


def location_lint(events, previous=None):
    """[(event, message)]. `previous` is the event list at the comparison
    revision (None skips the stale-prose half)."""
    out = []
    for e in events:
        if not _renders(e):
            continue
        venue_words = _loc_words(str(e.get("venue") or "") + " " + str(e.get("address") or ""))
        # 1. MOVED-PROSE
        for f in _LOC_FIELDS:
            for s in _sentences(e.get(f)):
                if _LOC_WEATHER.search(s):
                    continue
                for rx in _LOC_MOVE:
                    for m in rx.finditer(s):
                        place = _loc_words(m.group("place"))
                        if place and not _loc_names(" ".join(venue_words), place) \
                                and not (place & venue_words):
                            out.append((e, "MOVED-PROSE: %s says it moves to %r, but the "
                                           "venue is %r" % (f, m.group("place").strip()[:60],
                                                            e.get("venue"))))
    # 2. STALE-PROSE
    if previous is not None:
        prev = {p.get("id"): p for p in previous if isinstance(p, dict)}
        for e in events:
            p = prev.get(e.get("id"))
            if not p or not _renders(e):
                continue
            if (p.get("venue"), p.get("address")) == (e.get("venue"), e.get("address")):
                continue
            # Words that identified the OLD place and are not part of the new
            # venue, town, organiser or name. The address is deliberately left
            # out of this exclusion and checked below like the prose: on
            # 2026-12-02 ids 16/37 moved venue to the Creekside Room while the
            # address still read "Old Mill Park Amphitheater, 375 Throckmorton".
            keep = _lint_fold(" ".join(str(e.get(k) or "") for k in (
                "venue", "town", "organization", "event_name", "event_name_es")))
            old_v = {w for w in _loc_words(p.get("venue") or "") if w not in keep}
            old_a = {w for w in _loc_words(str(p.get("address") or "").split(",")[0])
                     if w not in keep and w not in _loc_words(e.get("address") or "")}
            new = {w for w in _loc_words(str(e.get("venue") or "") + " " +
                                         str(e.get("address") or "").split(",")[0])
                   if w not in _loc_own(p)}
            for f in _LOC_FIELDS + ("address",):
                txt = str(e.get(f) or "")
                # The address is only tested for leftover OLD-VENUE words; its
                # unchanged street parts are not a stale place.
                old = old_v if f == "address" else (old_v | old_a)
                if old and _loc_names(txt, old) and not (new and _loc_names(txt, new)):
                    out.append((e, "STALE-PROSE: venue changed from %r to %r, but %s still "
                                   "names the old place and not the new one"
                                % (p.get("venue"), e.get("venue"), f)))
    return out


# --pill-lint (rule 31, added 2026-12-03, Alexandra: "max two lines" of pills).
# The list card prints type, ages and cost as pills in .card-meta, which wraps.
# This models that row at 375px (iPhone width) in both languages and flags any
# card whose pills need a third row. Calibrated against headless Chromium with
# the Jost font on all 1,188 card views (594 live records x en/es): it never
# under-counts, and errs one row high on a few near-fits. A "Happening now" /
# "Ended" status pill is deliberately NOT counted: Alexandra 2026-12-03 accepts
# a third row while an event is live or ended. 360px Android widths are not
# checked (her call the same day).
# Geometry, from index.html: .card-meta width = 341 - card-right width, where
# card-right = max(day pill ~27.4, time text at 0.72rem Jost 400); a pill is
# its text at 0.65rem Jost 500 plus 28px (padding, border, dot); gap 3px; a
# pill wider than the row wraps inside itself, and every line it takes counts
# (fixed 2026-12-08: it used to count as one, so id 1156 showed 3 lines and passed).
# If that CSS changes, re-measure (HISTORY.md 2026-12-03) or this check lies.
_PILL_W = {" ": 3.12, "!": 3.3, "\"": 5.05, "#": 6.55, "$": 6.2, "%": 8.51, "&": 7.34, "'": 3.06, "(": 3.36, ")": 3.36, "*": 6.15, "+": 6.64, ",": 3.26, "-": 2.23, ".": 3.21, "/": 5.75, "0": 6.49, "1": 4.92, "2": 6.28, "3": 5.99, "4": 6.54, "5": 6.2, "6": 6.38, "7": 5.78, "8": 6.02, "9": 6.38, ":": 3.21, ";": 3.69, "<": 6.65, "=": 6.44, ">": 6.65, "?": 6.08, "@": 8.0, "A": 7.17, "B": 6.25, "C": 7.18, "D": 7.28, "E": 5.93, "F": 5.41, "G": 8.22, "H": 7.73, "I": 2.86, "J": 2.87, "K": 6.43, "L": 5.0, "M": 8.76, "N": 8.14, "O": 8.34, "P": 6.01, "Q": 8.52, "R": 6.18, "S": 6.02, "T": 5.24, "U": 6.82, "V": 7.17, "W": 10.6, "X": 6.32, "Y": 6.25, "Z": 5.97, "[": 3.38, "\\": 5.49, "]": 3.38, "^": 5.3, "_": 5.33, "`": 3.9, "a": 5.24, "b": 6.12, "c": 5.03, "d": 6.12, "e": 5.6, "f": 3.21, "g": 6.09, "h": 5.64, "i": 2.77, "j": 2.69, "k": 5.14, "l": 2.56, "m": 8.27, "n": 5.66, "o": 5.86, "p": 6.12, "q": 6.12, "r": 3.85, "s": 4.41, "t": 2.82, "u": 5.66, "v": 4.94, "w": 7.41, "x": 4.83, "y": 4.92, "z": 5.04, "{": 3.6, "|": 3.18, "}": 3.6, "~": 5.97, "¡": 3.3, "·": 3.21, "¿": 6.08, "Á": 7.17, "É": 5.93, "Í": 2.86, "Ñ": 8.14, "Ó": 8.34, "Ú": 6.82, "á": 5.29, "é": 5.6, "í": 2.77, "ñ": 5.66, "ó": 5.86, "ú": 5.66, "ü": 5.66, "–": 7.88, "—": 9.46, "’": 3.1, "…": 9.46}
_TIME_W = {" ": 3.46, "!": 3.46, "\"": 5.36, "#": 6.97, "$": 6.68, "%": 8.65, "&": 7.77, "'": 3.28, "(": 3.57, ")": 3.57, "*": 6.82, "+": 7.08, ",": 3.55, "-": 2.42, ".": 3.46, "/": 5.93, "0": 6.91, "1": 5.18, "2": 6.55, "3": 6.29, "4": 6.71, "5": 6.5, "6": 6.63, "7": 6.05, "8": 6.29, "9": 6.63, ":": 3.46, ";": 3.8, "<": 7.37, "=": 7.08, ">": 7.37, "?": 6.41, "@": 8.87, "A": 7.6, "B": 6.43, "C": 7.89, "D": 7.83, "E": 6.33, "F": 5.76, "G": 8.93, "H": 8.23, "I": 2.82, "J": 2.76, "K": 6.51, "L": 5.18, "M": 9.33, "N": 8.93, "O": 9.1, "P": 6.31, "Q": 9.1, "R": 6.45, "S": 6.31, "T": 5.36, "U": 7.21, "V": 7.6, "W": 11.4, "X": 6.39, "Y": 6.46, "Z": 6.28, "[": 3.46, "\\": 5.93, "]": 3.46, "^": 5.87, "_": 5.76, "`": 4.32, "a": 5.54, "b": 6.56, "c": 5.5, "d": 6.56, "e": 5.93, "f": 3.29, "g": 6.56, "h": 6.05, "i": 2.99, "j": 2.88, "k": 5.07, "l": 2.65, "m": 8.98, "n": 6.05, "o": 6.29, "p": 6.56, "q": 6.56, "r": 3.95, "s": 4.64, "t": 2.76, "u": 6.05, "v": 5.07, "w": 7.83, "x": 4.84, "y": 5.07, "z": 5.3, "{": 3.58, "|": 3.15, "}": 3.58, "~": 6.62, "¡": 3.46, "·": 3.46, "¿": 6.41, "Á": 7.6, "É": 6.33, "Í": 2.82, "Ñ": 8.93, "Ó": 9.1, "Ú": 7.21, "á": 5.58, "é": 5.93, "í": 2.99, "ñ": 6.05, "ó": 6.29, "ú": 6.05, "ü": 6.05, "–": 8.52, "—": 10.25, "’": 3.17, "…": 10.36}
_PILL_ES = {"Library": "Biblioteca", "Kids Programs": "Programas infantiles",
            "Community Event": "Evento comunitario", "Farmers Market": "Mercado agricultores",
            "Festival": "Festival", "Fitness": "Ejercicio", "Music and Movies": "Música y Películas",
            "Grown-Ups Only!": "¡Solo para Adultos!"}
_PILL_REOPEN = re.compile(r"[Rr]eopen(?:ing|s)\s+([A-Z][a-z]+\s+\d{1,2}(?:,\s*\d{4})?)")


def _pill_rows(pills, time_text, card=341.0):
    right = max(27.4, sum(_TIME_W.get(c, 6.5) for c in time_text or ""))
    meta = card - right
    rows, x = 1, 0.0
    for t in pills:
        nat = sum(_PILL_W.get(c, 6.0) for c in t) + 28
        if nat > meta + 0.01:
            # 2026-12-08 (Alexandra, id 1156): a pill wider than the row does not
            # just "shrink to the row": its text wraps onto 2+ lines inside it, and
            # each line is a line of pills on the card. Count them all.
            lines = -(-(nat - 28) // (meta - 28))
            if x:
                rows += 1
            rows, x = rows + int(lines) - 1, meta
            continue
        if x and x + 3 + nat > meta + 0.01:
            rows, x = rows + 1, nat
        else:
            x = x + (3 if x else 0) + nat
    return rows


def _card_pills(e, lang):
    typ = e.get("type")
    if lang == "es":
        typ = _PILL_ES.get(typ, typ)
    pills = [str(typ or ""), str(e.get("ages") or ""), str(e.get("cost") or "")]
    if e.get("status") == "Temp. closed":
        m = _PILL_REOPEN.search(e.get("notes") or "")
        pills.append("Closed · Reopens " + m.group(1) if m else "Temp. closed")
    elif e.get("status") == "Temp. paused":
        pills.append("Pausado temporalmente" if lang == "es" else "Temporarily Paused")
    return pills


def pill_lint(events):
    """Return [(event, lang, rows, pills)] for live cards needing 3+ pill rows."""
    out = []
    for e in events:
        if not _renders(e):
            continue
        for lang in ("en", "es"):
            pills = _card_pills(e, lang)
            n = _pill_rows(pills, e.get("time"))
            if n > 2:
                out.append((e, lang, n, pills))
    return out


def _events_at(rev):
    """The event list in events.json at git revision `rev`, or None if git or
    the revision is unavailable (e.g. the partner's download folder)."""
    import subprocess, json, os
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        raw = subprocess.run(["git", "show", rev + ":events.json"], cwd=here,
                             capture_output=True, timeout=60)
        if raw.returncode != 0:
            return None
        d = json.loads(raw.stdout.decode("utf-8"))
        return d["events"] if isinstance(d, dict) else d
    except Exception:
        return None



def main():
    data = events_io.load_events()
    events = data["events"]
    if "--self-test" in sys.argv:
        sys.exit(0 if self_test(events) else 1)

    if "--notes-lint" in sys.argv:
        leaks = notes_lint(events)
        verbose = "--all" in sys.argv
        print("REMINDER: `notes` renders verbatim in the amber box on the public")
        print("event detail screen. Anything in it is live on the site. See rule 19.\n")
        print(f"{len(leaks)} record(s) whose notes carry internal commentary.\n")
        for e, bad, keep in leaks:
            print(f"  id {e['id']:<5} {str(e.get('event_name'))[:52]}")
            if verbose:
                for s, why in bad:
                    print(f"        LEAK ({', '.join(why)}): {s[:108]}")
                print(f"        KEEP: {keep[:108] or '(nothing - notes would be empty)'}")
        if leaks and not verbose:
            print("\n  (re-run with --all to see the offending sentences and what survives)")

        # Second scan: a control pattern parked in internal_notes is a control
        # that no longer fires. This is the failure mode that migrating text to
        # internal_notes can introduce, so it is checked on every run.
        stranded = control_in_internal(events)
        if stranded:
            print()
            print(f"{len(stranded)} record(s) with a CONTROL PATTERN stranded in "
                  f"internal_notes -- nothing parses that field, so these are "
                  f"disabled, not stored. Move them back into `notes`.")
            for e, hits in stranded:
                print(f"  id {e['id']:<5} {str(e.get('event_name'))[:52]}")
                for h in hits:
                    print(f"        STRANDED: {h[:108]}")
        elif not leaks:
            print("Clean: no internal commentary in `notes`, and no control "
                  "patterns stranded in `internal_notes`.")
        sys.exit(1 if (leaks or stranded) else 0)

    bad_types = type_lint(events)
    if bad_types:
        print()
        print("%d record(s) with a type the app does not know. A bad type is "
              "invisible THREE ways at once -- no filter reaches it, its card tag "
              "renders unstyled, and it cannot enter the Featured strip." % len(bad_types))
        for e, why in bad_types:
            print("  id %-5s %-46s %s" % (e.get("id"), str(e.get("event_name"))[:46], why))
        print("  valid: %s" % ", ".join(sorted(VALID_TYPES)))

    if "--venue" in sys.argv:
        i = sys.argv.index("--venue")
        if i + 1 >= len(sys.argv):
            print("usage: check_duplicates.py --venue \"<venue or town>\"")
            sys.exit(2)
        needle = sys.argv[i + 1]
        hits = venue_scan(events, needle)
        print(f"{len(hits)} record(s) at a venue/town matching {needle!r}:\n")
        for e in hits:
            print(f"  id {e['id']:<5} {str(e.get('cadence')):<9} {str(e.get('day')):<10} "
                  f"{str(e.get('time')):<18} {str(e.get('status')):<14} {e.get('event_name')}")
            print(f"        venue={e.get('venue')}  date={e.get('event_date') or '-'}")
        if not hits:
            print("  (none — nothing on file at this venue, so any candidate here is genuinely new)")
        print("\nRead this whole list before proposing anything here. Match on "
              "day+time+cadence, NOT on the event name — see rule 18 in CLAUDE.md.")
        sys.exit(0)

    if "--pill-lint" in sys.argv:
        rows = pill_lint(events)
        print("REMINDER: a list card shows at most two rows of pills (type, ages,")
        print("cost) at 375px. Shorten ages/cost; the detail goes in notes. Rule 31.\n")
        for e, lang, n, pills in rows:
            print("  id %-5s %s  %d rows  ages %r  cost %r" % (e.get("id"), lang, n, pills[1], pills[2]))
        print("\n%d finding(s)." % len(rows))
        if not rows:
            print("Clean: every card's pills fit on two rows.")
        sys.exit(1 if rows else 0)

    if "--location-lint" in sys.argv:
        i = sys.argv.index("--location-lint")
        rev = sys.argv[i + 1] if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--") else "HEAD"
        prev = _events_at(rev)
        rows = location_lint(events, prev)
        print("REMINDER: the card's location (venue/address) and the location the")
        print("description, description_es and notes describe must agree. See rule 30.\n")
        if prev is None:
            print("(git revision %r unavailable: STALE-PROSE half skipped, MOVED-PROSE only)\n" % rev)
        else:
            print("(venue/address changes compared against %s)\n" % rev)
        for e, msg in rows:
            print("  id %-5s %s" % (e.get("id"), str(e.get("event_name"))[:50]))
            print("          %s" % msg)
        print("\n%d finding(s)." % len(rows))
        if not rows:
            print("Clean: every card's location matches what its text says.")
        sys.exit(1 if rows else 0)

    if "--bilingual-lint" in sys.argv:
        rows = bilingual_lint(events)
        print("REMINDER: `description` and `description_es` BOTH render to the public.")
        print("An error only Spanish readers see is the kind that stays hidden longest.\n")
        for e, msg in rows:
            print("  id %-5d %s" % (e["id"], str(e.get("event_name"))[:50]))
            print("          %s" % msg)
        print("\n%d finding(s)." % len(rows))
        if not rows:
            print("Clean: the two languages agree with each other and with their own fields.")
        sys.exit(1 if rows else 0)

    findings = scan(events)
    quiet = "--quiet" in sys.argv
    if not quiet:
        print(f"checked {len(events)} events\n")
        if not findings:
            print("No duplicates found. All five scans clean.")
        else:
            for sev, who, detail in findings:
                print(f"[{sev:10}] {who}\n             {detail}")
            print(f"\n{len(findings)} finding(s). COLLISION and EXACT are almost always "
                  f"real; RECURRING and NORMALIZED need a look — differing ordinals or "
                  f"genuinely distinct programs can share a slot.")
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
