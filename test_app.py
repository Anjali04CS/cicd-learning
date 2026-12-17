from app import calculate_freight


def test_calculate_freight():
    assert calculate_freight(10, 50) == 500


def test_zero_weight():
    assert calculate_freight(0, 50) == 0