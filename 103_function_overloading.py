class Area:
    def compute(self,height=1,width=1):
        print(f"height = {height} width = {width}")
        return height * width


a1 = Area()

print("function without argument ",a1.compute()) #with argument
print("function with 1 argument ",a1.compute(10)) #with 1 argument
print("function with 2 argument ",a1.compute(10,20)) #with 2 argument