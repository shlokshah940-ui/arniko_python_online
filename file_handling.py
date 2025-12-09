#f=open ("file_path","mode")
## creating a file  
''''file_path="newfile.txt"
f=open(file_path,"x")
print(f.name)
print(f.mode)'''


# writing something in the file 

'''f=open("newfile.txt","w")
f.write(f"hello,this is my  line\n")
f.write(f"seconfd line\n")
f.write(f"third line\n")
f.close()'''



#f=   open("newfile.txt","r")
#data=f.read()
#print(data)
#line1=

'''with open("newfile.txt","r")as f:
    content=f.read()
    print(content)'''
    
    
    
    
#     to append  something in the file
'''with open ("newfile.txt","a")as f:
    f.write("this is the recentely added content")'''




#to copy the content from one file to another file
# creating new file for write
'''with open("newfile.txt","r")as f1:
    conent=f1.read()
with open("note.txt","w")as f2:
    f2.write(conent)'''
    
    
    
    
