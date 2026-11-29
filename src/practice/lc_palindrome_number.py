def is_palindrome(x):
    if x < 0:
        return False
    return str(x) == str(x)[::-1]


if __name__ == "__main__":
    print(is_palindrome(121))   # expected True
    print(is_palindrome(-121))  # expected False
    print(is_palindrome(10))    # expected False
