def vowel_count(s: str) -> int:
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

def greater(a: str, b: str) -> bool:
    if len(a) != len(b):
        return len(a) > len(b)

    a_low = a.lower()
    b_low = b.lower()
    if a_low != b_low:
        return a_low > b_low

    a_vowels = vowel_count(a)
    b_vowels = vowel_count(b)
    if a_vowels != b_vowels:
        return a_vowels > b_vowels

    return False

def cryptic_sorter(strings: list[str]) -> list[str]:
    res = strings[:]
    n = len(res)

    for i in range(n):
        for j in range(0, n - i - 1):
            if greater(res[j], res[j + 1]):
                res[j], res[j + 1] = res[j + 1], res[j]

    return res


if __name__ == "__main__":
    print(cryptic_sorter(["apple","cat","banana","dog","elephant"]))
