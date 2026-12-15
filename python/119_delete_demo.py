#step 1 import connection 
import python.connection as cn 

# step 2 create a cursor
cursor = cn.database.cursor()

# step 3 create variable that has sql statement 
sql = "delete from contact where id = %s"

contact_id = int(input("Enter contact id "))
# step 4 create list 
values = [contact_id]

#step 4 execute sql statement 
cursor.execute(sql,values)

#step 5 save changes 
cn.database.commit()

#step 6 print how many rows effected
print(cursor.rowcount, " record deleted")