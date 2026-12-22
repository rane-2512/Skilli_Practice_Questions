def subtractProductAndSum(n: int) -> int:
    p = 1
    s = 0

    if n == 0:
        return 0

    while n > 0:
        d = n % 10
        p = p * d
        s = s + d
        n = n // 10

    return p - s
