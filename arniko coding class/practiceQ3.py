#1 WAP to check if a number entered by the user is odd or even
'''num=int(input ("enter the number:"))
if num % 2==0:
    print ("even")
else :
    print ("odd")'''
    
    
    
    
    #2 WAP to find the greatest of 3 number entered by the user 


''''a=float(input("enter first number:"))
b=float(input("enter second number"))
c=float(input("enter third number"))
if a>=b and a>=c:
    print('a is greatest')
elif b>=a and b>=c:
    print('b is grestest')
else:
     print('c is greatest')'''
     
     
     
     
     
     
#3 WAP to check if a number is multiple of 7 or not 
'''num=int(input("enter the number:"))
if num % 7 == 0:
  print ( num ,"multiple by 7")
else:
 print ( num ,"not multiple by 7")'''
 
 
#4 WAP to find  the sum of first n number (using while)

''''n=int(input("enter a number:"))
sum=0
i=1

while i<=n:
    sum=sum+i
    i=i+1
    print("sum of first ",n,"number is :",sum)'''
    
    
    
    
# 5WAP to find  the factorial of first n number (using for)

''''n= int(input("enter the number" ))
fact=1
for i in  range (1,n+1):
    fact=fact*i
    print("factorial of " ,i ,"=",fact)'''


 #6 WAP to ask the user to enter a number and check whether it is positive , negative or zero
''''num=float(input("enter the number "))
if num >0:
    print("number is positive")
elif num==0:
    print("number is zero")
else:
    print("negative")'''''
    
    
    
    
    
#7 WAP to input and print its multiplacation table uo to 10 (assignment)   
num=int(input("enter any number"))
for i in range(1,11):
    print(f"{num}*{i}={num*i}")
    
    