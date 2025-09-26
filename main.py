# Минимум из двух чисел
def min_of_two():
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    if a < b:
        print("Меньшее число:", a)
    else:
        print("Меньшее число:", b)

# Четное или нечетное
def even_or_odd():
    x = int(input("Введите число: "))
    if x % 2 == 0:
        print("Число четное")
    else:
        print("Число нечетное")

# Сумма чисел от 1 до N
def sum_to_n():
    n = int(input("Введите число N: "))
    s = 0
    for i in range(1, n+1):
        s += i
    print("Сумма чисел от 1 до", n, "=", s)

# Таблица умножения
def multiplication_table():
    n = int(input("Введите число N: "))
    for i in range(1, 11):
        print(n, "*", i, "=", n * i)

# Факториал числа
def factorial():
    n = int(input("Введите число N: "))
    f = 1
    for i in range(1, n+1):
        f *= i
    print("Факториал числа", n, "=", f)

# Количество гласных
def count_vowels():
    s = input("Введите строку: ").lower()
    vowels = "aeiouаеёиоуыэюя"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    print("Количество гласных:", count)

# Разворот строки
def reverse_string():
    s = input("Введите строку: ")
    print("Строка наоборот:", s[::-1])

# Максимум в массиве
def max_in_array():
    arr = list(map(int, input("Введите массив чисел через пробел: ").split()))
    maximum = arr[0]
    for num in arr:
        if num > maximum:
            maximum = num
    print("Максимум:", maximum)

# Сумма элементов массива
def sum_of_array():
    arr = list(map(int, input("Введите массив чисел через пробел: ").split()))
    s = 0
    for num in arr:
        s += num
    print("Сумма элементов массива:", s)

# Поиск элемента в массиве
def search_in_array():
    arr = list(map(int, input("Введите массив чисел через пробел: ").split()))
    x = int(input("Введите число для поиска: "))
    found = False
    for num in arr:
        if num == x:
            found = True
            break
    if found:
        print("Число найдено")
    else:
        print("Число не найдено")


# --- Меню запуска ---
def main():
    while True:
        print("\nВыберите задание:")
        print("1 - Минимум из двух чисел")
        print("2 - Четное или нечетное")
        print("3 - Сумма чисел от 1 до N")
        print("4 - Таблица умножения")
        print("5 - Факториал числа")
        print("6 - Количество гласных")
        print("7 - Разворот строки")
        print("8 - Максимум в массиве")
        print("9 - Сумма элементов массива")
        print("10 - Поиск элемента в массиве")
        print("0 - Выход")

        choice = input("Введите номер: ")

        if choice == "1":
            min_of_two()
        elif choice == "2":
            even_or_odd()
        elif choice == "3":
            sum_to_n()
        elif choice == "4":
            multiplication_table()
        elif choice == "5":
            factorial()
        elif choice == "6":
            count_vowels()
        elif choice == "7":
            reverse_string()
        elif choice == "8":
            max_in_array()
        elif choice == "9":
            sum_of_array()
        elif choice == "10":
            search_in_array()
        elif choice == "0":
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()
