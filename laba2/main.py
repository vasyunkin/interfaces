from dotenv import load_dotenv, set_key

import argparse

from data_reader import read_objects


ENV_FILE = ".env"
LOG_ENV_NAME = "LOG_FILE"


def get_log_path(log_argument: str | None):
    load_dotenv(ENV_FILE)

    if log_argument:
        set_key(
            ENV_FILE,
            LOG_ENV_NAME,
            log_argument
        )

        return log_argument

    from os import getenv

    return getenv(LOG_ENV_NAME)


def main():
    parser = argparse.ArgumentParser(
        description="Обработка списка геометрических объектов"
    )

    parser.add_argument(
        "-f",
        "--file",
        required=True,
        help="путь к входному файлу"
    )

    parser.add_argument(
        "-o",
        "--oper",
        required=True,
        choices=["print", "count"],
        help="операция: print или count"
    )

    parser.add_argument(
        "--log",
        "--l",
        required=False,
        help="записать ошибки в файл"
    )

    args = parser.parse_args()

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