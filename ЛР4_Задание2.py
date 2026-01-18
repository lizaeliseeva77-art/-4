# TODO импортировать необходимые молули
import csv
import json
INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    data = []

    # Читаем CSV-файл
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csv_file:
        # Создаём reader с разделителем ',' (по умолчанию)
        csv_reader = csv.DictReader(csv_file, delimiter=',')

        # Каждая строка автоматически преобразуется в словарь
        # где ключи — заголовки столбцов, значения — данные строки
        for row in csv_reader:
            data.append(row)

    # Записываем в JSON-файл с отступами 4 пробела
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, ensure_ascii=False, indent=4)
if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
