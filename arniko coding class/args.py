'''''# args and kwarg
#*args  (variable number pass)



def my_func(*args):
    #print(f"my first argument:{args[0]}")
    #print(f"my second argument:{args[1]}")
    #print(f"my third argument:{args[2]}")
#my_func(23,35,65)'''''

# args and kwarg concept example:  
'''def add_num(*args):
    sum =0
    for i in args:
        sum=sum+i
        print(sum)
        
        
add_num()        
add_num(34)    
add_num(45,56)
add_num(67,78,90)   
add_num(34,56,78,12,43)'''



'''def my_function( **kwargs):
    

    for key , value in kwargs.items():
        
          print(f"{key}:{value}")
my_function(name="kohli" , adress="biratnagar ", section= "sun")'''




def my_function(*args, **kwargs):
    for i in args:
    
       print(i)
    print()
    for key, value in kwargs.items():
        print(f"{key}:{value}")
my_function("shlok",city="brt",state="koshi",contry="nep")        
    
    