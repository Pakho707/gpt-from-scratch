class Tracked:
    def __init__(self, value, parents=(), op=""):
        self.value = value
        self.parents = parents
        self.op = op
    def __add__(self, other):
        return Tracked((self.value + other.value), parents=(self, other), op="+")

    def __mul__(self, other):
        return Tracked((self.value * other.value), parents=(self, other), op="*")

    def __repr__(self):
        return f"Tracked(value={self.value}, op={self.op!r})"


a = Tracked(2)
b = Tracked(3)
c = Tracked(4)
d = (a + b) * c

assert d.value == 20
assert d.op == "*"
assert d.parents[1] is c
assert d.parents[0].op == "+"
assert d.parents[0].parents == (a, b)
assert repr(d) == "Tracked(value=20, op='*')"
print("All tests passed")