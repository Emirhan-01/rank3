def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    res: list[int] = []
    for l1 in list1:
        res.append(l1)
    for l2 in list2:
        res.append(l2)
    return sorted(res)


if __name__ == "__main__":
    print(shadow_merge([1,3,5], [2,4,6]))  # Expected: [1,2,3,4,5,6]
    print(shadow_merge([1,2,3], [4,5,6]))  # Expected: [1,2,3,4,5,6]
    print(shadow_merge([1], [2,3,4]))  # Expected: [1,2,3,4]
    print(shadow_merge([], [1,2,3]))  # Expected: [1,2,3]
    print(shadow_merge([1,1,2], [1,3,3]))  # Expected: [1,1,1,2,3,3]
