import json
import pytest

import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out

# ---- my own tests below ----


def test_round_up_kg_minimum():
    assert billing.round_up_kg(0.2) == 1


def test_round_up_kg_whole_number():
    assert billing.round_up_kg(4) == 4


def test_round_up_kg_fractional_weight():
    assert billing.round_up_kg(4.1) == 5


def test_chargeable_weight_volumetric_higher():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5


def test_chargeable_weight_actual_higher():
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8


def test_chargeable_weight_equal():
    assert billing.chargeable_weight(2, 20, 25, 20) == 2


def test_parse_amount_with_commas():
    assert billing.parse_amount("Rs 1,250") == 1250


def test_parse_amount_with_spaces():
    assert billing.parse_amount(" 980 ") == 980


def test_parse_amount_large_value():
    assert billing.parse_amount("Rs 1,25,000") == 125000


def test_discount_below_threshold():
    assert billing.discount_percent(4999) == 0


def test_discount_first_threshold():
    assert billing.discount_percent(5000) == 5


def test_discount_below_upper_threshold():
    assert billing.discount_percent(19999) == 5


def test_discount_upper_threshold():
    assert billing.discount_percent(20000) == 10


def test_discount_above_upper_threshold():
    assert billing.discount_percent(25000) == 10


# AI-assisted (ChatGPT), checked by me.
def test_add_line_independent_invoices():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)

    assert first == [{"description": "Parcel VPS1001", "amount": 100}]
    assert second == [{"description": "Parcel VPS1002", "amount": 90}]
    assert first is not second


def test_add_line_existing_invoice():
    lines = [{"description": "First parcel", "amount": 100}]
    result = billing.add_line("Second parcel", 90, lines)

    assert result is lines
    assert result == [
        {"description": "First parcel", "amount": 100},
        {"description": "Second parcel", "amount": 90}
    ]


def test_add_line_empty_explicit_list():
    lines = []
    result = billing.add_line("Parcel", 150, lines)

    assert result is lines
    assert result == [{"description": "Parcel", "amount": 150}]


# AI-assisted (ChatGPT), checked by me.
def test_invoice_total_multiple_lines():
    lines = [
        {"description": "First parcel", "amount": 3000},
        {"description": "Second parcel", "amount": 2500}
    ]
    assert billing.invoice_total(lines) == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165
    }


# AI-assisted (ChatGPT), checked by me.
def test_invoice_total_single_line():
    lines = [{"description": "Parcel", "amount": 4000}]
    assert billing.invoice_total(lines) == {
        "subtotal": 4000,
        "discount": 0,
        "gst": 720,
        "total": 4720
    }


# AI-assisted (ChatGPT), checked by me.
def test_invoice_total_empty():
    assert billing.invoice_total([]) == {
        "subtotal": 0,
        "discount": 0,
        "gst": 0,
        "total": 0
    }


def test_binary_search_missing():
    assert algorithms.binary_search([3, 8, 15, 21], 10) == -1


def test_binary_search_empty():
    assert algorithms.binary_search([], 10) == -1


def test_merge_sort():
    values = [5, 2, 8, 2, 1]
    assert algorithms.merge_sort(values) == [1, 2, 2, 5, 8]
    assert values == [5, 2, 8, 2, 1]


# AI-assisted (ChatGPT), checked by me.
def test_merge_sort_key_is_stable():
    items = [("B", 2), ("A", 1), ("C", 2), ("D", 1)]
    result = algorithms.merge_sort(items, key=lambda item: item[1])

    assert result == [("A", 1), ("D", 1), ("B", 2), ("C", 2)]
    assert result is not items
    assert items == [("B", 2), ("A", 1), ("C", 2), ("D", 1)]


# AI-assisted (ChatGPT), checked by me.
def test_top_k_heaviest_orders_ties_and_limits_results():
    parcels = [("VPS1013", 12), ("VPS1002", 4),
               ("VPS1003", 12), ("VPS1012", 20)]

    assert algorithms.top_k_heaviest(parcels, 3) == [
        "VPS1012", "VPS1003", "VPS1013"
    ]
    assert parcels == [("VPS1013", 12), ("VPS1002", 4),
                       ("VPS1003", 12), ("VPS1012", 20)]


def test_find_duplicates():
    assert algorithms.find_duplicates([4, 2, 4, 3, 2]) == [2, 4]


def test_shortest_route():
    graph = algorithms.build_graph([
        ("A", "B", 10),
        ("A", "C", 2),
        ("C", "B", 3)
    ])
    assert algorithms.shortest_route(graph, "A", "B") == (
        5, ["A", "C", "B"]
    )


def test_shortest_route_disconnected():
    graph = algorithms.build_graph([
        ("A", "B", 10),
        ("C", "D", 20)
    ])
    assert algorithms.shortest_route(graph, "A", "D") == (None, [])


def test_express_parcel_charge():
    p = models.make_parcel("VPS1002", "Sender", "Madurai", 0.8, "express")
    assert p.charge() == 90


def test_fragile_parcel_charge():
    p = models.make_parcel("VPS1003", "Sender", "Karur", 12, "fragile")
    assert p.charge() == 305


def test_invalid_parcel_weight():
    with pytest.raises(ValueError):
        models.make_parcel("VPS1001", "Sender", "Madurai", 35, "standard")


def test_invalid_parcel_id():
    with pytest.raises(ValueError):
        models.make_parcel("VP1001", "Sender", "Madurai", 2, "standard")


def test_unknown_service():
    with pytest.raises(ValueError):
        models.make_parcel("VPS1001", "Sender", "Madurai", 2, "overnight")


# AI-assisted (ChatGPT), checked by me.
def test_duplicate_parcel_id():
    hub = models.Hub("Test Hub")
    original = models.make_parcel("VPS1001", "Sender", "Madurai", 2, "standard")
    duplicate = models.make_parcel("VPS1001", "Other", "Karur", 3, "express")
    hub.add(original)

    with pytest.raises(ValueError, match="Duplicate parcel id: VPS1001"):
        hub.add(duplicate)

    assert len(hub) == 1
    assert hub.find("VPS1001") is original


# AI-assisted (ChatGPT), checked by me.
def test_hub_status_counts_and_revenue():
    hub = models.Hub("Test Hub")
    standard = models.make_parcel("VPS1001", "A", "Madurai", 2.5, "standard")
    express = models.make_parcel("VPS1002", "B", "Karur", 0.8, "express")
    fragile = models.make_parcel("VPS1003", "C", "Madurai", 12, "fragile")
    for parcel in (standard, express, fragile):
        hub.add(parcel)

    assert hub.count_by_status() == {"BOOKED": 3}
    assert hub.total_revenue() == 495

    express.advance()
    express.mark_returned()
    assert hub.count_by_status() == {"BOOKED": 2, "RETURNED": 1}
    assert hub.total_revenue() == 405


# AI-assisted (ChatGPT), checked by me.
def test_invalid_status_transitions_preserve_history():
    parcel = models.make_parcel("VPS1004", "A", "Madurai", 1, "standard")
    with pytest.raises(models.InvalidStatusError):
        parcel.mark_returned()
    assert parcel.status == "BOOKED"
    assert parcel.history == ["BOOKED"]

    parcel.advance()
    parcel.mark_returned()
    history = parcel.history.copy()
    with pytest.raises(models.InvalidStatusError):
        parcel.advance()
    with pytest.raises(models.InvalidStatusError):
        parcel.mark_returned()
    assert parcel.status == "RETURNED"
    assert parcel.history == history

    delivered = models.make_parcel("VPS1005", "B", "Karur", 1, "express")
    for _ in range(3):
        delivered.advance()
    with pytest.raises(models.InvalidStatusError):
        delivered.mark_returned()
    with pytest.raises(models.InvalidStatusError):
        delivered.advance()
    assert delivered.status == "DELIVERED"
    assert delivered.history == ["BOOKED", "IN_TRANSIT",
                                 "OUT_FOR_DELIVERY", "DELIVERED"]


# AI-assisted (ChatGPT), checked by me.
def test_export_command(tmp_path, capsys):
    output = tmp_path / "reports" / "report.json"

    assert vps.main([
        "export", "data/bookings.csv", str(output)
    ]) == 0

    report = json.loads(output.read_text())

    assert set(report) == {"valid_count", "rejected", "total_charge", "parcels"}
    assert report["valid_count"] == 11
    assert report["total_charge"] == 2085
    assert len(report["rejected"]) == 7
    assert [row["line"] for row in report["rejected"]] == [
        5, 9, 10, 12, 13, 18, 20
    ]
    assert len(report["parcels"]) == 11
    assert [parcel["parcel_id"] for parcel in report["parcels"]] == [
        "VPS1001", "VPS1002", "VPS1003", "VPS1005", "VPS1006",
        "VPS1008", "VPS1011", "VPS1012", "VPS1013", "VPS1014", "VPS1016"
    ]
    expected_fields = {"parcel_id", "sender", "destination", "service",
                       "weight_kg", "charge"}
    assert all(set(parcel) == expected_fields for parcel in report["parcels"])
    assert report["parcels"][0] == {
        "parcel_id": "VPS1001", "sender": "Sri Ganesh Stores",
        "destination": "Madurai", "service": "standard",
        "weight_kg": 2.5, "charge": 100
    }
    assert capsys.readouterr().out == f"Wrote {output} (11 parcels)\n"


def test_summary_missing_file(capsys):
    assert vps.main(["summary", "missing.csv"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "Error: file not found: missing.csv\n"


def test_route_command(capsys):
    assert vps.main(["route", "Tiruchirappalli", "Madurai"]) == 0
    assert capsys.readouterr().out == (
        "Tiruchirappalli -> Dindigul -> Madurai (165 km)\n"
    )


def test_route_unknown_town(capsys):
    assert vps.main(["route", "Trichy", "Madurai"]) == 1
    assert capsys.readouterr().err == "Error: Unknown town: Trichy\n"


# AI-assisted (ChatGPT), checked by me.
def test_route_negative_distance(tmp_path, capsys):
    roads = tmp_path / "roads.csv"
    roads.write_text("from,to,km\nA,B,-5\n")

    assert vps.main([
        "route", "A", "B", "--roads", str(roads)
    ]) == 1

    assert capsys.readouterr().err == (
        "Error: Road distance cannot be negative\n"
    )


def test_load_bookings():
    hub, rejected = vps.load_bookings("data/bookings.csv")
    assert len(hub) == 11
    assert hub.total_revenue() == 2085
    assert [row["line"] for row in rejected] == [5, 9, 10, 12, 13, 18, 20]
