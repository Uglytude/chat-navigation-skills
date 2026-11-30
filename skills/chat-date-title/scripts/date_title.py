#!/usr/bin/env python3
"""Calculate a date-prefixed title without reading or modifying chat storage."""

import argparse
import json
import re
from datetime import date, datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def calculate_title(current_title, *, timezone, on_date=None, new_topic=None):
    if not isinstance(current_title, str):
        raise ValueError("Read the current title first; an unavailable title is not empty.")
    try:
        zone = ZoneInfo(timezone)
    except (ZoneInfoNotFoundError, ValueError, TypeError) as exc:
        raise ValueError("Provide a valid IANA timezone.") from exc
    try:
        today = date.fromisoformat(on_date) if on_date else datetime.now(zone).date()
    except (ValueError, TypeError) as exc:
        raise ValueError("The date must be an ISO calendar date, such as 2027-01-02.") from exc
    theme = current_title
    prefix = re.match(r"^([0-9]{6})_", current_title)
    if prefix:
        digits = prefix.group(1)
        try:
            date(2000 + int(digits[:2]), int(digits[2:4]), int(digits[4:6]))
        except ValueError:
            pass  # A six-digit project number is part of the original topic.
        else:
            theme = current_title[7:]
    if not theme.strip():
        if not isinstance(new_topic, str) or not new_topic.strip():
            raise ValueError("An untitled chat needs a topic from its first human request.")
        theme = new_topic.strip()
    title = today.strftime("%y%m%d") + "_" + theme
    return {
        "title": title,
        "changed": title != current_title,
        "date": today.isoformat(),
        "timezone": timezone,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current_title")
    parser.add_argument("--timezone", required=True)
    parser.add_argument("--date", dest="on_date")
    parser.add_argument("--new-topic")
    args = parser.parse_args()
    try:
        result = calculate_title(**vars(args))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
