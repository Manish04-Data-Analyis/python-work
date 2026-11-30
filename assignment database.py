# import pymysql
# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise'
# )
# cursor=mydb.cursor()
# a="create database db3"
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")

# import pymysql
# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='db3'
# )
# cursor=mydb.cursor()
# a=("create table student(id int,name varchar(30),age int,grade varchar(20),city varchar(30))")
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")

import pymysql
mydb=pymysql.connect(
    host='localhost',
    user='root',
    password='nexrise',
    database='db3'
)
cursor=mydb.cursor()
# a="insert into student(id,name,age,grade,city)values(%s,%s,%s,%s,%s)"
# a1=[(1,'manish',23,'A','kangra'),(2,'abhishek',20,'A','dharamshala'),(3,'rahul',19,'A','kangra'),(4,'akshay',21,'A','palampur'),(5,'ankit',22,'A','kullu'),(6,'abhay',23,'A','palampur')]
# cursor.executemany(a,a1)
# mydb.commit()
# cursor.close()
# print("done")

# a="select * from student"
# cursor.execute(a)
# result=cursor.fetchall()
# for i in result:
#     print(i)
# mydb.commit()
# cursor.close()
# print("done")

# a="update student set city='delhi' where id=1"

# a="update student set grade='A' where age>20;"

# a="update student set grade='B' where age<=20;"

# a="delete from student where age<16;"

a="delete from student"
cursor.execute(a)
mydb.commit()
cursor.close()
print("done")