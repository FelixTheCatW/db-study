import random
import string

from report.table import TableFormatter
from utils import colors


def test_table_format():
    data = [
        tuple(random.randint(0, 1000000) for _ in range(6)),
        tuple(random.random() * 1000 for _ in range(6)),
        tuple(
            "".join(random.choices(string.ascii_letters, k=random.randint(2, 12)))
            for _ in range(6)
        ),
        (1, 2, 3, 4, 5, 6),
        (1, 2, 3, 4, 5, 6),
        (1, 2, 3, 4, 5, 6),
    ]

    cols = ["раз", "два", "тридцать три", "четыре", "пять", "шесть"]
    print("\n")

    TableFormatter().with_highlight(
        lambda row: any(r % 2 == 0 for r in row)
    ).with_highlight_color(colors.green).print_data(data, cols)


def test_table_format_cols_less():
    data = [
        tuple(random.randint(0, 1000000) for _ in range(6)),
        tuple(random.random() * 1000 for _ in range(6)),
        tuple(
            "".join(random.choices(string.ascii_letters, k=random.randint(2, 12)))
            for _ in range(6)
        ),
    ]

    cols = ["раз", "два", "тридцать три", "четыре", "пять"]
    print("\n")

    TableFormatter().with_highlight(
        lambda row: any(r % 2 == 0 for r in row)
    ).with_highlight_color(colors.green).print_data(data, cols)


def test_table_format_cols_more():
    data = [
        tuple(random.randint(0, 1000000) for _ in range(6)),
        tuple(random.random() * 1000 for _ in range(6)),
        tuple(
            "".join(random.choices(string.ascii_letters, k=random.randint(2, 12)))
            for _ in range(6)
        ),
    ]

    cols = ["раз", "два", "тридцать три", "четыре", "пять", "шесть", "семь"]
    print("\n")

    TableFormatter().with_highlight(
        lambda row: any(r % 2 == 0 for r in row)
    ).with_highlight_color(colors.green).print_data(data, cols)

def test_table_format_cols_wide():
    data = [
        tuple(random.randint(0, 1000000) for _ in range(6)),
        tuple(random.random() * 1000 for _ in range(6)),
        tuple(
            "".join(random.choices(string.ascii_letters, k=random.randint(2, 20)))
            for _ in range(6)
        ),
        tuple(random.randint(0, 1000000) for _ in range(6)),
        tuple(random.random() * 1000 for _ in range(6)),
        tuple(
            "".join(random.choices(string.ascii_letters, k=random.randint(2, 20)))
            for _ in range(6)
        ),
        tuple(random.randint(0, 1000000) for _ in range(6)),
        tuple(random.random() * 1000 for _ in range(6)),
        tuple(
            "".join(random.choices(string.ascii_letters, k=random.randint(2, 20)))
            for _ in range(6)
        ),
    ]

    cols = ["раз", "два", "тридцать три", "четыре", "пять", "шесть", "семь"]
    print("\n")

    TableFormatter().with_highlight(
        lambda row: any(r % 2 == 0 for r in row)
    ).with_highlight_color(colors.green).print_data(data)

def test_unicode_length():
    s = "Anel María Teresa Iglesias Quesada"
    print(TableFormatter()._get_length(s), len(s))


def test_table_format_empty_data():
    data = []

    cols = ["раз", "два", "тридцать три", "четыре", "пять", "шесть", "семь"]
    print("\n")

    TableFormatter().with_highlight(
        lambda row: any(r % 2 == 0 for r in row)
    ).with_highlight_color(colors.green).print_data(data, cols)
