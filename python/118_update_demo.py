import python.connection as cn 

cursor = cn.database.cursor()

sql = "update contact set name=%s, email=%s, mobile=%s, age=%s where id=%s"

values = ['ghanshyam patel','ghanshyam@gmail.com','1478523690',25,10]

cursor.execute(sql,values)

cn.database.commit()

print(cursor.rowcount," record updated ")