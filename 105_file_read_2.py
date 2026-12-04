filename = "fruits.txt"
mode = 'r'
file = open(filename,mode)
content = file.read()
print(content)
print("-"*100)
print("No of character in files ",len(content))
file.close()

# count no of words 
# count words which start with vowels
# count words which start with consonants 
# count digits 
# display all these details  