# write a program to accept product name, price, quantity from user calculate bill amount and display it 
try:
    name = input("Enter Product Name")
    price = int(input("Enter product price"))
    quantity = int(input("Enter product quantity"))
    if price<=0 or quantity<=0:
        raise TypeError("price and quantity must >= 1")
    else:
        bill_amount = price * quantity
except TypeError as e:
    print("Error ",e)
except ValueError:
    print("price and quantity must be numbers")
else:
    print(f"Bill amount = {bill_amount}")
finally:
    print("Thank for shopping")