def removeDuplicatesPreserveOrder(nums: list[int]) -> list[int]:
    result = []

    for i in nums:
        if i not in result:
            result.append(i)

    return result
