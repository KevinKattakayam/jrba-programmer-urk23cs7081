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

    def charge(self):
        raise NotImplementedError("Subclasses must implement charge")

    # AI-assisted (ChatGPT), checked by me.
    def advance(self):
        transitions = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED"
        }

        if self.status not in transitions:
            raise InvalidStatusError(f"Cannot advance from {self.status}")

        self.status = transitions[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(f"Cannot return from {self.status}")

        self.status = "RETURNED"
        self.history.append(self.status)

    # AI-assisted (ChatGPT), checked by me.
    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge()
        }

    def __repr__(self):
        return (f"{type(self).__name__}({self.parcel_id!r}, "
                f"{self.destination!r}, {self.weight_kg} kg, {self.status})")


class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25


# AI-assisted (ChatGPT), checked by me.
def make_parcel(parcel_id, sender, destination, weight_kg, service):
    classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel
    }

    service_name = service.strip().lower() if isinstance(service, str) else service

    if not isinstance(service_name, str) or service_name not in classes:
        raise ValueError(f"Unknown service: {service_name}")

    return classes[service_name](parcel_id, sender, destination, weight_kg)


# AI-assisted (ChatGPT), checked by me.
class Hub:
    def __init__(self, name):
        self.name = name
        self.parcels = {}

    def add(self, parcel):
        if parcel.parcel_id in self.parcels:
            raise ValueError(f"Duplicate parcel id: {parcel.parcel_id}")
        self.parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        return self.parcels.get(parcel_id)

    def parcels_for(self, destination):
        return [
            parcel for parcel in self.parcels.values()
            if parcel.destination == destination
        ]

    def count_by_status(self):
        counts = {}
        for parcel in self.parcels.values():
            counts[parcel.status] = counts.get(parcel.status, 0) + 1
        return counts

    def total_revenue(self):
        return sum(
            parcel.charge() for parcel in self.parcels.values()
            if parcel.status != "RETURNED"
        )

    def __len__(self):
        return len(self.parcels)

    def __iter__(self):
        return iter(self.parcels.values())
