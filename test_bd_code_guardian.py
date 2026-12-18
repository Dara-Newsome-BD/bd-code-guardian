from bd_code_guardian import calculate_total, format_items


def test_calculate_total():
    assert calculate_total([1, 2, 3]) == 6


def test_format_items():
    assert format_items(["red", "green"]) == "red, green"
