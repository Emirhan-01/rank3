def inter(s1: str, s2: str) -> str:
    s3 = ""
    for i in s1:
        for j in s2:
            if i == j:
                if i in s3:
                    ...
                else:
                    s3 += i
    return s3


if __name__ == "__main__":
    print(inter("hello", "world"))  # Expected: "lo"
    print(inter("banana", "band"))  # Expected: "ban"
    print(inter("abcabc", "bc"))  # Expected: "bc"
    print(inter("abc", "xyz"))  # Expected: ""
    print(inter("", "abc"))  # Expected: ""
