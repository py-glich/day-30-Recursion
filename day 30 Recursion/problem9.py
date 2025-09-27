"""
Problem 9: Product of Array
Given an array of numbers, write a recursive function product(arr) that returns the product of all elements.
👉 Example: product([1,2,3,4]) = 24
"""
def product(arr:list)->int:
    if len(arr)==1:
        return arr[0]
    return arr[0]*product(arr[1:])
print(product([1,2,3,4]))