from datetime import datetime as dt 
import project.connection as cn 
#create function that display tours 
def displayTour():
    start = 0
    while True:
        sql = "select id,title,destination,start_date,end_date,total_seats,price from tours where is_deleted=0 order by id desc limit %s,10"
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
def isTourExists(tour_id):
    #check whether tour_id exists or not 
    sql = "select id from tours where id=%s and is_deleted=0"
    values = [tour_id]
    table = cn.fetchData(sql,values) #fetch data method return list
    if len(table) == 0:
        print("no tour found")
        return -1
    else: 
        return 1    
def acceptTourInput():
    title = input("Enter tour title: ")
    destination = input("Enter destination: ")
    start_date = input("Enter start date (YYYY-MM-DD): ")
    end_date = input("Enter end date (YYYY-MM-DD): ")
    total_seats = int(input("Enter total seats: "))
    price = float(input("Enter price: "))
    description = input("Enter description: ")
    return title,destination,start_date,end_date,total_seats,price,description
def DisplayTransaction():
    displayTour()
    tour_id = int(input("Enter tour id for transaction"))
    if isTourExists(tour_id):
        sql = "select * from transactions where tour_id = %s and is_deleted = 0"
        values = [tour_id]
        tables = cn.fetchData(sql,values)
        if len(tables) == 0:
            print("Transaction not found")
        else:
            print(f"{'id':<5} {'transaction_date':<12} {'transaction_type':12} {'party_name':24} {'amount':<12} {'payment_mode':10} {'remarks'}")
            print("-"*100)
            income_total = 0
            expense_total = 0 
            for row in tables:
                row['transaction_date'] = row['transaction_date'].strftime("%d-%m-%y")
                print(f"{row['id']:<5} {row['transaction_date']:<12} {row['transaction_type']:12} {row['party_name']:24} {row['amount']:<12} {row['payment_mode']:10} {row['remarks']}")
                if row['transaction_type'] == 'Income':
                    income_total = income_total + row['amount']
                if row['transaction_type'] == 'Expense':  
                    expense_total = expense_total + row['amount']
            print("-"*100)
            print(f"total Income = {income_total}")
            print(f"total expense = {expense_total}")
            print(f"profit/loss = {income_total - expense_total}")
def acceptTransactionInput():
    transaction_date = input("Enter transaction date ")
    party_name = input("Enter party name")
    amount = int(input("Enter amount"))
    transaction_type = input("\nPress 1 for income \nPress 2 for expense")
    mode = input("Payment mode (Cash/UPI/cheque/Bank Transfer)")
    remarks = input("Enter remarks")
    return transaction_date,party_name,amount,transaction_type,mode,remarks
def isTransactionExists(transaction_id):
    sql = "select id from transactions where id = %s"
    values = [transaction_id]
    tables = cn.fetchData(sql,values) #return list of dictionary
    if len(tables) == 0:
        print("Transaction id is not valid")
        return -1
    else: 
        return 1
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
             title,destination,start_date,end_date,total_seats,price,description = acceptTourInput()
             values = [title,destination,start_date,end_date,total_seats,price,description]
             cn.runSQL(sql,values)
             print("Tour inserted successfully.....")
             key = input("Press any key to continue")

        elif sub_choice == 2:
            #update tour
            displayTour()
            tour_id = int(input("Enter tour id to delete tour"))
            if isTourExists(tour_id):
                title,destination,start_date,end_date,total_seats,price,description = acceptTourInput()         
                sql = "update tours set title=%s, destination=%s, start_date=%s, end_date=%s, total_seats=%s, price=%s, description=%s where id=%s"
                values = [title,destination,start_date,end_date,total_seats,price,description,tour_id]
                cn.runSQL(sql,values)
                print("Tour has been updated successfully")
        elif sub_choice == 3:
            displayTour()
            tour_id = int(input("Enter tour id to delete tour"))
            if isTourExists(tour_id) == 1:
                sql = "update tours set is_deleted=1 where id=%s"
                values = [tour_id]
                cn.runSQL(sql,values)
                print("tour has been deleted successfully")

        elif sub_choice == 4:
             displayTour()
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
                displayTour()
                tour_id = int(input("Enter tour id for transaction"))
                if isTourExists(tour_id):
                    transaction_date,party_name,amount,transaction_type,mode,remarks = acceptTransactionInput()
                    sql = "insert into transactions (tour_id, transaction_date, transaction_type, party_name, amount, payment_mode, remarks) values (%s,%s,%s,%s,%s,%s,%s)"
                    values = [tour_id,transaction_date,transaction_type,party_name,amount,mode,remarks]
                    cn.runSQL(sql,values)
                    print("Transaction added successfully ")

            elif sub_choice == 2:
                DisplayTransaction()
                transaction_id = int(input("Enter transaction id "))
                if isTransactionExists(transaction_id) == 1:
                    transaction_date,party_name,amount,transaction_type,mode,remarks = acceptTransactionInput()
                    sql = "update transactions set transaction_date=%s, transaction_type=%s, party_name=%s, amount=%s, payment_mode=%s, remarks =%s where id =%s"
                    values = [transaction_date,transaction_type,party_name,amount,mode,remarks,transaction_id]
                    cn.runSQL(sql,values)
                    print("Transaction updated successfully")
            elif sub_choice == 3:
                DisplayTransaction()
                transaction_id = int(input("Enter transaction id "))
                if isTransactionExists(transaction_id) == 1:
                    sql = "update transactions set is_deleted=1 where id = %s"
                    values = [transaction_id]
                    cn.runSQL(sql,values)
                    print("Transaction deleted successfully")
            elif sub_choice == 4:
                DisplayTransaction()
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
                report_choice = int(input("Press 1 for all transaction\nPress 2 for specific tour transaction"))
                if report_choice == 1:
                    sql = "SELECT tr.title,t.* FROM transactions t, tours tr WHERE t.tour_id = tr.id and MONTH(transaction_date) = MONTH(CURDATE()) AND YEAR(transaction_date) = YEAR(CURDATE()) AND t.is_deleted = 0 ORDER BY transaction_date DESC;"
                    values = None
                elif report_choice == 2:
                    displayTour()
                    tour_id = int(input("Enter tour id"))
                    sql = "SELECT tr.title,t.* FROM transactions t, tours tr WHERE t.tour_id = tr.id and tour_id=%s and MONTH(transaction_date) = MONTH(CURDATE()) AND YEAR(transaction_date) = YEAR(CURDATE()) AND t.is_deleted = 0 ORDER BY transaction_date DESC;"
                    values = [tour_id]
                else:
                    print("invalid choice")
                if report_choice == 1 or report_choice == 2:
                    table = cn.fetchData(sql,values)
                    print(len(table))
                    if len(table) == 0:
                        print("No transaction found")
                    else:
                        print(f"{'id':<4} {'tran date':10} {'title':24} {'party_name':30} {'transaction_type':10}  {'amount':>12} {'mode':12}")
                        print("-"*100)
                        income_total = 0
                        expense_total = 0
                        for row in table:
                            row['transaction_date'] = dt.strftime(row['transaction_date'],"%d-%m-%Y")
                            print(f"{row['id']:<4} {row['transaction_date']:10} {row['title']:24} {row['party_name']:30} {row['transaction_type']:10}  {row['amount']:>12} {row['payment_mode']:12}")
                            if row['transaction_type'] == 'Expense':
                                expense_total = expense_total + row['amount']
                            elif row['transaction_type'] == 'Income':
                                income_total = income_total + row['amount']

                        print(f"Income Total = {income_total} Expense Total = {expense_total}")
                        if income_total>expense_total:
                            print("Profit ",(income_total - expense_total))
                        else:
                            print("Loss ",(expense_total - income_total))

            elif sub_choice == 2:
                print("view last 4 month transaction")
                report_choice = int(input("Press 1 for all transaction\nPress 2 for specific tour transaction"))
                if report_choice == 1:
                    sql = "SELECT tr.title, t.* FROM transactions t JOIN tours tr ON t.tour_id = tr.id WHERE t.transaction_date >= DATE_SUB(CURDATE(), INTERVAL 120 DAY) AND t.transaction_date <= CURDATE() AND t.is_deleted = 0 ORDER BY t.transaction_date DESC;"
                    values = None
                elif report_choice == 2:
                    displayTour()
                    tour_id = int(input("Enter tour id"))
                    sql = "SELECT tr.title, t.* FROM transactions t JOIN tours tr ON t.tour_id = tr.id WHERE tour_id=%s and t.transaction_date >= DATE_SUB(CURDATE(), INTERVAL 120 DAY) AND t.transaction_date <= CURDATE() AND t.is_deleted = 0 ORDER BY t.transaction_date DESC;"
                    values = [tour_id]
                else:
                    print("invalid choice")
                if report_choice == 1 or report_choice == 2:
                    table = cn.fetchData(sql,values)
                    print(len(table))
                    if len(table) == 0:
                        print("No transaction found")
                    else:
                        print(f"{'id':<4} {'tran date':10} {'title':24} {'party_name':30} {'transaction_type':10}  {'amount':>12} {'mode':12}")
                        print("-"*100)
                        income_total = 0
                        expense_total = 0
                        for row in table:
                            row['transaction_date'] = dt.strftime(row['transaction_date'],"%d-%m-%Y")
                            print(f"{row['id']:<4} {row['transaction_date']:10} {row['title']:24} {row['party_name']:30} {row['transaction_type']:10}  {row['amount']:>12} {row['payment_mode']:12}")
                            if row['transaction_type'] == 'Expense':
                                expense_total = expense_total + row['amount']
                            elif row['transaction_type'] == 'Income':
                                income_total = income_total + row['amount']

                        print(f"Income Total = {income_total} Expense Total = {expense_total}")
                        if income_total>expense_total:
                            print("Profit ",(income_total - expense_total))
                        else:
                            print("Loss ",(expense_total - income_total))
            elif sub_choice == 3:
                report_choice = int(input("Press 1 for all transaction\nPress 2 for specific tour transaction"))
                if report_choice == 1:
                    sql = "SELECT tr.title, t.* FROM transactions t JOIN tours tr ON t.tour_id = tr.id WHERE t.transaction_date >= DATE_SUB(CURDATE(), INTERVAL 365 DAY) AND t.transaction_date <= CURDATE() AND t.is_deleted = 0 ORDER BY t.transaction_date DESC;"
                    values = None
                elif report_choice == 2:
                    displayTour()
                    tour_id = int(input("Enter tour id"))
                    sql = "SELECT tr.title, t.* FROM transactions t JOIN tours tr ON t.tour_id = tr.id WHERE tour_id=%s and t.transaction_date >= DATE_SUB(CURDATE(), INTERVAL 365 DAY) AND t.transaction_date <= CURDATE() AND t.is_deleted = 0 ORDER BY t.transaction_date DESC;"
                    values = [tour_id]
                else:
                    print("invalid choice")
                if report_choice == 1 or report_choice == 2:
                    table = cn.fetchData(sql,values)
                    print(len(table))
                    if len(table) == 0:
                        print("No transaction found")
                    else:
                        print(f"{'id':<4} {'tran date':10} {'title':24} {'party_name':30} {'transaction_type':10}  {'amount':>12} {'mode':12}")
                        print("-"*100)
                        income_total = 0
                        expense_total = 0
                        for row in table:
                            row['transaction_date'] = dt.strftime(row['transaction_date'],"%d-%m-%Y")
                            print(f"{row['id']:<4} {row['transaction_date']:10} {row['title']:24} {row['party_name']:30} {row['transaction_type']:10}  {row['amount']:>12} {row['payment_mode']:12}")
                            if row['transaction_type'] == 'Expense':
                                expense_total = expense_total + row['amount']
                            elif row['transaction_type'] == 'Income':
                                income_total = income_total + row['amount']

                        print(f"Income Total = {income_total} Expense Total = {expense_total}")
                        if income_total>expense_total:
                            print("Profit ",(income_total - expense_total))
                        else:
                            print("Loss ",(expense_total - income_total))
            elif sub_choice == 4:
                displayTour()
                tour_id = int(input("Enter tour id"))
                sql = "SELECT tr.title, t.* FROM transactions t JOIN tours tr ON t.tour_id = tr.id WHERE tour_id=%s and t.is_deleted = 0 ORDER BY t.transaction_date DESC;"
                values = [tour_id]
                table = cn.fetchData(sql,values)
                print(len(table))
                if len(table) == 0:
                    print("No transaction found")
                else:
                    print(f"{'id':<4} {'tran date':10} {'title':24} {'party_name':30} {'transaction_type':10}  {'amount':>12} {'mode':12}")
                    print("-"*100)
                    income_total = 0
                    expense_total = 0
                    for row in table:
                        row['transaction_date'] = dt.strftime(row['transaction_date'],"%d-%m-%Y")
                        print(f"{row['id']:<4} {row['transaction_date']:10} {row['title']:24} {row['party_name']:30} {row['transaction_type']:10}  {row['amount']:>12} {row['payment_mode']:12}")
                        if row['transaction_type'] == 'Expense':
                            expense_total = expense_total + row['amount']
                        elif row['transaction_type'] == 'Income':
                            income_total = income_total + row['amount']

                    print(f"Income Total = {income_total} Expense Total = {expense_total}")
                    if income_total>expense_total:
                        print("Profit ",(income_total - expense_total))
                    else:
                        print("Loss ",(expense_total - income_total))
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