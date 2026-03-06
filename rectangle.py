class Polygon:
    def __init__(self, no_of_sides):
        self.n = no_of_sides
        self.sides = [0 for i in range(no_of_sides)]

    def inputSides(self):
        self.sides = [float(input(f"Введіть довжину сторони {i+1}: ")) for i in range(self.n)]

class Rectangle(Polygon):
    def __init__(self):
        super().__init__(2)

    def findArea(self):
        a, b = self.sides
        area = a * b
        print(f"Площа прямокутника становить: {area}")

rect = Rectangle()
rect.inputSides()
rect.findArea()