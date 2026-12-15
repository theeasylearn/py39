# step 1 import connection file 
import python.connection as cn 

# step 2 create cursor
cursor = cn.database.cursor()

# step 3 create variable that has sql statement
sql = "insert into contact (name,email,mobile,age) values (%s,%s,%s,%s)"

# accept input from user 
name = input("Enter your name")
email = input("Enter your email address")
mobile = input("Enter your mobile no")
age = int(input("Enter your age"))
# step 4 create list that has 4 values because there are 4 placeholder (%s)
values = [name,email,mobile,age] #list

# step 5 execute sql statement
cursor.execute(sql,values)

# step 6 save changes into database 
cn.database.commit()

print(cursor.rowcount, " no of rows inserted")

