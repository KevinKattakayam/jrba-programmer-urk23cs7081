import math
import re


class InvalidStatusError(Exception):
    pass


# AI-assisted (ChatGPT), checked by me.
class Parcel:
    def __init__(self, parcel_id, sender, destination, weight_kg):
        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS[0-9]{4}", parcel_id):
            raise ValueError("Parcel ID must be VPS followed by four digits")

        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")

        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")

        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("Weight must be a number")

        if isinstance(weight_kg, float) and not math.isfinite(weight_kg):
            raise ValueError("Weight must be finite")

        if not 0 < weight_kg <= 30:
            raise ValueError("Weight must be greater than 0 and at most 30 kg")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        return max(1, math.ceil(self.weight_kg))
