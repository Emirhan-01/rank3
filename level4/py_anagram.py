def anagram(s1: str, s2: str) -> bool:
    cs1 = s1.replace(" ", "").lower()
    cs2 = s2.replace(" ", "").lower()
    check = ""
    if len(cs1) != len(cs2):
        return False
    for c1 in cs1:
        for c2 in cs2:
            if c1 == c2:
                check += c2
    return all(char in check for char in cs1)



if __name__ == "__main__":
    print(anagram("listen", "silent"))  # Expected: True
    print(anagram("Triangle", "Integral"))  # Expected: True
    print(anagram("Dormitory", "Dirty Room"))  # Expected: True
    print(anagram("hello", "world"))  # Expected: False
    print(anagram("", ""))  # Expected: True
    print(anagram("abc", "abcc"))  # Expected: False
