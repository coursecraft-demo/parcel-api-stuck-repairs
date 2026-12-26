from parcel.estimates import delivery_date


def test_delivery_date():
    assert delivery_date("2026-12-01", 3) == "2026-12-04"
