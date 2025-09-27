"""
Problem 8: Print 1 to N
Write a recursive function print_numbers(n) that prints numbers from 1 to n.
👉 Example: print_numbers(5) prints 1 2 3 4 5
"""
def print_numbers(n: int):
    if n == 0:   # base case: stop when n reaches 0
        return
    print_numbers(n - 1)   # recursive call (go down to 1 first)
    print(n, end=" ")      # print while returning back
print_numbers(5)
