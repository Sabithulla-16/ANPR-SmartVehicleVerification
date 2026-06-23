import cv2
import time
import json
import csv
import os
import webbrowser
from pathlib import Path

from reports.report_generator import generate_report
from datetime import datetime

from utils.plate_reader import PlateReader
from utils.map_viewer import open_osm
from utils.watchlist_manager import get_watchlist_reason
from utils.evidence_manager import save_evidence
from draw_result import draw_plate_results
from dashboard.analytics import generate_dashboard

MODEL_PATH = "models/best.pt"

reader = PlateReader(MODEL_PATH)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

last_detect_time = 0
cached_results = []
history = []

seen_plates = {}
csv_logged = {}
watchlist_alerted = {}
watchlist_report_opened = {}

track_memory = {}
track_last_seen = {}

DEBUG_TRACK = False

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

os.makedirs(
    "data",
    exist_ok=True
)

csv_file = open(
    "data/detections.csv",
    "a",
    newline="",
    encoding="utf-8"
)

csv_writer = csv.writer(
    csv_file
)

if csv_file.tell() == 0:

    csv_writer.writerow([
        "timestamp",
        "plate",
        "state",
        "rto",
        "district",
        "confidence",
        "watchlist"
    ])

last_valid_detection = None

def get_best_plate(track_id):

    history = track_memory.get(
        track_id,
        []
    )

    if not history:
        return None

    scores = {}

    for item in history:

        plate = item["plate"]
        conf = item["confidence"]

        if plate not in scores:

            scores[plate] = {

                "count": 0,
                "conf": 0
            }

        scores[plate]["count"] += 1
        scores[plate]["conf"] += conf

    best_plate = max(

        scores,

        key=lambda p:
        (
            scores[p]["count"] * 10
            +
            (
                scores[p]["conf"]
                /
                scores[p]["count"]
            )
        )
    )

    return best_plate

while True:

    ret, frame = cap.read()

    if not ret:
        break

    current_time = time.time()

    # OCR every 0.5 sec instead of every frame
    if current_time - last_detect_time > 0.5:

        cached_results = reader.detect(frame)

        last_detect_time = current_time

        expired_tracks = []

        for tid, last_seen in track_last_seen.items():

            if current_time - last_seen > 30:

                expired_tracks.append(tid)

        for tid in expired_tracks:

            track_memory.pop(
                tid,
                None
            )

            track_last_seen.pop(
                tid,
                None
            )

        for result in cached_results:

            plate = result["plate"]

            if not plate:
                continue

            track_id = result.get(
                "track_id"
            )

            if track_id is not None:

                if track_id not in track_memory:

                    track_memory[track_id] = []

                if plate:

                    track_memory[track_id].append({

                        "plate": plate,

                        "confidence":
                        result.get(
                            "confidence",
                            0
                        )

                    })

                    track_memory[track_id] = (
                        track_memory[track_id][-10:]
                    )

                    track_last_seen[track_id] = time.time()

                    best_plate = get_best_plate(
                        track_id
                    )

                    if best_plate:

                        result["plate"] = best_plate
                        plate = best_plate

                        if DEBUG_TRACK:

                            print(
                                "TRACK:",
                                track_id,
                                "MEMORY:",
                                [
                                    x["plate"]
                                    for x in track_memory[track_id]
                                ]
                            )

            is_watchlist = (
                plate in WATCHLIST
            )

            if is_watchlist:

                now = time.time()

                if (
                    plate not in watchlist_alerted
                    or
                    now - watchlist_alerted[plate] > 60
                ):

                    watchlist_alerted[plate] = now

                    reason = get_watchlist_reason(
                        plate
                    )

                    print(
                        f"\n🚨 WATCHLIST VEHICLE DETECTED"
                    )

                    print(
                        f"Plate : {plate}"
                    )

                    print(
                        f"Reason: {reason}"
                    )

                    os.makedirs(
                        "captures",
                        exist_ok=True
                    )

                    watchlist_img = datetime.now().strftime(
                        "captures/WATCHLIST_%Y%m%d_%H%M%S.jpg"
                    )

                    cv2.imwrite(
                        watchlist_img,
                        frame
                    )

                    result["details"]["watchlist_reason"] = (
                        get_watchlist_reason(
                            plate
                        )
                    )

                    report_path = generate_report(

                        details=result["details"],

                        confidence=result["confidence"],

                        image_path=watchlist_img,

                        watchlist=True

                    )

                    now = time.time()

                    if (
                        plate not in watchlist_report_opened
                        or
                        now - watchlist_report_opened[plate] > 300
                    ):

                        webbrowser.open(

                            Path(report_path)
                            .resolve()
                            .as_uri()

                        )

                        watchlist_report_opened[plate] = now

            now = time.time()

            if (
                plate not in seen_plates
                or
                now - seen_plates[plate] > 10
            ):

                seen_plates[plate] = now

                history.append({

                    "time": datetime.now().strftime(
                        "%H:%M:%S"
                    ),

                    "plate": plate,

                    "confidence":
                        result.get(
                            "confidence",
                            0
                        ),

                    "watchlist": is_watchlist
                })

                history = history[-10:]

                details = result["details"]

                if details.get("valid"):

                    last_valid_detection = {

                        "details": details,

                        "confidence": result.get(
                            "confidence",
                            0
                        ),

                        "frame": frame.copy(),

                        "watchlist": is_watchlist
                    }

                if details.get("valid"):

                    now = time.time()

                    if (
                        plate not in csv_logged
                        or
                        now - csv_logged[plate] > 10
                    ):

                        csv_logged[plate] = now

                        try:

                            csv_writer.writerow([

                                datetime.now(),

                                plate,

                                details["state_name"],

                                details["office"],

                                details["district"],

                                result.get(
                                    "confidence",
                                    0
                                ),

                                plate in WATCHLIST

                            ])
                    
                            csv_file.flush()

                        except Exception as e:

                            print(
                                "CSV Error:",
                                e
                            )

                        try:

                            save_evidence(
                                plate=plate,
                                details=details,
                                frame=frame,
                                confidence=result.get("confidence", 0),
                                watchlist=is_watchlist
                            )

                        except Exception as e:

                            print(
                                "Evidence Save Error:",
                                e
                            )

    display = frame.copy()

    if cached_results:

        for result in cached_results:

            result["watchlist"] = (
                result["plate"]
                in WATCHLIST
            )

            result["watchlist_reason"] = (

                get_watchlist_reason(
                    result["plate"]
                )

                if result["watchlist"]

                else None

            )

        display = draw_plate_results(
            display,
            cached_results,
            webcam=True
        )

    y = 30

    cv2.putText(
        display,
        "Recent Detections",
        (20, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    y += 30

    for item in reversed(history):

        text = (
            f"{item['time']} | "
            f"{item['plate']} | "
            f"{item['confidence']}%"
        )

        cv2.putText(
            display,
            text,
            (20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255,255,255),
            1
        )

        y += 25

    cv2.imshow(
        "Smart Vehicle Verification",
        display
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):

        os.makedirs(
            "captures",
            exist_ok=True
        )

        filename = datetime.now().strftime(
            "captures/%Y%m%d_%H%M%S.jpg"
        )

        cv2.imwrite(
            filename,
            display
        )

        print(
            "Saved:",
            filename
        )

    elif key == ord("d"):

        print(
            "Opening Analytics Dashboard..."
        )

        generate_dashboard()

    elif key == ord("m"):

        if (
            last_valid_detection
            and
            last_valid_detection["details"].get("lat")
        ):

            print(
                "Opening OpenStreetMap..."
            )

            open_osm(

                last_valid_detection["details"]["lat"],

                last_valid_detection["details"]["lon"]

            )

        else:

            print(
                "No location available"
            )

    elif key == ord("r"):

        if not last_valid_detection:

            print(
                "No valid vehicle detected yet"
            )

        else:

            os.makedirs(
                "captures",
                exist_ok=True
            )

            image_path = (
                "captures/latest_report.jpg"
            )

            cv2.imwrite(

                image_path,

                last_valid_detection["frame"]

            )

            if last_valid_detection.get("watchlist"):

                last_valid_detection["details"]["watchlist_reason"] = (
                    get_watchlist_reason(
                        last_valid_detection["details"]["plate"]
                    )
                )

            report_path = generate_report(

                details=
                last_valid_detection["details"],

                confidence=
                last_valid_detection["confidence"],

                image_path=
                image_path,

                watchlist=
                last_valid_detection.get("watchlist", False)

            )

            webbrowser.open(

                Path(report_path)

                .resolve()

                .as_uri()

            )

            print(

                "Report Generated:",

                report_path

            )

    elif key == 27:

        break

cap.release()
cv2.destroyAllWindows()
csv_file.close()