import argparse
import os
import subprocess

from data_reader import read_objects


LOG_ENV_NAME = "LOG_FILE"

"""опасный код"""
# def get_log_path(log_argument: str | None):
#     if log_argument:
#         save_log_path(log_argument)
#         return log_argument
#
#     return os.getenv(LOG_ENV_NAME)
#
#
# def save_log_path(log_path: str):
#     subprocess.run(
#         ["setx", LOG_ENV_NAME, log_path],
#         check=True
#     )
#
#
# def clear_log_path():
#     subprocess.run(
#         ["setx", LOG_ENV_NAME, ""],
#         check=True
#     )


def main():
    parser = argparse.ArgumentParser(
        description="Обработка списка геометрических объектов"
    )

    parser.add_argument(
        "-f",
        "--file",
        required=False,
        help="путь к входному файлу"
    )

    parser.add_argument(
        "-o",
        "--oper",
        required=False,
        choices=["print", "count"],
        help="операция: print или count"
    )

    parser.add_argument(
        "-l",
        "--log",
        required=False,
        help="путь к файлу для записи ошибок"
    )

    parser.add_argument(
        "--clear-log",
        action="store_true",
        help="очистить сохранённый путь к log-файлу"
    )

    args = parser.parse_args()

    if args.clear_log:
        clear_log_path()
        print("Путь к log-файлу очищен.")
        return

    if not args.file or not args.oper:
        parser.error(
            "аргументы --file и --oper обязательны"
        )

    log_path = get_log_path(args.log)

    objects = read_objects(
        args.file,
        log_path
    )

    if args.oper == "print":
        for obj in objects:
            print(obj)

    elif args.oper == "count":
        print(len(objects))


if __name__ == "__main__":
    main()