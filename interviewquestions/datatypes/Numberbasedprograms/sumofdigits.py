"""
 Iterate through the first 10 numbers (0–9).
 In each iteration, print the current number, the previous number, and their sum.
"""
previous = 0
sum = 0
for num in range(0,10):
    sum = sum + num;
    print(f"current number {num} , previous number {previous} , sum {sum}")
    previous = num

"""
current number 0 , previous number 0 , sum = 0
current number 1 , previous number 0 , sum = 1
current number 2 , previous number 0 , sum = 0
"""