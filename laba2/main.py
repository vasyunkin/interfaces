import argparse

from data_reader import read_objects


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
        "--l",
        "--log",
        required=False,
        help="записать вывод в файл"
    )

    args = parser.parse_args()

    objects = read_objects(args.file)



    if args.oper == "print":
        for obj in objects:
            print(obj)

    elif args.oper == "count":
        print(len(objects))


if __name__ == "__main__":
    main()