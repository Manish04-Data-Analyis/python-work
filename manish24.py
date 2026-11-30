#### oops
# class Student():
#     def a (self,name,age):
#         print(f"my name is{name} and my {age}")
# obj=Student()
# obj.a("abc",24)
# obj1=Student()
# obj1.a("riya",45)

# class Employee():
#     def a (self,name,salary,age):
#         self.name=name
#         self.salary=salary
#         self.age=age
#     def show(self):
#         print(f"my name is {self.name} salary is{self.salary} and age is {self.age}")

#     def work(self):
#         print("done by nakul")

# obj=Employee()
# obj.a("nakul",30000,23)
# obj.show()
# obj.work()

# class A():
#     def __init__(self):
#         self.num1=int(input("enter no."))
#         self.num2=int(input("enter no."))
    
#     def add(self):
#         print(f"addition of two no.is {self.num1+self.num2}")

 
#     def sub(self):
#         print(f"subtraction of two no.is {self.num1-self.num2}")


#     def mul(self):
#         print(f"multiplication of two no.is {self.num1*self.num2}")

# obj=A()
# obj.add()
# obj.sub()
# obj.mul()


# ## single inheritence

# class A():
#     def a(self):
#         print("parent calss")

# class B(A):
#     def b(self):
#         print("chlid class")

# obj=B()
# obj.a()
# obj.b()

# ### multiple
# class A():
#     def a(self):
#         print("parentA")

# class B():
#     def b(self):
#         print("parentB")
# class C(A,B):
#     def c(self):
#         print("child class")

# obj=C()
# obj.a()
# obj.b()
# obj.c()

# ###multilevel

# class A():
#     def a(self):
#         print("parentA")

# class B(A):
#     def b(self):
#         print("parentB")
# class C(B):
#     def c(self):
#         print("child class")

# obj=C()
# obj.a()
# obj.b()
# obj.c()

# ##hirerchical

# class A():

#     def a(self):
#         print("parent")

# class B(A):
#     def b(self):
#         print("child 1")
# class C(A):
#     def c(self):
#         print("child 2")

# obj=B()
# obj.a()
# obj.b()

# obj1=C()
# obj.a()
# obj1.c()


# ### hybrid inheritence

# class A():
    
#     def a(self):
#         print("parent")

# class B(A):
#     def b(self):
#         print("child 1")
# class C(A):
#     def c(self):
#         print("child 2")

# class D(B,C):
#     def d(self):
#         print("child of b and c")

# obj=D()
# obj.a()
# obj.b()
# obj.c()
# obj.d()