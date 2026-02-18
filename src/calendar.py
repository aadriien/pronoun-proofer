###############################################################################
##  `calendar.py`                                                            ##
##                                                                           ##
##  Purpose: Loads and parses the RC calendar to extract batch cadence       ##
###############################################################################


import urllib.request
from zoneinfo import ZoneInfo
from icalendar import Calendar
from dateutil.rrule import rrulestr
from datetime import datetime, timedelta, timezone

import os
from dotenv import load_dotenv


load_dotenv()

ICS_URL = os.getenv("RC_CALENDAR")

TZ = ZoneInfo("America/New_York")

TARGET_SUMMARY = "Welcome Talks & Meet and Greets"


def load_ics(url):
    if url.startswith("http://") or url.startswith("https://"):
        with urllib.request.urlopen(url) as r:
            return r.read()
    else:
        with open(url, "rb") as f:
            return f.read()


def expand_event(ve):
    # Yield each occurrence of a VEVENT, expanding RRULE if present
    dtstart = ve.get("DTSTART").dt
    dtend = ve.get("DTEND").dt
    summary = str(ve.get("SUMMARY", ""))

    rrule_field = ve.get("RRULE")
    if rrule_field:
        rrule_str = rrule_field.to_ical().decode()
        rule = rrulestr(rrule_str, dtstart=dtstart)

        for occ_start in rule:
            duration = dtend - dtstart
            occ_end = occ_start + duration
            yield summary, occ_start, occ_end
    else:
        yield summary, dtstart, dtend


def get_upcoming_from_ics():
    try:
        raw = load_ics(ICS_URL)
        cal = Calendar.from_ical(raw)
    except Exception as e:
        print("Failed to load ICS:", e)
        return []

    occurrences = []
    now = datetime.now(timezone.utc)

    for ve in cal.walk("VEVENT"):
        summary = str(ve.get("SUMMARY", ""))
        if TARGET_SUMMARY not in summary:
            continue

        rec_id = ve.get("RECURRENCE-ID")
        if rec_id:
            # Overridden instance
            dtstart = ve.get("DTSTART").dt
            dtend = ve.get("DTEND").dt
            occurrences.append(dtstart)
            continue

        # Expand RRULE
        for _, occ_start, _ in expand_event(ve):
            occurrences.append(occ_start)

    # Only future or very recent past (e.g., last 7 days)
    occurrences = [d for d in occurrences if d >= now - timedelta(days=7)]
    occurrences.sort()
    return occurrences


def get_upcoming_from_cadence():
    # Generate fallback dates using 6-week Monday cadence
    now = datetime.now(timezone.utc)
    occurrences = []

    # First sequence: Jan -> May, first Monday of Jan, every 6 weeks
    year = now.year
    jan_first = datetime(year, 1, 1, tzinfo=timezone.utc)
    first_monday = jan_first + timedelta(days=(0 - jan_first.weekday()) % 7)
    d = first_monday
    while d.month <= 5:
        occurrences.append(d)
        d += timedelta(weeks=6)

    # Second sequence: mid-May -> Dec, starting 3rd week of May
    may_start = datetime(year, 5, 15, tzinfo=timezone.utc)
    first_monday_after_may_start = may_start + timedelta(days=(0 - may_start.weekday()) % 7)
    d = first_monday_after_may_start
    while d.year == year:
        occurrences.append(d)
        d += timedelta(weeks=6)

    # Only future or recent past
    occurrences = [d for d in occurrences if d >= now - timedelta(days=7)]
    occurrences.sort()
    return occurrences


def main():
    upcoming = get_upcoming_from_ics()
    if not upcoming:
        print("No ICS events found — falling back to cadence")
        upcoming = get_upcoming_from_cadence()

    if upcoming:
        next_event = upcoming[0]
        print(f"Closest occurrence: {next_event.isoformat()}")
    else:
        print("No upcoming event found.")


if __name__ == "__main__":
    main()


