import mysql.connector as con 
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
