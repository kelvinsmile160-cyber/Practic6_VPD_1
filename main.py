# main.py
import copy
import random

matrix = None

MAX_SIZE = 20  # ограничение размера, чтобы ручной ввод и вывод оставались разумными
MSG_NO_MATRIX = "Массив ещё не создан. Сначала выполните пункты 1 и 2."


def read_int(prompt):
    """Запрашивает целое число, пока ввод не станет корректным."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")


def read_positive_int(prompt, max_value=None):
    """Запрашивает целое положительное число (не больше max_value, если задан)."""
    while True:
        value = read_int(prompt)
        if value <= 0:
            print("Ошибка: число должно быть положительным.")
            continue
        if max_value is not None and value > max_value:
            print(f"Ошибка: число не должно превышать {max_value}.")
            continue
        return value


def input_size():
    """Ввод количества строк и столбцов двумерного массива."""
    global matrix
    h = read_positive_int("Введите количество строк (высоту): ", MAX_SIZE)
    w = read_positive_int("Введите количество столбцов (ширину): ", MAX_SIZE)
    matrix = None  # Сброс старого массива при смене размеров
    return h, w


def create_matrix(h, w):
    """Создание массива вручную с показом индексов или автоматически случайными числами."""
    global matrix
    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически (случайные целые числа от 0 до 100)")
        print("3. Назад")
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            new_matrix = []
            for i in range(h):
                row = [read_int(f"Элемент под индексом [{i}][{j}]: ") for j in range(w)]
                new_matrix.append(row)
            matrix = new_matrix
            print("Массив успешно введён вручную.")
            break
        elif choice == "2":
            matrix = [[random.randint(0, 100) for _ in range(w)] for _ in range(h)]
            print("Массив успешно заполнен случайными числами от 0 до 100.")
            break
        elif choice == "3":
            break
        else:
            print("Неверный пункт, попробуйте снова.")


def print_matrix(mat=None):
    """Красивый табличный вывод массива на экран."""
    target = mat if mat is not None else matrix
    if target is None or len(target) == 0:
        print(MSG_NO_MATRIX)
        return
    print("\nТекущий массив:")
    for row in target:
        print(" ".join(f"{val:4}" for val in row))


# Функция 4: Сумма элементов, имеющих оба нечётных индекса
def sum_odd_index_elements():
    total = 0
    h = len(matrix)
    w = len(matrix[0])
    elements = []
    for i in range(1, h, 2):
        for j in range(1, w, 2):
            total += matrix[i][j]
            elements.append((i, j, matrix[i][j]))
    print(f"Элементы с обоими нечётными индексами [i, j, val]: {elements}")
    print(f"Сумма: {total}")


# Функция 6: Сумма элементов каждого столбца и строки
def print_row_col_sums():
    h = len(matrix)
    w = len(matrix[0])
    print("Суммы по строкам:")
    for i in range(h):
        print(f"  Строка {i}: {sum(matrix[i])}")
    print("Суммы по столбцам:")
    for j in range(w):
        col_sum = sum(matrix[i][j] for i in range(h))
        print(f"  Столбец {j}: {col_sum}")


# Функция 9: Сумма элементов выше главной диагонали
def sum_above_main_diagonal():
    h = len(matrix)
    w = len(matrix[0])
    total = 0
    elements = []
    for i in range(h):
        for j in range(i + 1, w):
            total += matrix[i][j]
            elements.append(matrix[i][j])
    print(f"Элементы выше главной диагонали: {elements}")
    print(f"Сумма: {total}")


# Функция 11: Количество отрицательных элементов ниже главной диагонали
def count_negatives_below_main_diagonal():
    h = len(matrix)
    w = len(matrix[0])
    count = 0
    elements = []
    for i in range(h):
        for j in range(min(i, w)):
            if matrix[i][j] < 0:
                count += 1
                elements.append((i, j, matrix[i][j]))
    print(f"Отрицательные элементы ниже главной диагонали: {elements}")
    print(f"Количество: {count}")


# Функция 19: Поменять местами первый и последний столбец
def swap_first_last_columns():
    h = len(matrix)
    w = len(matrix[0])
    if w < 2:
        print("В массиве меньше 2 столбцов. Обмен невозможен.")
        return
    modified = copy.deepcopy(matrix)
    for i in range(h):
        modified[i][0], modified[i][w - 1] = modified[i][w - 1], modified[i][0]
    print("Массив после замены первого и последнего столбца:")
    print_matrix(modified)


# (кириллица, латиница по порядку, название, функция)
FUNCTION_ITEMS = [
    ("а", "a", "Сумма элементов с обоими нечётными индексами (Задание 4)", sum_odd_index_elements),
    ("б", "b", "Сумма элементов каждого столбца и строки (Задание 6)", print_row_col_sums),
    ("в", "c", "Сумма элементов выше главной диагонали (Задание 9)", sum_above_main_diagonal),
    ("г", "d", "Количество отрицательных элементов ниже главной диагонали (Задание 11)", count_negatives_below_main_diagonal),
    ("д", "e", "Поменять местами первый и последний столбец (Задание 19)", swap_first_last_columns),
]
BACK_KEYS = ("е", "f")


def functions_menu():
    """Подменю выполнения функций (пункты а-д и «Назад»)."""
    if matrix is None:
        print(MSG_NO_MATRIX)
        return

    while True:
        print("\n--- Меню функций (Вариант 16) ---")
        for cyr, lat, label, _ in FUNCTION_ITEMS:
            print(f"{cyr} ({lat}). {label}")
        print(f"{BACK_KEYS[0]} ({BACK_KEYS[1]}). Назад")
        choice = input("Выберите подпункт (а-е или a-f): ").strip().lower()

        if choice in BACK_KEYS:
            break
        for cyr, lat, _, handler in FUNCTION_ITEMS:
            if choice in (cyr, lat):
                handler()
                break
        else:
            print("Неверный пункт. Выберите букву от а до е (или от a до f).")


def main():
    h, w = 0, 0
    while True:
        print("\n========== ГЛАВНОЕ МЕНЮ ==========")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт меню (1-5): ").strip()

        if choice == "1":
            h, w = input_size()
            print(f"Размерность установлена: {h} строк x {w} столбцов.")
        elif choice == "2":
            if h <= 0 or w <= 0:
                print("Сначала укажите размеры в пункте 1!")
            else:
                create_matrix(h, w)
        elif choice == "3":
            print_matrix()
        elif choice == "4":
            functions_menu()
        elif choice == "5":
            print("Выход из программы. До свидания!")
            break
        else:
            print("Неверный пункт. Введите число от 1 до 5.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nВыход из программы.")