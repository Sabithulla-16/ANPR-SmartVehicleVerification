import json
from pathlib import Path

WATCHLIST_FILE = "data/watchlist.json"


def load_watchlist():

    if not Path(
        WATCHLIST_FILE
    ).exists():

        return {}

    try:

        with open(
            WATCHLIST_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    except Exception:

        return {}


def get_watchlist_reason(
    plate
):

    data = load_watchlist()

    if plate not in data:

        return None

    return data[plate].get(
        "reason"
    )