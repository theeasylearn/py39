from datetime import datetime as dt 
import connection as cn 
while True:
    print("Press 1 for tour management")
    print("Press 2 for transaction management")
    print("Press 3 for reports ")
    print("press 0 to exit")
    choice = int(input("Enter your choice"))
    if choice == 1:
       while True:
        print("Press 1 to insert new tour")
        print("Press 2 to update  tour")
        print("Press 3 to delete tour")
        print("Press 4 to display tour")
        print("Press 0 to return to main menu ")
        sub_choice = int(input("Enter your choice"))
        if sub_choice == 1:
             sql = "insert into tours (title,destination,start_date,end_date,total_seats,price,description) values (%s,%s,%s,%s,%s,%s,%s)"
             title = input("Enter tour title: ")
             destination = input("Enter destination: ")
             start_date = input("Enter start date (YYYY-MM-DD): ")
             end_date = input("Enter end date (YYYY-MM-DD): ")
             total_seats = int(input("Enter total seats: "))
             price = float(input("Enter price: "))
             description = input("Enter description: ")
             values = [title,destination,start_date,end_date,total_seats,price,description]
             cn.runSQL(sql,values)
             print("Tour inserted successfully.....")
             key = input("Press any key to continue")

        elif sub_choice == 2:
             print("update tour")
        elif sub_choice == 3:
             print(" delete tour")
        elif sub_choice == 4:
            start = 0
            while True:
                sql = "select id,title,destination,start_date,end_date,total_seats,price from tours limit %s,10"
                values = [start]
                table = cn.fetchData(sql,values)
                if table != None and len(table) > 0:
                    start+=10
                    print(f"{'id':<6} {'title':28} {'destination':20} {'start_date':12} {'end_date':12} {'total_seats':>10} {'price':>9}")
                    print("-"*100)
                    for row in table: #this for loop fetch dictionary from list of dictionary
                        row['start_date'] = row['start_date'].strftime("%d-%m-%y")
                        row['end_date'] = row['end_date'].strftime("%d-%m-%y")

                        output = f"{row['id']:<6} {row['title']:28} {row['destination']:20} {row['start_date']:12} {row['end_date']:12} {row['total_seats']:>10} {row['price']:>9}"
                        print(output)
                    key = input("press any key to continue")
                else:
                    break
        elif sub_choice == 0:
             print("return to main menu")
             break # stop inner loop
        else:
            input("invalid choice ")
    elif choice == 2:
        while True:
            print("Press 1 to insert new transaction")
            print("Press 2 to update  transaction")
            print("Press 3 to delete transaction")
            print("Press 4 to display transaction")
            print("Press 0 to return to main menu ")
            sub_choice = int(input("Enter your choice"))
            if sub_choice == 1:
                print(" insert new transaction")
            elif sub_choice == 2:
                print(" insert update transaction")
            elif sub_choice == 3:
                print(" insert delete transaction")
            elif sub_choice == 4:
                print(" insert view transaction")
            elif sub_choice == 0:
                print("return to main menu")
                break # stop inner loop
            else:
                input("invalid choice ")
    elif choice == 3:
        while True:
            print("Press 1 to view current month transaction")
            print("Press 2 to view last 4 month transaction")
            print("Press 3 to view last 1 year transaction")
            print("Press 4 to view specific tour transaction")
            print("Press 0 to return to main menu")
            sub_choice = int(input("Enter your choice"))
            if sub_choice == 1:
                print("view current month transaction")
            elif sub_choice == 2:
                print("view last 4 month transaction")
            elif sub_choice == 3:
                print("view last 1 year transaction")
            elif sub_choice == 4:
                print("view last specific tour's transaction")
            elif sub_choice == 0:
                print("return to main menu")
                break # stop inner loop
            else:
                input("invalid choice ")
    elif choice == 0:
        print("exit")
        break #stop program 
    else:
        print("invalid choice ")