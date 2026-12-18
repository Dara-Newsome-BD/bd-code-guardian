from bd_code_guardian import calculate_total, divide_numbers, format_items


def test_calculate_total():
    assert calculate_total([1, 2, 3]) == 6


def test_format_items():
    assert format_items(["red", "green"]) == "red, green"


def test_divide_numbers():
    assert divide_numbers(10, 2) == 5
