year = 2024

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")

"""

400}2024(5
    2000
    ======
      24
    
 400*5 = 2000   
Understand the leap year rules
A year is a leap year if:
1. It is divisible by 400, OR
2. It is divisible by 4 AND NOT divisible by 100.


Year	Divisible by 400	Divisible by 4	Divisible by 100	Result
2024	No	Yes	No	Leap Year
2025	No	No	No	Not Leap Year
1900	No	Yes	Yes	Not Leap Year
2000	Yes	Yes	Yes	Leap Year

"""