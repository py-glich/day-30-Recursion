"""
Problem 7: GCD (Greatest Common Divisor)
Use recursion (Euclid’s Algorithm).
👉 Example: gcd(48, 18) = 6
"""
def gcd(a:int,b:int) -> int:
    if b==0:
        return a
    return gcd(b,a%b)
print(gcd(48, 58))