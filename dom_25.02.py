

print("Our tasks:\n"
      "1 - minimum and maximum element\n"
      "2 - the sum of the matrix elements\n"
      "3 - multiplication of matrix elements\n"
      "4 - sums the elements of the matrix with the L-th row\n"
      "5 - the columns have at least one number in common\n")


chosen_task = input("Choose task number: ")

if chosen_task == "1":

    def find_min_max(matrix):
        if not matrix or not matrix[0]:
            print("Матрица пуста")
            return None, None

        min_value = float('inf')
        max_value = float('-inf')
        min_index = (-1, -1)
        max_index = (-1, -1)

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                value = matrix[i][j]
                if value < min_value:
                    min_value = value
                    min_index = (i, j)
                if value > max_value:
                    max_value = value
                    max_index = (i, j)

        print(f"Минимальный элемент: {min_value} на индексе {min_index}")
        print(f"Максимальный элемент: {max_value} на индексе {max_index}")

        return min_index, max_index


    matrix = [
        [3, 5, 1],
        [4, 2, 8],
        [6, 7, 9]
    ]

    find_min_max(matrix)

elif chosen_task == "2":

    def column_sums_and_percentages(matrix):
        if not matrix or not matrix[0]:
            return None

        total_sum = sum(sum(row) for row in matrix)

        if total_sum == 0:
            print("Общая сумма равна нулю, невозможно вычислить процент.")
            return None

        column_sums = [0] * len(matrix[0])

        for row in matrix:
            for j in range(len(row)):
                column_sums[j] += row[j]

        percentages = [(column_sum / total_sum) * 100 for column_sum in column_sums]

        for col_index, (col_sum, percentage) in enumerate(zip(column_sums, percentages)):
            print(f"Сумма элементов столбца {col_index}: {col_sum}, процент от общей суммы: {percentage:.2f}%")

        return column_sums, percentages


    matrix = [
        [3, 5, 1],
        [4, 2, 8],
        [6, 7, 9]
    ]

    column_sums_and_percentages(matrix)

elif chosen_task == "3":

    def multiply_with_column(matrix, k):
        if not matrix or not matrix[0]:
            print("Матрица пуста")
            return []

        if k < 0 or k >= len(matrix[0]):
            print("Индекс K вне диапазона")
            return []

        k_column = [row[k] for row in matrix]
        result_matrix = []

        for row in matrix:
            new_row = [value * k_column[i] for i, value in enumerate(row)]
            result_matrix.append(new_row)

        return result_matrix


    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    k = 1
    result = multiply_with_column(matrix, k)

    print("Результирующая матрица:")
    for row in result:
        print(row)

elif chosen_task == "4":

    def sum_with_row(matrix, l):
        if not matrix or not matrix[0]:
            print("Матрица пуста")
            return []

        if l < 0 or l >= len(matrix):
            print("Индекс L вне диапазона")
            return []

        l_row = matrix[l]
        result_matrix = []

        for row in matrix:
            new_row = [value + l_row[i] for i, value in enumerate(row)]
            result_matrix.append(new_row)

        return result_matrix


    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    l = 1
    result = sum_with_row(matrix, l)

    print("Результирующая матрица:")
    for row in result:
        print(row)

elif chosen_task == "5":

    def find_columns_with_value(matrix, H):
        if not matrix or not matrix[0]:
            print("Матрица пуста")
            return

        num_rows = len(matrix)
        num_cols = len(matrix[0])

        columns_with_value = []
        columns_without_value = []

        for j in range(num_cols):
            found = False
            for i in range(num_rows):
                if matrix[i][j] == H:
                    found = True
                    break

            if found:
                columns_with_value.append(j)
            else:
                columns_without_value.append(j)

        print("Столбцы, содержащие число {}: {}".format(H, columns_with_value))
        print("Столбцы, не содержащие число {}: {}".format(H, columns_without_value))


    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
        [3, 5, 1]
    ]

    H = 5
    find_columns_with_value(matrix, H)