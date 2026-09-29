import re

from domain import Point, Line, Circle


def parse_point(text: str):
    pattern = (
        r"^\s*Point\s*\(\s*"
        r"(-?\d+(?:\.\d+)?)\s*,\s*"
        r"(-?\d+(?:\.\d+)?)"
        r"\s*\)\s*$"
    )

    match = re.match(pattern, text)

    if not match:
        return None, "Некорректный формат Point"

    try:
        x = float(match.group(1))
        y = float(match.group(2))

        return Point(x, y), None

    except ValueError:
        return None, "Некорректные координаты Point"


def parse_line(text: str):
    pattern = (
        r"^\s*Line\s*\(\s*"
        r"Point\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)"
        r"\s*,\s*"
        r"Point\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)"
        r"\s*\)\s*$"
    )

    match = re.match(pattern, text)

    if not match:
        return None, "Некорректный формат Line"

    try:
        x1 = float(match.group(1))
        y1 = float(match.group(2))
        x2 = float(match.group(3))
        y2 = float(match.group(4))

        return Line(
            start=Point(x1, y1),
            end=Point(x2, y2)
        ), None

    except ValueError:
        return None, "Некорректные координаты Line"


def parse_circle(text: str):
    pattern = (
        r"^\s*Circle\s*\(\s*"
        r"Point\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)"
        r"\s*,\s*(-?\d+(?:\.\d+)?)\s*"
        r"\)\s*$"
    )

    match = re.match(pattern, text)

    if not match:
        return None, "Некорректный формат Circle"

    try:
        x = float(match.group(1))
        y = float(match.group(2))
        radius = float(match.group(3))

        if radius < 0:
            return None, "Радиус Circle не может быть отрицательным"

        return Circle(
            center=Point(x, y),
            radius=radius
        ), None

    except ValueError:
        return None, "Некорректные данные Circle"


def parse_object(text: str):
    text = text.strip()

    if text.startswith("Point"):
        return parse_point(text)

    if text.startswith("Line"):
        return parse_line(text)

    if text.startswith("Circle"):
        return parse_circle(text)

    return None, "Неизвестный тип объекта"