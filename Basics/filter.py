numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


def odd_numbers():
    return list(filter(lambda x: x % 2 != 0, numbers))


print(odd_numbers())


def even_numbers():
    return list(filter(lambda x: x % 2 == 0, numbers))


print(even_numbers())
