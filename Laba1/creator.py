from datetime import datetime

from domain import Patient


class Creator:
    @staticmethod
    def create(passport: str, name: str, birth_date: datetime, phone: str, temperature: float) -> Patient | None:

        return Patient(
            passport=passport,
            name=name,
            birth_date=birth_date,
            phone=phone,
            temperature=temperature
        )

