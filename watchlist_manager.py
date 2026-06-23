import json
from pathlib import Path
from datetime import datetime

WATCHLIST_FILE = "data/watchlist.json"


def load_watchlist():

    if not Path(WATCHLIST_FILE).exists():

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


def save_watchlist(data):

    Path("data").mkdir(
        exist_ok=True
    )

    with open(
        WATCHLIST_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )


def view_watchlist(data):

    print("\n" + "=" * 60)

    print("WATCHLIST VEHICLES")

    print("=" * 60)

    if not data:

        print("No vehicles found")

        return

    for plate, info in data.items():

        print(f"\nPlate     : {plate}")

        print(
            f"Reason    : {info['reason']}"
        )

        print(
            f"Added On  : {info['added_on']}"
        )


def add_vehicle(data):

    plate = input(
        "\nEnter Vehicle Number: "
    ).upper().strip()

    if not plate:

        return

    if plate in data:

        print(
            "Vehicle already exists"
        )

        return

    reason = input(
        "Enter Reason: "
    ).strip()

    data[plate] = {

        "reason": reason,

        "added_on":
        datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )

    }

    save_watchlist(data)

    print(
        "Vehicle added successfully"
    )


def remove_vehicle(data):

    plate = input(
        "\nEnter Vehicle Number: "
    ).upper().strip()

    if plate not in data:

        print(
            "Vehicle not found"
        )

        return

    del data[plate]

    save_watchlist(data)

    print(
        "Vehicle removed successfully"
    )


def search_vehicle(data):

    plate = input(
        "\nEnter Vehicle Number: "
    ).upper().strip()

    if plate not in data:

        print(
            "Vehicle not found"
        )

        return

    info = data[plate]

    print("\n" + "=" * 50)

    print(
        "WATCHLIST VEHICLE FOUND"
    )

    print("=" * 50)

    print(
        "Plate:",
        plate
    )

    print(
        "Reason:",
        info["reason"]
    )

    print(
        "Added On:",
        info["added_on"]
    )


while True:

    watchlist = load_watchlist()

    print("\n")

    print("=" * 60)

    print(
        "WATCHLIST MANAGER"
    )

    print("=" * 60)

    print("1. View Watchlist")

    print("2. Add Vehicle")

    print("3. Remove Vehicle")

    print("4. Search Vehicle")

    print("5. Exit")

    choice = input(
        "\nSelect Option: "
    )

    if choice == "1":

        view_watchlist(
            watchlist
        )

    elif choice == "2":

        add_vehicle(
            watchlist
        )

    elif choice == "3":

        remove_vehicle(
            watchlist
        )

    elif choice == "4":

        search_vehicle(
            watchlist
        )

    elif choice == "5":

        break

    else:

        print(
            "Invalid Option"
        )