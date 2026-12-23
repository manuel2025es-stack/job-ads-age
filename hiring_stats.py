"""Hiring figures from public company job boards on Greenhouse and Ashby.

Usage: python hiring_stats.py greenhouse:stripe ashby:ramp
Needs Python 3.11 or newer. No packages to install.
"""

from __future__ import annotations

import json
import statistics
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import UTC, datetime

URLS = {
    "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs",
    "ashby": "https://api.ashbyhq.com/posting-api/job-board/{}",
}
DATE_FIELDS = {"greenhouse": "first_published", "ashby": "publishedAt"}
PAUSE_SECS = 1.0


@dataclass(frozen=True)
class Ad:
    title: str
    posted: datetime | None


def read_board(platform: str, company: str) -> list[Ad]:
    request = urllib.request.Request(
        URLS[platform].format(company), headers={"User-Agent": "hiring-stats/1.0"}
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        rows = json.load(response)["jobs"]
    return [Ad(row["title"], parse_date(row.get(DATE_FIELDS[platform]))) for row in rows]


def parse_date(text: str | None) -> datetime | None:
    return datetime.fromisoformat(text).astimezone(UTC) if text else None


def summary(ads: list[Ad], now: datetime) -> str:
    ages = [(now - ad.posted).days for ad in ads if ad.posted]
    if not ages:
        return f"{len(ads)} open ads, no dates"
    old = 100 * sum(age > 90 for age in ages) / len(ages)
    week = sum(age < 7 for age in ages)
    return (
        f"{len(ads)} open ads, median age {statistics.median(ages):.0f} days, "
        f"{old:.0f}% older than 90 days, {week} posted in the last 7 days"
    )


def main(boards: list[str]) -> int:
    if not boards:
        print(__doc__)
        return 2
    now = datetime.now(UTC)
    everything: list[Ad] = []
    for number, board in enumerate(boards):
        platform, _, company = board.partition(":")
        if platform not in URLS or not company:
            print(f"{board}: write it as greenhouse:company or ashby:company")
            continue
        if number:
            time.sleep(PAUSE_SECS)
        try:
            ads = read_board(platform, company)
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as exc:
            print(f"{board}: could not be read ({exc})")
            continue
        everything += ads
        print(f"{board}: {summary(ads, now)}")
    if len(boards) > 1 and everything:
        print(f"All: {summary(everything, now)}")
    return 0 if everything else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
