from parse import parse_object

def read_objects(filename: str, log_filename: str | None = None) -> list:
    objects = []

    log_file = None

    try:
        if log_filename:
            log_file = open(
                log_filename,
                "w",
                encoding="utf-8"
            )


        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                obj, error = parse_object(line)

                if obj is not None:
                    objects.append(obj)
                elif log_file is not None:
                    log_file.write(
                        f"Строка {line_number}: {error}\n"
                        f"  Данные: {line}\n"
                    )

    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        raise SystemExit(1)

    except OSError as error:
        print(f"Ошибка при чтении файла: {error}")
        raise SystemExit(1)

    finally:
        if log_file is not None:
            log_file.close()


    return objects
