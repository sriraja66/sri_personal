# class student :
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks =marks
#     def display (self):
#         print(self.name,self.marks)
#     def check_marks (self):
#         if self.marks<=40 and self.marks > 0:
#             print("fail")
#         elif self.marks>40:
#             print("pass")
#         else:
#             print("invalid input")
# student1 = student()
# student1.name,student1.marks ="sriraja",99
# student1.check_marks


# class Shape:
#     def __init__(self,colour):
#         self.colour = colour
# class Rect (Shape):z
#     def __init__(self, colour,length,width):
#         super().__init__(colour)
#         self.length = length
#         self.width = width
#     def area (self):
#         return(self.length*self.width)
# class Circle (Rect):
#     def __init__(self, colour, radius):
#         super().__init__(colour)
#         self.radius = radius
#     def area(self):
#         return 3.14 * self.radius * self.radius
#     def print_details (self):
#         print("Circle is",self.colour,"in Color")
    
# Rectangular1 = Rect("red",10,20)
# print(Rectangular1.area())
# Circle1 = ("green",20)
# print(Circle1)