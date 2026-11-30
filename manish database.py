# import pymysql 

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise'
# )
# cursor=mydb.cursor()
# a="create database db2"
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")


# import pymysql 

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='db2'
# )
# cursor=mydb.cursor()
# a="create table student(id int,name varchar(30),course varchar(30),address varchar(30))"
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")

# import pymysql 

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='db2'
# )
# cursor=mydb.cursor()
# a="insert into student(id,name,course,address)values(%s,%s,%s,%s)"
# id=int(input("enter id:"))
# name=input("enter name:")
# course=input("enter course:")
# address=input("enter address:")

# values=(id,name,course,address)
# cursor.execute(a,values)
# mydb.commit()
# cursor.close()
# print("done")

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='db2'
# )
# cursor=mydb.cursor()
# a="update student set name='sohan' where id=1"
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")

import pymysql

mydb=pymysql.connect(
    host='localhost',
    user='root',
    password='nexrise',
    database='db2'
)
cursor=mydb.cursor()
# a="update student set name='ram',course='dm',address='dharamshala' where id=1"
a="delete from student where id=1"
cursor.execute(a)
mydb.commit()
cursor.close()
print("done")
