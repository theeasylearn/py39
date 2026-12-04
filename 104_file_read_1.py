filename = "fruits.txt"
mode = 'r'
file = open(filename,mode)
for line in file:
    print(line.strip())

file.close()