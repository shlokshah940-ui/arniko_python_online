#s= int("hello")
#print(s)


'''a=45
b="234"
print(a+b)'''


'''a=4
b=0
print(a / b)'''

# try:
   # risky code
#except:
    # fall back statement






'''try:
    s=int("hloo")
    print(s)
    print(type(s))
except:
    print("exception occurred!")  
finally:
    print("code ended")'''
    
    
    
    
# WAP to ask the two number from user and perform division operation 
''''try:
    num1=(input("enter the 1st num"))
    num2=(input("enter the 2st num"))     
    division =num1/num2
except  ValueError :
    print("value error occurerd")
except TypeError:
    print("type error occured")
except ZeroDivisionError:
    print("zero division rror occured")
else:
    print(division)
finally:
    print("program ended")  '''
    
    
    
    
'''list1=[12,"hello",45]
try:
    
 print(list1[3]) 
except IndexError:
    print("index is out of range")   '''
    
    
    
    
list1=["123","45","hello","python",100]     
# convert the each element of list to integer if computer otherwise replace the incompatible element with "Invalid"
converted_list=[]

for element in list1:
    try:
        converted_list.append(int(element))
    except ValueError:
        converted_list.append("invalid")
print(converted_list)            
    
    
    
    
         
         