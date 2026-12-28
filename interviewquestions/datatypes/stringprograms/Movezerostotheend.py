numbers = [0, 1, 0, 3, 12, 0, 5]

result = []

for num in numbers:
    if num != 0:
        result.append(num)

zero_count = numbers.count(0)

result.extend([0] * zero_count)

print(result)

"""
[1, 3, 12, 5, 0, 0, 0]
"""



#Option -2

my_list = [0,3,4,5,0]

my_updated_list = [num for num in my_list if num != 0 ]
my_updated_list.extend([0] * my_list.count(0))
print(my_updated_list)