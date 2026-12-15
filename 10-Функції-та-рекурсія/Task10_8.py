# is_palindrome(s) — whether the string is a palindrome (ignore case and non-alphabetic characters).

def is_palindrome_iter(s):
    """Return True if string s is a palindrome, ignoring case and non-letters."""
    t = "".join(ch.lower() for ch in s if ch.isalpha())

    for i in range(len(t) // 2):
        if t[i] != t[-1 - i]:
            return False

    return True


def is_palindrome_rec(s):
    """Check recursively whether s is a palindrome, ignoring case and non-letters."""
    t = "".join(ch.lower() for ch in s if ch.isalpha())

    if len(t) <= 1:
        return True

    if t[0] != t[-1]:
        return False

    return is_palindrome_rec(t[1:-1])


assert is_palindrome_iter("rotator") == is_palindrome_rec("rotator") == True
assert is_palindrome_iter("program") == is_palindrome_rec("program") == False
assert is_palindrome_iter("") == is_palindrome_rec("") == True
assert is_palindrome_iter("A man, a plan, a canal: Panama") == is_palindrome_rec("A man, a plan, a canal: Panama") == True
assert is_palindrome_iter("a1b2a") == is_palindrome_rec("a1b2a") == True

print("All tests passed")
