###Q1
# m1=int(input())
# m2=int(input())
# m3=int(input())
# m4=int(input())
# m5=int(input())

# total=m1+m2+m3+m4+m5
# percentage=total/5
# print(percentage)

# if percentage>=90:
#     print("A+")
# elif percentage>=75:
#     print("A")
# elif percentage>=60:
#     print("B")
# elif percentage>=35:
#     print("C")
# else: 
#     print("Fail")


####Q2
# balance= 20000
# withdraw= int(input("Enter amount you want to withdraw:"))

# if withdraw<= balance:
#     balance-=withdraw
#     print("Collect your cash")
#     print("Remaining balance:", balance)
# else:
#     print("Insufficient Balance") 


####Q3
# nums=[10,30,4,8,6,13]
# largest=nums[0]
# smallest=nums[0]

# for n in nums:
#     if n> largest:
#         largest=n
#     if n<smallest:
#         smallest=n
# print(largest)
# print(smallest)


####Q4
# a= int(input("enter no.:"))
# count=0
# n=abs(a)

# if n==0:
#     count=1
# else:
#     while n>0:
#         n=n//10
#         count=count+1
# print(count)