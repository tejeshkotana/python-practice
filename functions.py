def add(a, b):
    return a + b
print(add(2, 3))

def hi(n="User"):
    print("Hi", n)
hi(); hi(n="Ravi")

def total(*a):
    return sum(a)
print(total(1, 2, 3))
print(list(map(lambda x: x * 2, [1, 2, 3])))
def f(n):
    return 1 if n <= 1 else n * f(n - 1)
print(f(5))
x = 5
def f():
    x = 1
f()
print(x)