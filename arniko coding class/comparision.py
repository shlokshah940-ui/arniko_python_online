#a=56
#b=56
#print(a==b)

'''''
name= "shlok shah"
length_of_name =len(name)
print(length_of_name)
'''''




'''password=input ("enter your password")
min_length=8

is_longer= len(password)>min_length
print(f"the entered password is longer ?:{is_longer}")'''



#create a defulat password and user password must be different or else false
password=input("enter your password:")
min_len=8
max_len=20
default_password="12345678"

is_longer=len(password)> min_len
is_not_defult=(password != default_password)
is_shoter_than_max=len(password)<max_len



print(f"the entered password is longer?:")