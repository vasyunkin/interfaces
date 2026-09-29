import argparse


parser = argparse.ArgumentParser()
parser.add_argument('--f', '--file', type=str, required=True)

args = parser.parse_args()

try:
    with open(args.file, 'r', encoding='utf-8') as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print(f"Ошибка: файл '{args.file}' не найден.")

print(args)