_PI = 3.14159

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def circle_area(self):
        return _PI * self.radius ** 2

    def square(self):
        return self.radius ** 2

    def _validate(self):
        if isinstance(self.radius, int | float):
            if self.radius < 0:
                raise ValueError("Radius cannot be negative")
        else:
            raise TypeError("Radius must be a number")



calc = Circle(10)
print(calc.circle_area())
print(calc.square())