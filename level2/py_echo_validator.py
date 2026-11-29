def echo_validator(text: str) -> bool:
    clean = ""
    for c in text:
        if c.isalpha():
            clean += c.lower()
    return clean != "" and clean == clean[::-1]


if __name__ == "__main__":
    print(echo_validator("racecar"), "racecar")
    print(echo_validator("A man a plan a canal Panama"), "A man a plan a canal Panama")
    print(echo_validator("race a car"), "race a car")
    print(echo_validator("Was it a car or a cat I saw"), "Was it a car or a cat I saw")
    print(echo_validator("hello"), "hello")
    print(echo_validator("Madam Im Adam"), "Madam Im Adam")
    print(echo_validator(""))




"""
def echo_validator(text: str) -> bool:
    string = text.lower()
    base = "abcdefghijklmnopqrstuvwxyz"
    length = len(string)
    start = 0
    end = length - 1
    while start < (length / 2):
        if string[start] == " ":
            start += 1
        if string[end] == " ":
            end -= 1
        if (string[start] in base and string[end] in base[:]
            and string[start] == string[end]):
            start += 1
            end -= 1
        else:
            return False

    return True
"""


"""
def echo_validator(text: str) -> bool:
    string = text.lower()
    base = "abcdefghijklmnopqrstuvwxyz"
    length = len(string)
    start = 0
    end = length - 1
    while start < (length / 2):
        if (string[start] in base and string[end] in base[:]
            and string[start] == string[end]):
            start += 1
            end -= 1
        else:
            return False

    return True
"""
