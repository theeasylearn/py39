import os 
print("Press 1 to rename existing file.")
print("Press 2 to delete existing file.")
choice = int(input("Enter your choice"))
try:
    if choice == 1:
        current_file_name = input("Enter current file name to rename it")
        new_file_name = input("Enter new file name")
        os.rename(current_file_name,new_file_name)
        print("file has been renamed successfully")
    elif choice == 2:
        current_file_name = input("Enter current file name to delete it")
        os.remove(current_file_name)
        print("file has been deleted successfully")
    else:
        print("this is not valid choice")
except FileNotFoundError:
    print("file does not exist") 
except PermissionError:
    print("it is not file it is directory")
except FileExistsError:
    print("destination file already exists")
finally:
    print("Thank you")