#This is problem 5
"""
Problem 5: Reverse a String
Write a recursive function reverse_string(s) that returns the reversed version of a string.
👉 Example: reverse_string("hello") = "olleh"
✨ Idea

Take the first character of the string.

Put it at the end of the reversed version of the rest of the string.

Base case: when the string length is 0 or 1, just return it.
"""
def reverse_string(s):
    if len(s) <=1:
        return s
    return reverse_string(s[1:])+s[0]
print(reverse_string("heelo"))