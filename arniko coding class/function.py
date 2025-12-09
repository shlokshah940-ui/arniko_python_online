# defining the  function

''''def first_function():
    print("hello python programmer")

first_function()#function call
first_function() #function call
first_function()    #function call
first_function()    #function call
first_function()    #function call
first_function()    #function call'''



# parameters 
# input  of the function for the functional block execution

'''def second_fun(name,age): #parameter
    print(f"hello{name}!")
    print(f"you are{age}yerar old")
    
second_fun("virat kohli",34) # argument''' 


#     sun two number and print the result  using function
'''def sum_number(num1,num2):
    sum=num1+num2
    multiply=num1*num2
    divide=num1/num2
    print(sum,multiply,divide)
    
sum_number(18,17) '''    




# return statement
#def sum_num(num1=45,num2=50):
 #   return num1+num2

#print(sum_num(1,2))
#sum=sum_num()
#print(sum)





# create  a function to add , multiply, divide in one return statement

'''def calc(a,b):
    return a+b,a-b,a*b,a/b
result=calc(45,5)
print(result)


sum, difference ,division,product=result
print(f"sum:{sum}")
print(f"multiply:{product}")
print(f"divide:{division}")
print(f"difference:{difference}")'''


# list length by using the parameter
'''def list_len(list1):
    #print(len(list1))
    
    for i in list1:
        print(i)
list_len([1,2,3,4,"hello","python","student","1223"])'''






# create a multiple function for addition , subtractin,multiplication and division and ask the user to perform which operation to be done and do the task as per input

def addition(a,b):
    return a+b
def subtraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    return a/b
def main():
    
    num1=float(input("enter the first number:"))
    num2=float(input("enter the second number"))
    op=input("enter which opertion to be used(+,-,*,/):")
    # condition statement here:
    if  op =="+":
        sum=addition(num1,num2)
        print(f"sum:{sum}")
    elif op =="-":
        subtraction=subtraction(num1,num2)
        print(f"subtraction : {subtraction }") 
    elif op =="*" :
        product=multiplication(num1,num2) 
        print(f"product:{product}")
    elif op == "/":
        quotient=division (num1,num2)
        print(f"quotient:{quotient:.3f}")
    else:
        print("invalid operation")
main()            
          
          
    































































































