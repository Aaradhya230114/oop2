class rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        print("The area of a rectangle =",self.length*self.breadth)
geometry=rectangle(10,25)
print("Lenght of the rectangle =" , geometry.length)
print("breadth of the rectangle =" , geometry.breadth)
geometry.area()
    