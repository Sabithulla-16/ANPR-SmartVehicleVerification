import re
import json


class PlateParser:

    def __init__(self, db_path="rto_database.json"):

        with open(
            db_path,
            "r",
            encoding="utf-8"
        ) as f:

            self.rto_db = json.load(f)

        self.state_codes = sorted(
            {
                key[:2]
                for key in self.rto_db
            }
        )

    def clean(self, text):

        text = text.strip().upper()

        text = re.sub(
            r"[^A-Z0-9]",
            "",
            text
        )

        text = text.replace(
            "IND",
            ""
        )

        return text

    def parse(self, plate):

        plate = self.clean(
            plate
        )

        patterns = [

            r"^([A-Z]{2})([0-9]{2})([A-Z]{1,3})([0-9]{4})$",

            r"^([A-Z]{2})([0-9]{1})([A-Z]{1,3})([0-9]{4})$"
        ]

        for pattern in patterns:

            m = re.match(
                pattern,
                plate
            )

            if m:

                return {

                    "raw": plate,

                    "state_code": m.group(1),

                    "rto_code": m.group(2).zfill(2),

                    "series": m.group(3),

                    "number": m.group(4)
                }

        return None

    def validate(self, plate):

        parsed = self.parse(
            plate
        )

        if not parsed:

            return {

                "valid": False,

                "reason": "invalid_structure"
            }

        rto_key = (
            parsed["state_code"]
            + parsed["rto_code"]
        )

        if rto_key not in self.rto_db:

            return {

                "valid": False,

                "reason": "unknown_rto",

                "parsed": parsed
            }

        details = self.rto_db[
            rto_key
        ]

        return {

            "valid": True,

            "parsed": parsed,

            "details": details
        }

    def get_details(self, plate):

        result = self.validate(
            plate
        )

        if not result["valid"]:

            return {

                "valid": False,

                "reason":
                result.get(
                    "reason"
                ),

                "state_name": None,

                "office": None,

                "district": None,

                "series": None,

                "number": None,

                "lat": None,

                "lon": None
            }

        return {

            "valid": True,

            "plate": result["parsed"]["raw"],

            "state_code":
                result["details"]["state_code"],

            "state_name":
                result["details"]["state_name"],

            "rto_code":
                result["parsed"]["rto_code"],

            "office":
                result["details"]["office"],

            "district":
                result["details"]["district"],

            "series":
                result["parsed"]["series"],

            "number":
                result["parsed"]["number"],

            "lat":
                result["details"].get("lat"),

            "lon":
                result["details"].get("lon"),

            "map_url":
                result["details"].get("map_url")
        }