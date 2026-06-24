def is_palindrome(s):
    # Clean the string: keep only alphanumeric characters and convert to lowercase
    s = ''.join(filter(str.isalnum, s)).lower()
    
    # Base case: a string of length 0 or 1 is always a palindrome
    if len(s) <= 1:
        return True
    else:
        # Recursive step: check first and last characters, then recurse for the middle
        return s[0] == s[-1] and is_palindrome(s[1:-1])

# Test cases
print(f"Is 'madam' a palindrome? {is_palindrome('madam')}")
print(f"Is 'A man, a plan, a canal: Panama' a palindrome? {is_palindrome('A man, a plan, a canal: Panama')}")
print(f"Is 'hello' a palindrome? {is_palindrome('hello')}")