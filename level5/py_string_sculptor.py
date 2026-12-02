def string_sculptor(text: str) -> str:
    clean = ""
    i = 0
    if text:
        for c in text:
            if c.isalpha():
                if i % 2 == 0:
                    clean += c.lower()
                else:
                    clean += c.upper()
                i += 1
            else:
                clean += c
    return clean


if __name__ == "__main__":
    print(string_sculptor("hello"))  # Expected: "hElLo"
    print(string_sculptor("Hello World"))  # Expected: "hElLo WoRlD"
    print(string_sculptor("   hello   "))  # Expected: "   hElLo   "
    print(string_sculptor("abc123def"))  # Expected: "aBc123DeF"
    print(string_sculptor("Python3.9!"))  # Expected: "pYtHoN3.9!"
    print(string_sculptor(""))  # Expected: ""
