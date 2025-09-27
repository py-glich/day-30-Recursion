#This is problem 1
"""
Problem 1: Factorial
Write a recursive function factorial(n) that returns the factorial of a number n.
👉 Example: factorial(5) = 120
n!=n×(n−1)×(n−2)×...×1
"""
def Factorial(n):
    if n==0 or n==1:
        return 1
    
    return n*Factorial(n-1)
print(Factorial(5))


