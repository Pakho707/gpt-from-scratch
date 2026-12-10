import math


class Vec2:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vec2({self.x}, {self.y})"

    def length(self):
        return math.sqrt(self.x**2 + self.y**2)

    def __add__(self, other):
        return Vec2(self.x + other.x, self.y + other.y)

    def __mul__(self, n):
        return Vec2(self.x*n, self.y*n)

    
# ---------- Tests ----------

# Step 1: creating a vector
v = Vec2(3, 4)
assert v.x == 3 and v.y == 4

# Step 2: readable print
assert repr(v) == "Vec2(3, 4)"

# Step 3: length
assert v.length() == 5.0

# Step 4: addition
a = Vec2(1, 2)
b = Vec2(3, 4)
c = a + b
assert type(c) == Vec2, "a + b must return a Vec2, not a string"
assert c.x == 4 and c.y == 6
assert a.x == 1 and a.y == 2, "a must not change"
assert (a + b + a).x == 5

# Step 5: multiplication by a number
d = a * 3
assert type(d) == Vec2, "a * 3 must return a Vec2, not a string"
assert d.x == 3 and d.y == 6
assert (a * 2 + b).x == 5
assert (a * 2 + b).length() == math.sqrt(5**2 + 8**2)

print("All tests passed")

# Day 6 (crashes for now, leave it commented):
# print(3 * Vec2(1, 2))