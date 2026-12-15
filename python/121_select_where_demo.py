import python.connection as cn 

sql = "select id,name,mobile,email,age from contact where name like %s"

cursor = cn.database.cursor(dictionary=True)

contact_name = input("Enter contact name ")
values = ['%' + contact_name + '%']

cursor.execute(sql,values)

# record = cursor.fetchone()
# print(record)

table = cursor.fetchall()
if len(table) == 0:
    print("Contact not found")
else:
    # print(table)
    print("-"*105)
    print(f"{'id':<6} {'name':36} {'age':<6}  {'email':40} {'mobile':12}")
    print("-"*105)
    count = 0
    for row in table:
        id = row['id']
        name = row['name']
        age = row['age']
        email = row['email']
        mobile = row['mobile']
        print(f"{id:<6} {name:36} {age:<6}  {email:40} {mobile:12}")
    print(f"{count} rows fetched")