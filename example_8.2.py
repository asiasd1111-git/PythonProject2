# 1. Написать функцию, которая получает на вход список чисел
# и возвращает новый список,
# содержащий только числа меньше среднего значения списка.
# Пример ввода: [1, 2, 3, 4, 5]
# Пример вывода: [1, 2]

def filter_below_average(my_list):
    avg = sum(my_list) / len(my_list)

    # new_list = []
    # for i in my_list:
    #     if i < avg:
    #         new_list.append(i)

    # return new_list

    return [i for i in my_list if i < avg] # краткий аналог


print(f'Задача 1: {filter_below_average([1, 2, 3, 4, 5])}')

# 2. Написать функцию, которая получает на вход список строк
# и возвращает новый список,
# содержащий только уникальные строки.
# Пример ввода: ['apple', 'banana', 'orange', 'apple']
# Пример вывода: ['apple', 'banana', 'orange']

def filter_unique_strings(my_list):
    # new_list = []
    # for i in my_list:
    #     if i not in new_list:
    #         new_list.append(i)
    #
    # return new_list

    return list(set(my_list))


print(f'Задача 2: {filter_unique_strings(['apple', 'banana', 'orange', 'apple'])}')

# 3. Написать функцию, которая получает на вход список кортежей,
# содержащих информацию о товарах
# (например, название, цена, количество и т. д.), и возвращает новый список,
# отсортированный по убыванию цены.
# Пример ввода: [(apple, 2.5), (banana, 3.5), (orange, 1.5)]
# Пример вывода: [(banana, 3.5), (apple, 2.5), (orange, 1.5)]

def sort_products_by_price(my_list):
    # return sorted(my_list, key=lambda x: x[1], reverse=True)

    my_list.sort(key=lambda x: x[1], reverse=True) # изменяет существующий список
    return my_list


print(f'Задача 3: {sort_products_by_price([('apple', 2.5), ('banana', 3.5), ('orange', 1.5)])}')


# 4. Написать функцию, которая получает на вход список словарей,
# содержащих информацию о фильмах
# (например, название, жанр, режиссер и т. д.), и возвращает новый список,
# содержащий только те фильмы, которые относятся к заданному жанру.
# Пример ввода:
# [{title: 'The Shawshank Redemption', genre: 'Drama', director: 'Frank Darabont'},
# {title: 'The Godfather', genre: 'Crime', director: 'Francis Ford Coppola'},
# {title: 'The Dark Knight', genre: 'Action', director: 'Christopher Nolan'}], 'Drama'
# Пример вывода:
# [{title: 'The Shawshank Redemption', genre: 'Drama', director: 'Frank Darabont'}]

films: list[dict[str, str]] = [
    {'title': 'The Shawshank Redemption', 'genre': 'Drama', 'director': 'Frank Darabont'},
    {'title': 'The Godfather', 'genre': 'Crime', 'director': 'Francis Ford Coppola'},
    {'title': 'The Dark Knight', 'genre': 'Action', 'director': 'Christopher Nolan'}
]
my_genre = 'Drama'

def sort_films_by_genre(my_list, my_genre):
    # new_list = []
    # for i in my_list:
    #     if i['genre'] == genre:
    #         new_list.append(i)
    #
    # return new_list

    return [i for i in my_list if i['genre'] == my_genre]

print(f'Задача 4: {sort_films_by_genre(films, my_genre)}')
