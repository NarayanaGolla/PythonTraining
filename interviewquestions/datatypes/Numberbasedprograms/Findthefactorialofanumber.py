num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print(fact)


""""
1,6 --1,2,3,4,5

fact = fact * i 
fact = 1 * 1 = 1
     = 1 * 2 = 2
     = 2 * 3 = 6
     = 6 * 4 = 24
     = 24 * 5 = 120

"""