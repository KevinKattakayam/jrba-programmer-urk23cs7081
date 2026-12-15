import argparse
import sys
from collections import Counter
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


# AI-assisted (ChatGPT), checked by me.
def summary(path):
    hub, rejected = load_bookings(path)
    counts = Counter(parcel.service for parcel in hub)

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(
        f"By service: express={counts['express']}, "
        f"fragile={counts['fragile']}, "
        f"standard={counts['standard']}"
    )


# AI-assisted (ChatGPT), checked by me.
def main(argv=None):
    parser = argparse.ArgumentParser(description="Vaigai Parcel Service")
    commands = parser.add_subparsers(dest="command", required=True)

    summary_parser = commands.add_parser("summary")
    summary_parser.add_argument("bookings")

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            summary(args.bookings)
    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
