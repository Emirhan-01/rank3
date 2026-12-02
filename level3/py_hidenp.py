"""def hidenp(small: str, big: str) -> bool:
    it = iter(big)
    return all(char in it for char in small)

if __name__ == "__main__":
    print(hidenp("abc", "a1b2c3"), "abc", "a1b2c3")
"""

def hidenp(small: str, big: str) -> bool:
    for i in big:
        if bool(small) and i == small[0]:
            small = small[1:]
    return not small


if __name__ == "__main__":
    print(hidenp("abc", "a1b2c3"))  # Expected: True
    print(hidenp("ace", "abcde"))  # Expected: True
    print(hidenp("aec", "abcde"))  # Expected: False
    print(hidenp("", "abc"))  # Expected: True
    print(hidenp("abc", "ab"))  # Expected: False
    print(hidenp("aaaa", "aaa"))  # Expected: False
    print(hidenp("sing","subsequence testing"))  # Expected: True
