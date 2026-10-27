# main.py
import random

matrix = None


def input_size():
    """Ввод количества строк и столбцов двумерного массива."""
    global matrix
    while True:
        try:
            h = int(input("Введите количество строк (высоту): "))
            w = int(input("Введите количество столбцов (ширину): "))
            if h <= 0 or w <= 0:
                print("Размеры массива должны быть положительными числами.")
                continue
            matrix = None  # Сброс старого массива при смене размеров
            return h, w
        except ValueError:
            print("Ошибка: введите целое положительное число.")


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
                row = []
                for j in range(w):
                    while True:
                        try:
                            val = int(input(f"Элемент под индексом [{i}][{j}]: "))
                            row.append(val)
                            break
                        except ValueError:
                            print("Ошибка: введите целое число.")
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
        print("Массив ещё не создан.")
        return
    print("\nТекущий массив:")
    for row in target:
        print(" ".join(f"{val:4}" for val in row))