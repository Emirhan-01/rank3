def string_permutation_checker(s1: str, s2: str) -> bool:
    cs1 = s1.replace(" ", "")
    cs2 = s2.replace(" ", "")
    check = ""
    if len(cs1) != len(cs2):
        return False
    for c1 in cs1:
        for c2 in cs2:
            if c1 == c2:
                check += c2
    return all(char in check for char in cs1)

if __name__ == "__main__":
    print(string_permutation_checker("abc", "bca"))  # Expected: True
    print(string_permutation_checker("abc", "def"))  # Expected: False
    print(string_permutation_checker("listen", "silent"))  # Expected: True
    print(string_permutation_checker("hello", "bello"))  # Expected: False
    print(string_permutation_checker("", ""))  # Expected: True
    print(string_permutation_checker("a", ""))  # Expected: False
    print(string_permutation_checker("Abc", "abc"))  # Expected: False
    print(string_permutation_checker("a gentleman","elegant man"))  # Expected: True