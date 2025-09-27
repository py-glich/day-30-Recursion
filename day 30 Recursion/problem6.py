"""
Problem 6: Count Digits
Write a recursive function count_digits(n) that returns the number of digits in n.
👉 Example: count_digits(2025) = 4
count_digits(2025)
= 1 + count_digits(202)
= 1 + (1 + count_digits(20))
= 1 + (1 + (1 + count_digits(2)))
= 1 + (1 + (1 + 1))   # base case
= 4

"""
def count_digits(n: int) -> int:
    if n < 10:
        return 1
    return 1+count_digits(n//10)
print(count_digits(202445679997654))
