# progarm to count  up to 10
''''count=0
while count <= 10:
    print (count)
    count+=1'''''''''''






# WAP a program to perform the factorial of the given input number
num= int(input("enter any number"))
 
#condition for  no factorial of negative number

if num<0:
    print(" no factorial for negative number")
elif num==0 or num==1:
    print(f" the factorial of {num}is 1")

else:
    factorial_result= 1
    for i in range(1,num+1):
        factorial_result= factorial_result*i
    print(factorial_result)

                                                                   


  