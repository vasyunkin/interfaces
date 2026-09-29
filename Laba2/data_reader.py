from parse import parse_object

def read_objects(filename: str) -> list:
    """Читает объекты из файла. Некорректные строки пропускает."""
    objects = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                # Пустые строки игнорируем
                if not line:
                    continue

                obj = parse_object(line)

                if obj is not None:
                    objects.append(obj)

    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        raise SystemExit(1)

    except OSError as error:
        print(f"Ошибка при чтении файла: {error}")
        raise SystemExit(1)

    return objects
