def identity(item):
    """Вернуть сам элемент."""
    return item


def get_number(item):
    return item[0]


def insertion_sort(items: list, key=None) -> list:
    """Квадратичная сортировка."""

    if key is None:
        key = identity

    result = items.copy()

    for item_id in range(1, len(items)):
        j = item_id - 1
        temp = result[item_id]
        current_key = key(temp)

        while j >= 0 and key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = temp

    return result


def merge_sort(items: list, key=None) -> list:
    """Быстрая сортировка."""

    if len(items) <= 1:
        # print("end", items)
        return items.copy()

    if key is None:
        key = identity

    middle = len(items) // 2
    left = merge_sort(items[:middle], key=key)
    right = merge_sort(items[middle:], key=key)

    # print("-----------------------")

    result: list = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        # print("-----------------------")
        # print("left", left)
        # print("right", right)

        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # print("res", result)
    # print("-----------------------")

    result.extend(left[i:])
    result.extend(right[j:])

    return result


if __name__ == "__main__":
    # merge_sort([3, 7, 2, 5])

    items = [(2, "А"), (1, "Б"), (2, "В")]

    print(insertion_sort(items, key=get_number))
    print(merge_sort(items, key=get_number))
