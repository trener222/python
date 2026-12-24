# Алгоритм: сортировка пузырьком.
# Сложность: в среднем O(n^2), в худшем O(n^2).

def sort_numbers(values):
    result = list(values)
    n = len(result)

    for i in range(n):
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result