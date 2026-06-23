import cv2
import os
import json
import webbrowser

from datetime import datetime
from utils.plate_reader import PlateReader
from pathlib import Path
from utils.map_viewer import open_osm
from utils.watchlist_manager import get_watchlist_reason
from reports.report_generator import generate_report
from draw_result import draw_plate_results     # ← new visualisation helper

MODEL_PATH = "models/best.pt"

IMAGE_PATH = input("Enter image path: ").strip()

reader = PlateReader(MODEL_PATH)
try:

    with open(
        "data/watchlist.json",
        "r"
    ) as f:

        watchlist_data = json.load(f)

        WATCHLIST = set(
            watchlist_data.keys()
        )

except Exception:

    WATCHLIST = set()

img = cv2.imread(IMAGE_PATH)
if img is None:
    print("Image not found:", IMAGE_PATH)
    exit()

results = reader.detect(img)

if not results:

    print("No plates detected")

    cv2.imshow("Result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    exit()

for result in results:

    result["watchlist"] = (

        result["plate"]

        in WATCHLIST

    )

    if result["watchlist"]:

        reason = get_watchlist_reason(
            result["plate"]
        )

        print(
            "\n🚨 WATCHLIST VEHICLE FOUND"
        )

        print(
            "Plate:",
            result["plate"]
        )

        print(
            "Reason:",
            reason
        )

# ── draw HUD overlay ──────────────────────────────────────────────────────────
img = draw_plate_results(img, results)

# ── console summary ───────────────────────────────────────────────────────────

print("\n" + "=" * 60)

for r in results:

    details = r["details"]

    print("Plate :", r["plate"])

    if details.get("valid"):

        print(
            "State :",
            details["state_name"]
        )

        print(
            "RTO   :",
            details["office"]
        )

        print(
            "District :",
            details["district"]
        )

        print(
            "Series   :",
            details["series"]
        )

        print(
            "Number   :",
            details["number"]
        )

        print(
            "Confidence :",
            f"{r['confidence']}%"
        )

        if details.get("lat"):

            print(
                "Latitude  :",
                details["lat"]
            )

            print(
                "Longitude :",
                details["lon"]
            )

    else:

        print(
            "Status:",
            details.get(
                "reason",
                "Unknown"
            )
        )

    print("=" * 60)

# ── save & display ────────────────────────────────────────────────────────────
os.makedirs("outputs", exist_ok=True)
output_path = datetime.now().strftime(
    "outputs/result_%Y%m%d_%H%M%S.jpg"
)
cv2.imwrite(output_path, img)
report_generated = False

for result in results:

    details = result["details"]

    if details.get("valid"):

        details["watchlist_reason"] = (
            get_watchlist_reason(
                details["plate"]
            )
        )

        report_path = generate_report(

            details=details,

            confidence=result["confidence"],

            image_path=output_path,

            watchlist=result.get(
                "watchlist",
                False
            )

        )

        print(
            "\nReport Generated:",
            report_path
        )

        webbrowser.open(

            Path(report_path)

            .resolve()

            .as_uri()

        )

        report_generated = True

        break

print(
    "\nImage Saved:",
    output_path
)

if report_generated:

    print(
        "HTML Report:",
        report_path
    )

cv2.imshow("Result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
for result in results:

    details = result["details"]

    if details.get("lat"):

        open_map = input(
            "\nOpen OpenStreetMap? (y/n): "
        )

        if open_map.lower() == "y":

            open_osm(

                details["lat"],

                details["lon"]

            )

        break