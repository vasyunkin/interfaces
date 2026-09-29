import json


class File_Manager:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def save_to_file(self, patients):
        data = []

        for patient in patients:
            data.append({
                "passport": patient.passport,
                "name": patient.name,
                "birth_date": patient.birth_date.isoformat(),
                "phone": patient.phone,
                "temperature": patient.temperature
            })

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )