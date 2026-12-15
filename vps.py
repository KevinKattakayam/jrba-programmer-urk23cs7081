import csv

from models import Hub, make_parcel


# AI-assisted (ChatGPT), checked by me.
def load_bookings(path):
    hub = Hub("VPS")
    rejected = []

    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            line = reader.line_num

            if not row:
                continue

            if len(row) != 5:
                rejected.append({
                    "line": line,
                    "reason": "Expected 5 values"
                })
                continue

            parcel_id, sender, destination, weight, service = [
                value.strip() for value in row
            ]

            try:
                weight_kg = float(weight)
            except ValueError:
                rejected.append({
                    "line": line,
                    "reason": "Weight must be a number"
                })
                continue

            try:
                parcel = make_parcel(
                    parcel_id, sender, destination, weight_kg, service
                )
                hub.add(parcel)
            except ValueError as error:
                rejected.append({
                    "line": line,
                    "reason": str(error)
                })

    return hub, rejected
