import os
print("Press 1 to rename existing file.")
print("Press 2 to delete existing file.")
try:
    choice = int(input("Enter your choice: "))

    if choice == 1:
        current_file_name = input("Enter current file name: ")
        new_file_name = input("Enter new file name: ")

        if os.path.isdir(current_file_name):
            raise IsADirectoryError

        if os.path.lexists(new_file_name):
            raise FileExistsError

        os.rename(current_file_name, new_file_name)
        print("File has been renamed successfully")

    elif choice == 2:
        current_file_name = input("Enter file name to delete: ")

        if os.path.isdir(current_file_name):
            raise IsADirectoryError

        os.remove(current_file_name)
        print("File has been deleted successfully")

    else:
        print("This is not a valid choice")

except ValueError:
    print("Invalid input or value")

except FileNotFoundError:
    print("File or directory does not exist")

except PermissionError:
    print("Permission denied or file is in use")

except FileExistsError:
    print("Destination file already exists")

except IsADirectoryError:
    print("The specified path is a directory, not a file")

except NotADirectoryError:
    print("Invalid directory in the specified path")

except OSError as error:
    print("Operating system error:", error)

except KeyboardInterrupt:
    print("\nOperation cancelled by user")

except EOFError:
    print("Input terminated unexpectedly")

finally:
    print("Thank you")