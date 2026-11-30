###
# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*(factorial(n-1))
# num=4
# print(factorial(num))

### lambda function
# f=(lambda a,b:a*b)(9,5)
# print(f)

# f=(lambda a:a**4)(7)
# print(f)

# def fun(n):
#     return lambda a:a+n
# s=fun(6)
# print(s(9))

### filter function
# def fun(variable):
#     letter=['a','e','i','o','u']
#     if variable in letter:
#         return True 
#     else:
#         return False 
# seq=['e','b','c','d','a','p','o','l','u']
# result=filter(fun,seq)
# for i in result:
#     print(i)

### map function
# def fun(n):
#     return n*4
# seq=[1,2,3,4,5,6,7,8,9]
# result=map(fun,seq)
# print(list(result))

### reduce function
# import functools
# def fun(a,b):
#     if a>b:
#         return a
#     else:
#         return b
# seq=[4,6,8,9,12,14,17,19,13]
# print(functools.reduce(fun,seq))

 