class Rectangular :
    def __init__(self,len,bre):
        self.len = len
        self.bre = bre
    def area (self):
        return self.len * self.bre
R1 = Rectangular(10,20)
print(R1.area())