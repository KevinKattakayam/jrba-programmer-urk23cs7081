# Vaigai Parcel Service (VPS)

A Python command-line application for managing courier bookings, calculating parcel charges, finding shortest routes and generating JSON reports.

Developed for the JRBA Section 2 Software Programmer assessment.

## Requirements

- Python 3.10 or newer
- pytest

## Setup

Create and activate a virtual environment:

    python -m venv .venv
    source .venv/bin/activate

On Windows:

    .venv\Scripts\activate

Install the required dependency:

    python -m pip install -r requirements.txt

Run all commands from the repository root.

## Commands

| Command | Description | Exit codes |
|---|---|---|
| `python vps.py summary data/bookings.csv` | Displays valid bookings, rejected rows, total charge and service counts. | 0: success, 1: file error |
| `python vps.py export data/bookings.csv out/report.json` | Exports valid parcels, rejected rows and total charges to JSON. | 0: success, 1: file error |
| `python vps.py route Tiruchirappalli Madurai` | Finds the shortest route between two towns. | 0: route found or no route, 1: unknown town or file error |

A custom road file can be supplied using:

    python vps.py route Tiruchirappalli Madurai --roads data/roads.csv

Invalid command-line arguments return exit code 2.

## Benchmark

    python bench.py

Compares list membership, binary search and set membership.

## Tests

    python -m pytest -v

## Implementation

- algorithms.py: Searching, sorting, duplicate detection and shortest routes.
- models.py: Parcel classes, pricing, status transitions and hub management.
- vps.py: CSV parsing, booking summaries, JSON export and route commands.
- billing.py: Monthly billing calculations.
- COMPLEXITY.md: Algorithm time and space complexity.
- BUGS.md: Billing defects and their fixes.
