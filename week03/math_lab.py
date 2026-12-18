def numerical_derivative(f, x):
    h = 0.00001
    return (f(x+h)-f(x))/h


def square(x):
    return x ** 2

def cube(x):
    return x ** 3

assert abs(numerical_derivative(square, 3) - 6) < 0.001
assert abs(numerical_derivative(cube, 2) - 12) < 0.001
print("Step 1 passed")


def central_derivative(f, x):
    h = 0.00001
    return (f(x+h)-f(x-h))/(2*h)

print(numerical_derivative(square, 3) - 6)   # error of the one-sided version
print(central_derivative(square, 3) - 6)     # error of the central version
assert abs(central_derivative(square, 3) - 6) < 1e-6




def f(x):
    return (3*x+1)**2

assert abs(central_derivative(f, 2) - 42) < 1e-4