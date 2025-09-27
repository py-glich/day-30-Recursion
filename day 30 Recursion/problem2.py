#This is problem 2
"""
Problem 2: Fibonacci Sequence
Write a recursive function fibonacci(n) that returns the nth Fibonacci number.
👉 Example: fibonacci(6) = 8
F(n)=F(n−1)+F(n−2),F(0)=0,F(1)=1
"""
def Fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    
    return Fibonacci(n-1)+Fibonacci(n-2)
print(Fibonacci(6))