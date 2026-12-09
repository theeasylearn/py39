# create custom exception 
class InvalidAgeException(Exception):
    # print("Error occurred")
    pass 

try:
    bride = int(input("Enter bride's age"))
    groom = int(input("Enter groom's age"))
    if bride<18 or groom<21:
        raise InvalidAgeException
    else:
        print("both bride and groom are of eligible to register marriage")

except InvalidAgeException:
    print("as per goverment rule bride must be of 18 and groom must be of 21 to register marriage")
finally:
    print("Thanks for contacting us")