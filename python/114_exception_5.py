mode = 'r'
try:
    filename = input("Enter file name")
    file = open(filename,mode)
except FileNotFoundError:
    print(f"{filename} does not exist")
else:
    for line in file:
        print(line.strip())
    file.close()
finally:
    print("thank you")
        