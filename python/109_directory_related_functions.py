import os 
import shutil

while True:
    print("Press 1 to create new directory")
    print("Press 2 to get current working directory name")
    print("Press 3 to change current working directory name")
    print("Press 4 to delete directory")
    print("Press 0 to exit")
    choice = int(input("enter your choice"))

    if choice == 1:
        new_directory_name = input("Enter new directory name")
        os.mkdir(new_directory_name)
        print("Operation complete")
    elif choice == 2:
        print("Current working directory = ",os.getcwd())
    elif choice == 3:
        existing_directory_name = input("Enter existing directory name to set it as current working directory")
        os.chdir(existing_directory_name)
        print("Operation complete")
    elif choice == 4:
        existing_directory_name = input("Enter existing directory name to set it as current working directory")
        if os.path.exists(existing_directory_name) == True:
            # os.rmdir(existing_directory_name)
            shutil.rmtree(existing_directory_name)
            print("Operation complete")
        else:
            print("directory does not exists")
    elif choice == 0:
        print("good bye")
        break
    else:
        print("this is invalid input")
