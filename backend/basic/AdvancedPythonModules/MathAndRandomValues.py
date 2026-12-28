import math
help(math)

value=4.35
math.floor(value) #4

math.ceil(value) # 5

round(4.35) #4

round(4.5) # 4

round(5.5) # 6

math.pi #3.14

from math import pi
print(pi)

math.e
math.inf
math.nan

#Numpy
math.e #2.71
math.log(math.e) #1.0

math.log(100 , 10) #2.0
math.sin(10) # -0.544
math.degrees(pi/2)
math.radians(180)

import random

random.randint(0,100)
random.seed(42)
random.seed(101)
random.randint(0,100)

mylist = list(range(1,20)) # [1....19]
random.choice(mylist) # 16

# Sample with Replacement
random.choice(population=mylist , k=10)


# Sample without Replacement
random.sample(population=mylist , k=10)

random.shuffle(mylist)

random.uniform(a=1 , b=100)

random.gauss(mu=0 , sigma=1)








