#This is problem 4
"""
Problem 4: Power Function
Write a recursive function power(base, exp) that calculates base^exp.
👉 Example: power(2, 3) = 8
base exp=base×baseexp−1
"""
def power(base, exp):
    if exp==0:
        return 1
    return base * power(base,exp-1)
print(power(2,3))