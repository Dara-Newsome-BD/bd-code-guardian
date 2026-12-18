from collections.abc import Iterable


def calculate_total(values: Iterable[float]) -> float:
    return sum(values)


def format_items(items: Iterable[object], separator: str = ", ") -> str:
    return separator.join(str(item) for item in items)
