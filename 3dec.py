def gen():
    yield 10
    yield 20
    yield 30

a = gen()

print(next(a))
print(next(a))
print(next(a))
