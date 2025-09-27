#This is problem 3
"""
Problem 3: Sum of Digits
Write a recursive function sum_of_digits(n) that returns the sum of digits of a number.
👉 Example: sum_of_digits(1234) = 10
✨ Idea

Take the last digit of the number (n % 10).

Add it to the sum of digits of the remaining number (n // 10).

Stop (base case) when the number becomes 0.
"""
def sum_of_digits(n):
    if n==0:
        return 0
    return (n%10) + sum_of_digits(n // 10)
    print(n % 10)
    print(n // 10)
print(sum_of_digits(1234))