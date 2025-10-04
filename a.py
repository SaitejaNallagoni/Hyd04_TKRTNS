# a="Saiteja"
# print(a.upper())
# print(len(a))
# print(a[0:])
# l1=[1,2,3,'s','a',4,5]
# print(l1.pop())
# print(l1.)
# print(l1)
# print(10,12,34))
# a= int(input("enter the number:"))
# 
# sum=a+b
# area= a*a
# avg=(a+b)/2
# print(avg)
# print((a>=b))
# print(len(a))
# if (a >b and a>c):
#     print("a is greater")
# elif(b>a and b>c):
#     print("b is greater")
# else:
#     print("c is greater")
# if (a%7==0):
#     print("the number is divisible by 7")
# else:
#     print("the number is not divisible by 7")

# list1=[1,2,2,1]
# list2=[1,5,6,4]
# list.pop(2)
# list.sort()
# list.reverse()
# list.remove(1)
# list.append(5)
# list.append(3)
# list.append(2)
# print(list)
# print(list.count(2))
# mov1=input("enter the movie:")
# mov2=input("enter the movie:")
# mov3=input("enter the movie:")
# movies=[mov1,mov2,mov3]
# print(movies)
# copylist=list1.copy()
# copylist.reverse()
# if(list1 == copylist):
#     print("palindrome")
# else:
#     print("not a palindrome")

# i=1
# while i<=100:
#     print(i)
#     i+=1
    
# i=100
# while i>=1:
#     print(i)
#     i-=1
# print("loop is ended")

# i=1
# while i<=10:
#     print(i*5)
#     i+=1
# print("multiplication table of 5")

# i=1
# while i<=10:
#     print(i**2)
#     i+=1

# i=1
# while i<=5:
#     if(i==3):
#         i+=1
#         continue
#     print(i)
#     i+=1

# i=0
# sum=0
# while i<10:
#     i+=1
#     sum+=i
# print(sum)

# sum=0
# for i in range(1,11):
    
#     sum+=i
# print(sum)

# def print_list (list):
#     for i in list:
#         print(i, end=" ")
# list=["sai","teja","ammu","tharun","dimpu"]

# print_list(list)

# def factl(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)
        
# factl(5)

# def even_odd(n):
#     if(n%2==0):
#         print("EVEN")
#     else:
#         print("ODD")
        
# even_odd(32)

# def cal_sum(n):
#      if(n==0):
#           return
#      print(n)
#      # show(n-1)
     
# cal_sum(5)

# f= open("sample.txt","a")
# # data= f.write("this is my first file handling program")
# data=f.read()
# print(data)
# f.close()

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def get_avg(self):
#         sum=0
#         for i in self.marks:
#             sum+=i
#         print("hi",self.name,"your avg score is:",sum/3)
# s1 = Student("sai",[98,97,99])
# s1.get_avg()

# class Account:
#     def __init__(self,bal,accno):
#         self.balance=bal
#         self.account_no=accno
        
#     def debit(self,amount):
#         self.balance-=amount
#         print("Rs.",amount,"was debited")
#         print("remaining amount is:",self.rem_balance())
        
#     def credit(self,amount):
#         self.balance+=amount
#         print("Rs.",amount,"was credited")
#         print("remaining amount is:",self.rem_balance())
    
#     def rem_balance(self):
#         return self.balance
    
# acc1=Account(10000,1234)
# acc1.debit(1500)
# acc1.credit(20000)

# class Cricle:
#     def __init__(self,radius):
#         self.radius=radius
        
#     def Area(self):
#         return (22/7)*self.radius**2
#     def perimeter(self):
#         return 2*(22/7)*self.radius
        
# c1=Cricle(35)
# print(c1.radius)
# print(c1.Area())
# print(c1.perimeter())

class Employee:
    def __init__(self,role,department,salary):
        self.role=role
        self.department=department
        self.salary=salary
    def showDetails(self):
        print("role is:",self.role)
        print("department is:",self.department)
        print("salary is:",self.salary)
        
e1=Employee("data engineer","IT",70000)
e1.showDetails()
# a=int(input())
# print(a*2)