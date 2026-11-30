
# class A():
#     def a(self,x,y):
#         print(x,y)
# obj=A()
# obj.a(1,2)

# class A():
#     def a(slef,x=None,y=None,z=None):
#      if x==None and y==None and z==None:
#         print("method overloading here..")
#      elif y==None and z==None:
#         if x>2:
#            print(x**2)
#      elif z==None:
#            print(x+y)
#      else:
#       print(x*y*z)
# obj=A()
# obj.a()
# obj.a(4)
# obj.a(3,7)
# obj.a(10,20,30)

# class A():
#     def a(self):
#         print("method overriding here..")

#     def show(self):
#         print("good morning")
    
# class B(A):
#     def show(self):
#         print("hello")
#         super().show()


# obj=B()
# obj.show()
# obj.a()

# class A():
#     def a(self):
#         print("method overriding here..")

#     def show(self,a,b):
#         print(a+b)
    
# class B(A):
#     def show(self,a,b,c):
#         print(a*b*c)
#         super().show(20,30)
        

# obj=B()
# obj.show(10,20,30)
# obj.a()

# class A():
#     def __init__(self,_a,_b):
#         self._a=_a
#         self._b=_b
    
#     def show(self):
#         print(self._a,self._b)

# class B(A):
#     def b(self):
#         print(self._a,self._b)

# obj=B(10,20)
# obj.show()
# obj.b()



class A():
    def __init__(self,__a,__b):
        self.__a=__a
        self.__b=__b 
     
    def show(self):
        print(self.__a,self.__b)

class B(A):
    def b(self):
        print(self.__a,self.__b)

obj=A(10,20)
obj.show()