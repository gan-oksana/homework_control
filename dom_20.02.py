import random

print("Our tasks:\n"
      "1 - save up for your phone\n"
      "2 - fibonacci\n"
      "3 - sum of all the numbers in the list\n"
      "4 - numbers in the list are unique\n"
      "5 - binary search algorithm\n"
      "6 - binary search algorithm using a shifted list\n"
      "7 - random matrix\n"
      "8 - vowels and consonants\n"
      "9 - N is simple\n"
      "10 - perfect numbers up to N\n"
      "11 - the Armstrong number\n"
      "12 - number of steps")


chosen_task = input("Choose task number: ")

if chosen_task == "1":

    N = int(input("Введите стоимость телефона: "))
    K = int(input("Введите сумму, которую Маша откладывает каждый день: "))

    total = 0
    day = 0

    while total < N:
        weekday = day % 7
        if weekday != 6:
            total += K
        day += 1


    print(f'Маша накопит нужную сумму за {day} дней.')

elif chosen_task == "2":

    N = 15
    a, b = 1, 1
    i = 0

    while i < N:
        a, b = b, a + b
        i += 1

    print("Последовательность чисел Фибоначчи:", )

elif chosen_task == "3":

    numbers = [5, 3, 8, 1, 2, 5, 6, 9, 0]

    total_sum = 0
    minimum = float('inf')
    maximum = float('-inf')

    for number in numbers:
        total_sum += number
        if number < minimum:
            minimum = number
        if number > maximum:
            maximum = number

    print("Сумма:", total_sum)
    print("Минимальный элемент:", minimum)
    print("Максимальный элемент:", maximum)

elif chosen_task == "4":

    numbers = [5, 3, 8, 1, 3, 6, 9, 0, 8]

    frequency = {}

    for number in numbers:
        if number in frequency:
            frequency[number] += 1
        else:
            frequency[number] = 1

    duplicates = {num: count for num, count in frequency.items() if count > 1}

    if not duplicates:
        print("Все числа в списке уникальны.")
    else:
        print("Не все числа уникальны.")
        print("Дублирующиеся элементы и их количество:")
        for num, count in duplicates.items():
            print(f"Число: {num}, Количество: {count}")


elif chosen_task == "5":

    sorted_numbers = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target_value = 7

    left, right = 0, len(sorted_numbers) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_value = sorted_numbers[mid]

        if mid_value == target_value:
            print(f"Элемент {target_value} найден на позиции {mid}.")
            break
        elif mid_value < target_value:
            left = mid + 1
        else:
            right = mid - 1
    else:
        print(f"Элемент {target_value} не найден в списке.")

elif chosen_task == "6":

    arr = [5, 6, 7, 1, 2, 3, 4]
    target = 5

    left = 0
    right = len(arr) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            result = mid
            break

        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1

    print("Индекс найденного элемента:", result)
    print("Элемент:", arr[result] if result != -1 else None)

elif chosen_task == "7":

    N = 4

    matrix = [[random.randint(0, 9) for _ in range(N)] for _ in range(N)]

    print("Матрица:")
    for row in matrix:
        print(row)

    sum_secondary = 0
    for i in range(N):
        j = N - 1 - i
        sum_secondary += matrix[i][j]

    print("Сумма побочной диагонали:", sum_secondary)

elif chosen_task == "8":

    line = input("Введите строку: ")
    gls = 0
    sogls = 0
    vse_gls = ["а", "е", "ё", "и", "о", "у", "ы", "э", "ю", "я"]
    for i in line:
        if i in vse_gls:
            gls += 1
        else:
            if i != " " or i != "." or i != ",":
                sogls += 1

    print(f"Гласных: {gls}\nСогласных: {sogls}")

elif chosen_task == "9":

    N = int(input("Введите число N: "))

    if N <= 1:
        print("No")
    else:
        is_prime = True
        i = 2
        while i * i <= N:
            if N % i == 0:
                is_prime = False
                break
            i += 1

        print("Yes" if is_prime else "No")

elif chosen_task == "10":

    N = int(input("Введите значение N: "))

    for num in range(1, N + 1):
        sum_of_divisors = 0
        for divisor in range(1, num):
            if num % divisor == 0:
                sum_of_divisors += divisor
        if sum_of_divisors == num:
            print(num)

elif chosen_task == "11":

    N = int(input("Введите число N: "))
    temp = N
    num_digits = len(str(N))
    sum_of_powers = 0

    while temp > 0:
        digit = temp % 10
        sum_of_powers += digit ** num_digits
        temp //= 10

    if sum_of_powers == N:
        print(f"{N} является числом Армстронга.")
    else:
        print(f"{N} не является числом Армстронга.")

elif chosen_task == "12":

        N = int(input("Введите число N: "))
        steps = 0

        while N != 1:
            if N % 2 == 0:
                N //= 2
            else:
                N = N * 3 + 1
            steps += 1

        print(f"Количество шагов: {steps}")

