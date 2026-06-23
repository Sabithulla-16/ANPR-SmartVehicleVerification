import json
import cv2

from pathlib import Path
from datetime import datetime


def save_evidence(
    plate,
    details,
    frame,
    confidence,
    watchlist=False
):

    vehicle_dir = Path(
        "evidence"
    ) / plate

    vehicle_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    if watchlist:

        image_name = (
            f"WATCHLIST_{timestamp}_{confidence:.0f}.jpg"
        )

    else:

        image_name = (
            f"{timestamp}_{confidence:.0f}.jpg"
        )

    image_path = vehicle_dir / image_name

    success = cv2.imwrite(
        str(image_path),
        frame
    )

    if not success:

        print(
            "Failed to save evidence image"
        )

        return None

    metadata_path = (
        vehicle_dir
        /
        "metadata.json"
    )

    metadata = {

        "plate": plate,

        "state":
        details.get(
            "state_name"
        ),

        "district":
        details.get(
            "district"
        ),

        "rto":
        details.get(
            "office"
        ),

        "last_image": str(image_path),

        "watchlist":
        watchlist,

        "last_confidence":
        confidence,

        "last_seen":
        datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        ),

        "lat":
        details.get(
            "lat"
        ),

        "lon":
        details.get(
            "lon"
        )
    }

    if metadata_path.exists():

        try:

            old = json.loads(

                metadata_path.read_text(
                    encoding="utf-8"
                )

            )

            metadata["first_seen"] = old.get(
                "first_seen"
            )

            metadata["watchlist"] = (
                watchlist

                or

                old.get(
                    "watchlist",
                    False
                )

            )

            metadata["detections"] = (

                old.get(
                    "detections",
                    0
                ) + 1

            )

            metadata["best_confidence"] = max(
                confidence,

                old.get(
                    "best_confidence",
                    0
                )

            )

        except Exception:

            metadata["first_seen"] = (
                metadata["last_seen"]
            )

            metadata["detections"] = 1

            metadata["best_confidence"] = confidence

    else:

        metadata["first_seen"] = (
            metadata["last_seen"]
        )

        metadata["detections"] = 1

        metadata["best_confidence"] = confidence

    metadata_path.write_text(

        json.dumps(
            metadata,
            indent=4
        ),

        encoding="utf-8"

    )

    return str(image_path)