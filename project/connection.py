import mysql.connector as con 
from mysql.connector import Error
try:
    #create variables 
    hostname = "localhost"
    database_name = "py39"
    user_name = "root"
    password = ""
    port_no = "3306"
    #connect with database
    database = con.connect(host=hostname,database=database_name,passwd=password,user=user_name,port=port_no)
    print("Connection created...")
except con.Error as e:
    print("Error occurred please read detail")
    print(e.errno)
    print(e.msg)

#create function to run insert, update, and delete sql statement
def runSQL(sql, values):
    cursor = database.cursor()
    try:
        cursor.execute(sql, values)
        database.commit()
    except Error as e:
        print(e.errno)
        print(e.msg)
        print("oops something went wrong, please contact developer")
    finally:
        cursor.close()

#crate function to run select statement
def fetchData(sql,values=None):
    cursor = database.cursor(dictionary=True)
    try:
        if values == None:
            cursor.execute(sql)
        else:
            cursor.execute(sql,values)
    except Error as e:
        print(e.errno)
        print(e.msg)
        print("oops something went wrong, please contact developer")
        return None
    else:
        table = cursor.fetchall()
        return table 
        