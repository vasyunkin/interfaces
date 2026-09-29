import re
from datetime import datetime


class Validator:
    @staticmethod
    def validate_passport(passport: str) -> None:
        pattern = r"\d{2} \d{2}-\d{6}"

        if not re.fullmatch(pattern, passport):
            raise ValidationError("Неверный формат данных")

    @staticmethod
    def validate_date(date_str: str) -> None:
        pattern = r"\d{4}-\d{2}-\d{2}"

        if not re.fullmatch(pattern, date_str):
            raise ValidationError("Неверный формат данных")

        year, month, day = map(int, date_str.split("-"))

        if year > 2026:
            raise ValidationError("Неверный формат данных")

        try:
            datetime(year, month, day)
        except ValueError:
            raise ValidationError("Неверный формат данных")

    @staticmethod
    def validate_phone(phone: str) -> None:
        pattern1 = r"\+\d\(\d{3}\) \d{3}-\d{2}-\d{2}"
        pattern2 = r"\d\(\d{3}\) \d{3}-\d{4}"

        if not re.fullmatch(pattern1, phone) and not re.fullmatch(pattern2, phone):
            raise ValidationError("Неверный формат данных")

    @staticmethod
    def validate_temperature(temperature: str) -> None:
        pattern = r"\d{2}\.\d{2}"

        if not re.fullmatch(pattern, temperature):
            raise ValidationError("Неверный формат данных")


class ValidationError(Exception):
    pass