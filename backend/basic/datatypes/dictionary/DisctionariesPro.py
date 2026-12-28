squares = {x: x**2 for x in range(1, 6)}
print(squares)


"""
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
"""

sorted_by_keys = dict(sorted(squares.items()))
print(sorted_by_keys)

sorted_by_values = dict(sorted(squares.items(), key=lambda item: item[1]))
print(sorted_by_values)


square_data = {1: 1, 3: 4, 2: 9, 4: 16, 5: 25}
sorted_data_by_keys = dict(sorted(square_data.items()))
print(sorted_data_by_keys)

"""
{1: 1, 2: 9, 3: 4, 4: 16, 5: 25}
"""