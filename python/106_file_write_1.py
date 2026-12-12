filename = "foods.txt"
mode = "w"
with open(filename,mode) as file:
    while True:
        content = input("Enter your favorite dish name (leave blank to stop)")
        if content == "":
            break
        else:
            file.write(content + "\n")

file.close()
print("File has been saved ")
