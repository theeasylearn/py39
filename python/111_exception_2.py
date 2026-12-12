# write a program to findout strike rate of a batter in cricket
while True:
    try:
        runs = int(input("Enter batter's run"))
        balls = int(input("Enter batter's ball"))
        strike_rate = (runs / balls ) * 100
    except ZeroDivisionError:
        print("input must not be zero")
    except ValueError:
        print("input must be valid numbers")
    else:
        print(f"Strike rate {strike_rate}")
        break # stop loop
print("Thank for using our program")