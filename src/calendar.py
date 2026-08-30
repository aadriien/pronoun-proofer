###############################################################################
##  `calendar.py`                                                            ##
##                                                                           ##
##  Purpose: Loads and parses the RC calendar to extract batch cadence       ##
###############################################################################


import os
import urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import requests
from dateutil.rrule import rrulestr
from dotenv import load_dotenv
from icalendar import Calendar

from src.logger import log_info

load_dotenv()

ICS_URL = os.getenv("RC_CALENDAR")
BATCHES_URL = os.getenv("RC_BATCHES_ENDPOINT")
BATCHES_TOKEN = os.getenv("RC_API_KEY")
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
    now = datetime.now(TZ)

    for ve in cal.walk("VEVENT"):
        # Looking for key phrase involving "Welcome Talks & Meet and Greets"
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
    now = datetime.now(TZ)
    occurrences = []

    # First sequence: Jan -> May, first Monday of Jan, every 6 weeks
    year = now.year
    jan_first = datetime(year, 1, 1, tzinfo=TZ)
    first_monday = jan_first + timedelta(days=(0 - jan_first.weekday()) % 7)
    d = first_monday
    while d.month <= 5:
        occurrences.append(d)
        d += timedelta(weeks=6)

    # Second sequence: mid-May -> Dec, starting 3rd week of May
    may_start = datetime(year, 5, 15, tzinfo=TZ)
    first_monday_after_may_start = may_start + timedelta(days=(0 - may_start.weekday()) % 7)
    d = first_monday_after_may_start
    while d.year == year:
        occurrences.append(d)
        d += timedelta(weeks=6)

    # Only future or recent past
    occurrences = [d for d in occurrences if d >= now - timedelta(days=7)]
    occurrences.sort()
    return occurrences


def is_time_to_notify():
    # Trigger notification in Zulip 2 days after batch welcome date
    next_batch_date = None
    upcoming_batch = get_most_recent_batch()

    if upcoming_batch:
        next_batch_date = upcoming_batch["start_date"]
    else:
        log_info("Nothing from RC API found, falling back to ICS events")
        upcoming_ics = get_upcoming_from_ics()

        if upcoming_ics:
            next_batch_date = upcoming_ics[0]
        else:
            log_info("No ICS events found, falling back to cadence")
            upcoming_cadence = get_upcoming_from_cadence()

            if upcoming_cadence:
                next_batch_date = upcoming_cadence[0]
            else:
                log_info("No upcoming event found")
                return False

    log_info(f"Closest occurrence: {next_batch_date.isoformat()}")

    # No need for min / hour granularity since systemd .timer takes care of it
    today = datetime.now(TZ).date()
    target_day = (next_batch_date + timedelta(days=2)).date()
    return today == target_day




###############################################################################
##  ALTERNATIVE APPROACH WITH BATCHES ENDPOINT                               ##
##  (noting that this requires authentication)                               ##
###############################################################################


def get_most_recent_batch():
    headers = {
        "Authorization": f"Bearer {BATCHES_TOKEN}",
        "Accept": "application/json"
    }
    try:
        resp = requests.get(url=BATCHES_URL, headers=headers)
        resp.raise_for_status()
        events = resp.json()
    except Exception as e:
        print(f"Error fetching events: {e}")
        return None

    # NOTE: The RC API Wiki states that "future batches are not included", & that data
    # are returned with "the most recent batch first", so this is just a safety check
    most_recent = None
    for ev in events:
        start_str = ev.get("start_date")
        name = ev.get("name")
        if not start_str or not name:
            continue
        try:
            start_dt = datetime.fromisoformat(start_str).replace(tzinfo=TZ)
        except Exception:
            continue

        # Grab the event with the latest start_date
        if most_recent is None or start_dt > most_recent["start_date"]:
            # Ignore future batches
            today_dt = datetime.now(TZ)
            if today_dt < start_dt:
                continue 

            most_recent = {
                "name": name,
                "start_date": start_dt
            }

    return most_recent


