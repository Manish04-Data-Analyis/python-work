###floyd's triangle
# num=1
# for i in range(1,5):
#     for j in range(i):
#         print(num,end=" ")
#         num+=1
#     print()

# rows=4
# for i in range(1,rows+1):
#     print("*"*i,end=" ")
#     print(" "*(2*(rows-i)),end="")
#     print("*" * i)
# for i in range(rows-1,0,-1):
#     print("*"*i,end=" ")
#     print(" "*(2*(rows-i)),end="")
#     print("*" * i)

# rows=4
# for i in range(rows):
#     print("" * i,end="")
#     print("*"*(2*(rows-i)-1))
# for i in range(1,rows):
#     print("" * (rows-i-1),end="")
#     print("*"*(2*i+1))

# for i in range(1,6):
#     for j in range (i):
#         if(i+j)%2==0:
#             print("1",end=" ")
#         else:
#             print("0",end=" ")
#     print() 