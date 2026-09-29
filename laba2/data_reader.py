from parse import parse_object


def read_objects(filename: str, log_filename: str | None = None):
    objects = []

    try:
        with open(filename, "r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                obj, error = parse_object(line)

                if obj is not None:
                    objects.append(obj)
                    continue

                error_message = (
                    f"Строка {line_number}: {error}\n"
                    f"  Данные: {line}\n"
                )

                if log_filename:
                    write_log(log_filename, error_message)
                else:
                    print(error_message, end="")

    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        raise SystemExit(1)

    except OSError as error:
        print(f"Ошибка при чтении файла: {error}")
        raise SystemExit(1)

    return objects


def write_log(filename: str, message: str):
    try:
        with open(filename, "a", encoding="utf-8") as file:
            file.write(message)

    except OSError as error:
        print(f"Ошибка при записи в лог '{filename}': {error}")