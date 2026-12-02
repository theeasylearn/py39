# hierarchical inheritance 
#Parent class
class MyMath:
    def getPi(self):
        return 22/7
    def getSquare(self,number):
        #local variable
        temp = number * number
        return temp 
    
#child class 
class Circle(MyMath):
    #constructor
    def __init__(self,radius):
        #instance variable 
        self.radius = radius
        print("Circle class constructor called.")
    def getArea(self):
        #local variable
        pi = super().getPi()
        square = super().getSquare(self.radius)
        #pi * r * r
        area = pi * square
        return area 
class Sphere(Circle):
    def __init__(self, radius):
        super().__init__(radius)
        print("Sphere class constructor called.")
    #Method Overridding
    def getArea(self):
        sphere_area = 4 * super().getArea() #circle area
        return sphere_area
class Square(MyMath):
    #constructor 
    def __init__(self,size):
        #instance variable 
        self.size = size
        print("Square class constructor called...")

    def getArea(self):
        #local variable
        temp = super().getSquare(self.size)
        return temp 

#create circle class object
radius = int(input("Enter radius of circle"))
c1 = Circle(radius)
circle_area = c1.getArea()
print("Area of circle = ",circle_area)


s2 = Sphere(radius)
sphere_area = s2.getArea()
print("Area of Sphere = ",sphere_area)


size = int(input("Enter size of square"))
s1 = Square(size)
square_area = s1.getArea()

print("area of square = ",square_area)



