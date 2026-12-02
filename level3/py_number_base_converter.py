def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if (from_base > 1 and from_base < 37) and (to_base > 1 and to_base < 37):
        try:
            num = int(number, from_base)
        except ValueError:
            return "ERROR"
        base = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        result = ""
        while num > 0:
            counter = num % to_base
            result = base[counter] + result
            num //= to_base
        return result
    else:
        return "ERROR"


if __name__ == "__main__":
    print(number_base_converter("1010", 2, 10))  # Expected: "10"
    print(number_base_converter("FF", 16, 10))  # Expected: "255"
    print(number_base_converter("255", 10, 16))  # Expected: "FF"
    print(number_base_converter("123", 10, 2))  # Expected: "1111011"
    print(number_base_converter("Z", 36, 10))  # Expected: "35"
    print(number_base_converter("35", 10, 36))  # Expected: "Z"
    print(number_base_converter("123", 1, 10))  # Expected: "ERROR"
    print(number_base_converter("G", 16, 10))  # Expected: "ERROR"
