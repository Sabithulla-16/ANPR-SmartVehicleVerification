import pandas as pd
from pathlib import Path
from reports.vehicle_history_report import generate_vehicle_history_report

CSV_PATH = "data/detections.csv"


if not Path(CSV_PATH).exists():

    print("detections.csv not found")
    exit()


plate = input(
    "Enter Vehicle Number: "
).upper().strip()


df = pd.read_csv(CSV_PATH)

matches = df[

    df["plate"]
    .str.upper()
    == plate

]


if len(matches) == 0:

    print("\nVehicle not found")

    exit()


print("\n" + "=" * 50)

print(
    "VEHICLE FOUND"
)

print("=" * 50)

latest = matches.iloc[-1]

print(
    "Plate:",
    plate
)

print(
    "State:",
    latest["state"]
)

print(
    "RTO:",
    latest["rto"]
)

print(
    "District:",
    latest["district"]
)

print(
    "Watchlist:",
    latest.get(
        "watchlist",
        False
    )
)

print(
    "Detections:",
    len(matches)
)

print(
    "First Seen:",
    matches.iloc[0]["timestamp"]
)

print(
    "Last Seen:",
    matches.iloc[-1]["timestamp"]
)

print(
    "Highest Confidence:",
    round(
        matches["confidence"].max(),
        2
    )
)

print("=" * 50)

generate_vehicle_history_report(
    plate
)