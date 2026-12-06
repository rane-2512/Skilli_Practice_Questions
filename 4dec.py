def swapNumbers(a: int, b: int) -> list[int]:
    a = a + b
    b = a - b
    a = a - b

    return [a, b]
