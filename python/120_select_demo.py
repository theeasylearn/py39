import python.connection as cn 

sql = "select id,name,mobile,email,age from contact order by name"

cursor = cn.database.cursor(dictionary=True)

cursor.execute(sql)

# record = cursor.fetchone()
# print(record)

table = cursor.fetchall()
# print(table)
print("-"*105)
print(f"{'id':<6} {'name':36} {'age':<6}  {'email':40} {'mobile':12}")
print("-"*105)
count = 1
for row in table:
    id = row['id']
    name = row['name']
    age = row['age']
    email = row['email']
    mobile = row['mobile']
    print(f"{id:<6} {name:36} {age:<6}  {email:40} {mobile:12}")
    if count%16==0:
        print("-"*105)
        key = input("Press any key to continue")
        print("-"*105)
    count+=1
print(f"{count} rows fetched")