def whisper_cipher(text: str, shift: int) -> str:
    res = ""
    if text:
        for char in text:
            if char.isalpha():
                if char.islower():
                    start = ord("a")
                else:
                    start = ord("A")
                new_text = (ord(char) - start + shift) % 26
                res += chr(start + new_text)
            else:
                res += char
    return res
            


if __name__ == "__main__":
    print(whisper_cipher("hello", 3))  # Expected: "khoor"
    print(whisper_cipher("Hello World!", 1))  # Expected: "Ifmmp Xpsme!"
    print(whisper_cipher("xyz", 3))  # Expected: "abc"
    print(whisper_cipher("ABC123def", 5))  # Expected: "FGH123ijk"
    print(whisper_cipher("", 10))  # Expected: ""
    print(whisper_cipher("abc", -3))  # Expected: "xyz"














































"""
    result = ""
    if text:
        for char in text:
            if char.isalpha():
                if char.isupper():
                    start = ord('A')
                else:
                    start = ord('a')
                new_letter_order = (ord(char) - start + shift) % 26
                new_letter = chr(new_letter_order + start)
                result += new_letter
            else:
                result += char
    return result

"""