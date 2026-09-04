"""Parsing of the --dN and --tN flags shared by create_trip.py and update_trip.py.

argparse has no native "any --dN" flag, so the days are declared up front.
Nine is the practical maximum for a trip, but --d99 is allowed: no day order
is enforced anywhere.

--dN takes a folder of source photos; --tN takes a single .fit or .gpx file,
since a day has one track but many photos.
"""

import argparse
from pathlib import Path

MAX_DAY = 99


def add_day_arguments(parser):
    parser.add_argument(
        "--force",
        action="store_true",
        help="reprocess photos and tracks already present, for a changed "
             "source or changed resize settings",
    )
    for day in range(1, MAX_DAY + 1):
        parser.add_argument(
            f"--d{day}",
            metavar="FOLDER",
            help=f"source photo folder for day {day}" if day <= 3
                 else argparse.SUPPRESS,
        )
    for day in range(1, MAX_DAY + 1):
        parser.add_argument(
            f"--t{day}",
            metavar="FILE",
            help=f"source .fit or .gpx track for day {day}" if day <= 3
                 else argparse.SUPPRESS,
        )


def _sources(args, prefix):
    return {
        day: Path(getattr(args, f"{prefix}{day}"))
        for day in range(1, MAX_DAY + 1)
        if getattr(args, f"{prefix}{day}", None)
    }


def day_sources(args):
    """{day number: source photo folder} for every --dN given."""
    return _sources(args, "d")


def track_sources(args):
    """{day number: source track file} for every --tN given."""
    return _sources(args, "t")
