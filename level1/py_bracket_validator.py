def bracket_validator(s: str) -> bool:
    dual = {")": "(", "}": "{", "]": "["}
    stack = []

    for char in s:
        if char in dual.values():
            stack.append(char)
        elif char in dual.keys():
            if len(stack) == 0:
                return False
            if stack.pop() != dual[char]:
                return False
    if len(stack) > 0:
        return False
    else:
        return True


if __name__ == "__main__":
    print("()", bracket_validator("()"))
    print("()[]{}", bracket_validator("()[]{}"))
    print("(]", bracket_validator("(]"))
    print("([)]", bracket_validator("([)]"))
    print("{[]}", bracket_validator("{[]}"))
    print("hello(world)", bracket_validator("hello(world)"))
    print("((())", bracket_validator("((())"))
    print("''", bracket_validator(""))
