class Circle:
    def __init__(self,radius,color):
        self.radius = radius
        self.color = color

    def area (self):
        return 3.14 * self.radius * self.radius
C1=Circle(10,"black")
C2 = Circle(20,"red")
C3= Circle(40,"Green")
C4 = Circle(25,"blue")
print(C1.color,C1.area)

