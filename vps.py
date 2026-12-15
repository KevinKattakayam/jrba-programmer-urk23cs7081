import json
from pathlib import Path
import argparse
import sys
from collections import Counter
import csv

from algorithms import build_graph, shortest_route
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
def export(bookings_path, output_path):
    hub, rejected = load_bookings(bookings_path)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub]
    }

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print(f"Wrote {output_path} ({len(hub)} parcels)")


# AI-assisted (ChatGPT), checked by me.
def route(start, end, roads_path):
    with open(roads_path, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        rows = []

        for row in reader:
            if not row:
                continue
            town_a, town_b, km = row
            distance = int(km)
            if distance < 0:
                raise ValueError("Road distance cannot be negative")
            rows.append((town_a.strip(), town_b.strip(), distance))

    graph = build_graph(rows)
    distance, towns = shortest_route(graph, start, end)

    if distance is None:
        print(f"No route from {start} to {end}")
    else:
        print(f"{' -> '.join(towns)} ({distance} km)")


# AI-assisted (ChatGPT), checked by me.
def main(argv=None):
    parser = argparse.ArgumentParser(description="Vaigai Parcel Service")
    commands = parser.add_subparsers(dest="command", required=True)

    summary_parser = commands.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = commands.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    route_parser = commands.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument("--roads", default="data/roads.csv")

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            summary(args.bookings)
        elif args.command == "export":
            export(args.bookings, args.output)
        elif args.command == "route":
            route(args.start, args.end, args.roads)
    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1
    except (ValueError, OSError, csv.Error) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
