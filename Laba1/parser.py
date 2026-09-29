from datetime import datetime

from validator import Validator


class Parser:
    @staticmethod
    def parse_date(date_str: str) -> datetime:
        Validator.validate_date(date_str)
        year, month, day = map(int, date_str.split("-"))
        return datetime(year, month, day)

    @staticmethod
    def parse_temperature(temp_str: str) -> float:
        Validator.validate_temperature(temp_str)
        return float(temp_str)

