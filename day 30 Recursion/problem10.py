"""
Problem 10: Check Palindrome
Write a recursive function is_palindrome(s) that checks if a string is palindrome.
👉 Example: is_palindrome("madam") = True
"""
def is_palindrome(s):
    # Base case
    if len(s) <= 1:
        return True
    
    # If first and last characters don’t match → not palindrome
    if s[0] != s[-1]:
        return False
    
    # Recursive step → check substring without first & last
    return is_palindrome(s[1:-1])


# Example
print(is_palindrome("madam"))   # True
print(is_palindrome("racecar")) # True
print(is_palindrome("hello"))   # False
