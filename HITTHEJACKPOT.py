class A:
    def __init__(self, c):
        self.c = c

    def f(self):
        return self.c * 100

class B(A):
    def f(self):
        x = super().f()
        return x + (x * 0.10)

p = B(50)
print(p.f())
