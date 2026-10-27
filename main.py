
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
            