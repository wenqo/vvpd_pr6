"""Практическая работа №4. Работа с двумерными массивами (вариант 16)."""
import numpy as np


def read_int(num, min_value=None):
    """Запрашивает целое число, пока пользователь не введёт корректное."""
    while True:
        text = input(num).strip()
        try:
            value = int(text)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        return value


def input_size():
    """Ввод размера массива. Возвращает кортеж (высота, ширина)."""
    width = read_int("Введите количество элементов по ширине (столбцов): ", 1)
    height = read_int("Введите количество элементов по высоте (строк): ", 1)
    print(f"Размер массива установлен: {height} x {width} (строк x столбцов).")
    return height, width


def is_empty_array(array):
    """Проверяет, пуст ли массив (None или без элементов)."""
    return array is None or array.size == 0


def create_array(size, array):
    """Создание массива."""
    if size is None:
        print("Сначала задайте размер массива (пункт 1).")
        return array
    height, width = size
    while True:
        print()
        print("--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите вариант: ").strip()
        if choice == "1":
            new_array = np.zeros((height, width), dtype=int)
            for i in range(height):
                for j in range(width):
                    new_array[i, j] = read_int(f"Элемент [{i}][{j}]: ")
            print("Массив создан вручную.")
            return new_array
        elif choice == "2":
            print("Массив создан автоматически (случайные числа от 0 до 100).")
            return np.random.randint(0, 101, size=(height, width))
        elif choice == "3":
            # Исправление бага 2: при отмене возвращаем текущий массив, не сбрасывая его
            return array
        else:
            print("Ошибка: выберите пункт от 1 до 3.")


def show_array(array):
    """Просмотр созданного массива."""
    # Исправление бага 4: проверяем не только на None, но и на пустой массив
    if is_empty_array(array):
        print("Массив ещё не создан или пуст (пункты 1 и 2).")
        return
    print("Созданный массив:")
    print(array)


def save_matrix_to_file(array):
    """Сохранение матрицы в текстовый файл."""
    if is_empty_array(array):
        print("Массив ещё не создан или пуст — нечего сохранять.")
        return
    filename = input("Введите имя файла для сохранения (например, matrix.txt): ").strip()
    if not filename:
        filename = "matrix.txt"
    if not filename.endswith(".txt"):
        filename += ".txt"
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Размерность: {array.shape[0]}x{array.shape[1]}\n")
            for row in array:
                f.write(" ".join(str(x) for x in row) + "\n")
        print(f"Матрица успешно сохранена в файл: {filename}")
    except OSError as e:
        print(f"Ошибка при сохранении файла: {e}")


# ===== функции (новые добавляются ниже) =====

def sum_odd_indices(a):
    """Сумма элементов, у которых оба индекса нечётные."""
    print(f"Сумма: {a[1::2, 1::2].sum()}")

def sums_rows_and_columns(a):
    """Сумма элементов каждой строки и каждого столбца."""
    for i, s in enumerate(a.sum(axis=1)):
        print(f"Сумма строки {i}: {s}")
    for j, s in enumerate(a.sum(axis=0)):
        print(f"Сумма столбца {j}: {s}")

def sum_above_diagonal(a):
    """Сумма элементов выше главной диагонали."""
    print(f"Сумма: {np.triu(a, k=1).sum()}")

def count_negative_below_diagonal(a):
    """Количество отрицательных элементов ниже главной диагонали."""
    print(f"Количество: {np.sum(np.tril(a, k=-1) < 0)}")

def swap_first_last_column(a):
    """Поменять местами первый и последний столбец."""
    a[:, [0, -1]] = a[:, [-1, 0]]
    print(a)

# ===== конец функций =====

def run_functions(array):
    """Выполнение функций."""
    if is_empty_array(array):
        print("Массив ещё не создан или пуст (пункты 1 и 2).")
        return
    functions = [
        ("a", "Сумма элементов, у которых оба индекса нечётные", sum_odd_indices),
        ("б", "Сумма элементов каждого столбца и каждой строки", sums_rows_and_columns),
        ("в", "Сумма элементов выше главной диагонали", sum_above_diagonal),
        ("г", "Количество отрицательных элементов ниже главной диагонали", count_negative_below_diagonal),
        ("д", "Поменять местами первый и последний столбец", swap_first_last_column)
    ]
    while True:
        print()
        print("--- Функции ---")
        for letter, title, _ in functions:
            print(f"({letter}) {title}")
        print("(0) Назад")
        choice = input("Выберите функцию (букву или номер): ").strip().lower()
        if choice == "0":
            return
        for number, (letter, title, func) in enumerate(functions, start=1):
            if choice in (letter, str(number)):
                print()
                print(f"Результат функции ({letter}) {title}:")
                func(array.copy())
                break
        else:
            print("Ошибка: такой функции нет.")


def main():
    size = None
    array = None
    while True:
        print()
        print("===== МЕНЮ =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Сохранить массив в файл")  # НОВЫЙ ПУНКТ
        print("6. Выход")                     # СДВИНУЛИ НОМЕР
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            size = input_size()
            array = None  # при смене размера старый массив сбрасываем
        elif choice == "2":
            array = create_array(size, array)
        elif choice == "3":
            show_array(array)
        elif choice == "4":
            run_functions(array)
        elif choice == "5":
            save_matrix_to_file(array)
        elif choice == "6":
            print("Работа программы завершена.")
            break
        else:
            print("Ошибка: выберите пункт от 1 до 6.")


if __name__ == "__main__":
    main()