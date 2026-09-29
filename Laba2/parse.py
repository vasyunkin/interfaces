import re

from domain import Point, Line, Circle


def parse_point(text: str) -> Point | None:
    pattern = r"^\s*Point\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)\s*$"

    match = re.match(pattern, text)
    if not match:
        return None

    try:
        x = float(match.group(1))
        y = float(match.group(2))
        return Point(x, y)
    except ValueError:
        return None


def parse_line(text: str) -> Line | None:
    pattern = (
        r"^\s*Line\s*\(\s*"
        r"Point\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)"
        r"\s*,\s*"
        r"Point\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)"
        r"\s*\)\s*$"
    )

    match = re.match(pattern, text)
    if not match:
        return None

    try:
        x1 = float(match.group(1))
        y1 = float(match.group(2))
        x2 = float(match.group(3))
        y2 = float(match.group(4))

        return Line(
            start=Point(x1, y1),
            end=Point(x2, y2)
        )
    except ValueError:
        return None


def parse_circle(text: str) -> Circle | None:
    pattern = (
        r"^\s*Circle\s*\(\s*"
        r"Point\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)"
        r"\s*,\s*(-?\d+(?:\.\d+)?)\s*"
        r"\)\s*$"
    )

    match = re.match(pattern, text)
    if not match:
        return None

    try:
        x = float(match.group(1))
        y = float(match.group(2))
        radius = float(match.group(3))

        if radius < 0:
            return None

        return Circle(
            center=Point(x, y),
            radius=radius
        )
    except ValueError:
        return None


def parse_object(text: str):
    text = text.strip()

    if text.startswith("Point"):
        return parse_point(text)

    if text.startswith("Line"):
        return parse_line(text)

    if text.startswith("Circle"):
        return parse_circle(text)

    return None