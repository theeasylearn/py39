#multiple inheritance 
class Farm:
    def __init__(self,length,width,price):
        self.length = length
        self.width = width 
        self.price = price 
        print("Farm class constructor called")
    def getValue(self):
        # return value of Farm
        value = self.length * self.width * self.price 
        return value 

class Bungalow:
    def __init__(self,b_length,b_width,construction_area,b_price):
        self.length = b_length 
        self.width = b_width
        self.construction_area = construction_area
        self.price = b_price 
        print("Bungalow class constructor called ")
    def getValue(self):
        value = self.length * self.width * self.price * self.construction_area
        return value 

class Property(Farm,Bungalow):
    def __init__(self, length, width, price,b_length,b_width,constructor_area,b_price):
        Farm.__init__(self,length, width, price) 
        Bungalow.__init__(self,b_length,b_width,constructor_area,b_price)
        print("Property class constructor is called.")

    def getTotalValue(self):
        farm_value = Farm.getValue(self)
        bungalow_value = Bungalow.getValue(self)
        total_value = farm_value + bungalow_value
        return total_value

print("Enter farm detail")
length = float(input("Enter length: "))
width = float(input("Enter width: "))
price = float(input("Enter price: "))

print("Enter Bungalow detail")

b_length = float(input("Enter building length: "))
b_width = float(input("Enter building width: "))
constructor_area = float(input("Enter construction area: "))
b_price = float(input("Enter building price: "))

p1 = Property(length,width,price,b_length,b_width,constructor_area,b_price)
total_value = p1.getTotalValue()
print("Total value of property = ",total_value)
