import cv2
import re
from ultralytics import YOLO
from paddleocr import PaddleOCR
from plate_parser import PlateParser
from utils.ocr_intelligence import correct_plate

DEBUG_OCR = False

class PlateReader:

    def __init__(
        self,
        model_path,
        rto_db="data/rto_database.json"
    ):

        if DEBUG_OCR:

            print("Loading YOLO...")
        self.yolo = YOLO(model_path)

        if DEBUG_OCR:

            print("Loading OCR...")
        self.ocr = PaddleOCR(
            use_angle_cls=False,
            lang="en"
        )

        if DEBUG_OCR:

            print("Loading Parser...")
        self.parser = PlateParser(
            rto_db
        )

    def clean_text(
        self,
        text
    ):

        text = text.strip()

        text = text.upper()

        text = re.sub(
            r"[^A-Z0-9]",
            "",
            text
        )

        garbage = [
            "IND",
            "INDIA",
            "GOVT",
            "TEMP",
            "BHARAT",
            "VEHICLE"
        ]

        for word in garbage:

            text = text.replace(
                word,
                ""
            )

        return text

    def read_crop(
        self,
        crop
    ):

        gray = cv2.cvtColor(
            crop,
            cv2.COLOR_BGR2GRAY
        )

        gray = cv2.resize(
            gray,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC
        )

        if DEBUG_OCR:

            print("Running OCR")

        try:

            result = self.ocr.ocr(
                gray,
                cls=False
            )

        except Exception as e:

            print("OCR Error:", e)

            return "", 0

        if DEBUG_OCR:

            print("OCR Finished")

        predicted = ""

        total_conf = 0
        count = 0

        if result and result[0]:

            for line in result[0]:

                text = line[1][0]
                conf = line[1][1]

                if conf < 0.75:
                    continue

                predicted += text

                total_conf += conf
                count += 1

        predicted = self.clean_text(
            predicted
        )

        avg_conf = 0

        if count > 0:
            avg_conf = (
                total_conf / count
            ) * 100

        return predicted, round(
            avg_conf,
            2
        )

    def detect(
        self,
        image
    ):

        if DEBUG_OCR:

            print("Running YOLO...")

        results = self.yolo.track(
            image,
            conf=0.3,
            persist=True,
            tracker="bytetrack.yaml",
            verbose=False
        )

        if DEBUG_OCR:

            print("YOLO Finished")

        for result in results:

            if DEBUG_OCR:
                print(
                    "Boxes Found:",
                    len(result.boxes)
                )

        detections = []

        for result in results:

            for box in result.boxes:

                track_id = None

                if box.id is not None:

                    track_id = int(
                        box.id.item()
                    )

                if DEBUG_OCR:
                    print("Plate Detected")

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                crop = image[
                    y1:y2,
                    x1:x2
                ]

                if crop.size == 0:
                    continue

                plate_text, confidence = self.read_crop(
                    crop
                )

                raw_plate = plate_text

                plate_text = correct_plate(
                    plate_text
                )

                if raw_plate != plate_text:

                    if DEBUG_OCR:
                        print(
                            f"OCR FIX: "
                            f"{raw_plate}"
                            f" -> "
                            f"{plate_text}"
                        )

                if len(plate_text) < 8:
                    continue

                if not any(
                    c.isdigit()
                    for c in plate_text
                ):
                    continue

                details = self.parser.get_details(
                    plate_text
                )

                detections.append({

                    "bbox": (
                        x1,
                        y1,
                        x2,
                        y2
                    ),

                    "track_id": track_id,

                    "raw_plate": raw_plate,

                    "plate": plate_text,

                    "confidence": confidence,

                    "details": details
                })

        return detections