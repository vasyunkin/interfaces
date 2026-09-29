import json

from creator import Creator
from validator import Validator, ValidationError
from parser import Parser
from file_manager import File_Manager


def create_patient():
    print("\nСоздание пациента")

    while True:
        try:
            passport = input(
                "Введите паспорт (формат ss ss-nnnnnn): "
            )
            Validator.validate_passport(passport)
            break
        except ValidationError as e:
            print(e)

    name = input("Введите имя пациента: ")

    while True:
        try:
            date_str = input(
                "Введите дату рождения (формат yyyy-mm-dd): "
            )
            parsed_date = Parser.parse_date(date_str)
            break
        except ValidationError as e:
            print(e)

    while True:
        try:
            phone = input(
                "Введите телефон "
                "(формат +X(XXX) XXX-XX-XX или X(XXX) XXX-XXXX): "
            )
            Validator.validate_phone(phone)
            break
        except ValidationError as e:
            print(e)

    while True:
        try:
            temp_str = input(
                "Введите температуру (формат XX.XX): "
            )
            parsed_temp = Parser.parse_temperature(temp_str)
            break
        except ValidationError as e:
            print(e)

    return Creator.create(
        passport=passport,
        name=name,
        birth_date=parsed_date,
        phone=phone,
        temperature=parsed_temp
    )


if __name__ == "__main__":
    patients = []
    file_manager = File_Manager("data.json")

    while True:
        print("\nСписок пациентов:")

        if not patients:
            print("Список пуст.")
        else:
            for number, patient in enumerate(patients, start=1):
                print(f"{number}. {patient}")

        answer = input("\nДобавить нового пациента? (y/n): ").strip().lower()

        if answer == "y":
            patient = create_patient()
            patients.append(patient)
            print("\nПациент успешно создан!")

        elif answer == "n":
            data = [vars(patient) for patient in patients]

            with open("data.json", "w", encoding="utf-8") as file:
                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=4,
                    default=str
                )

            print("\nПрограмма завершена.")
            break

        else:
            print("Введите «да» или «нет».")