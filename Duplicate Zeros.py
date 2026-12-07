def duplicateZeros(arr: List[int]) -> List[int]:
    result = []

    for i in arr:
        result.append(i)

        if i == 0:
            result.append(0)

    return result[:len(arr)]
