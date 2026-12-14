import os
File = "Student.txt"

def insertdata():
    with open(File,"a") as f:
        roll, name, marks = input("Enter roll name & marks : ").split()

        f.write(roll+" "+name+" "+marks+"\n")
        print("Record inserted...")


def display():
    if not os.path.exists(File):
        print("File Doesnt Exist !!!")
        return

    with open(File,"r") as f:
        data = f.readlines()

    print("Students Details\n")
    for i in data:
        print(i.strip())
    

def searchdata():
    with open(File,"r") as f:
        data = f.readlines()

    r1 = input("Enter roll no to search student : ")
    found = False
    for i in data:
        r,n,m = i.strip().split()
        if r == r1:
            print("Record Found")
            print(i.strip())
            found = True
            break

    if not found:
        print("Record not Found!!!!")


def updatedata():
    with open(File,"r") as f:
        data = f.readlines()
    
        with open(File,"w") as f:
            
            r1 = input("Enter roll no to update student : ")
            found = False

            for i in data:
                r,n,m = i.strip().split()
                if r == r1:
                    n1,m1 = input("Enter new name & marks : ").split()
                    f.write(r+" "+n1+" "+m1+"\n")
                    print("Record updated...")
                    found=True
                else:
                    f.write(i)
        
        if not found:
                print("Record not Found\nCant update !!")


def deletedata():
    with open(File,"r") as f:
        data = f.readlines()
    
        with open(File,"w") as f:
            
            r1 = input("Enter roll no to delete student : ")
            found = False

            for i in data:
                r,n,m = i.strip().split()
                if r == r1:
                    print("Record deleted !!!")
                    found=True
                else:
                    f.write(i)
        
        if not found:
                print("Record not Found\nCant delete !!")
            


ch=0
while(ch!=10):
    print("\n--Students Record Management System--\n")
    print("1-Insert\n2-Update\n3-Delete\n4-Search\n5-Display\n10-Exit")
    print("-------------\n")
    ch = int(input())

    if ch==1:
        insertdata()

    elif ch==2:
        updatedata()

    elif ch==3:
        deletedata()

    elif ch==4:
        searchdata()
    
    elif ch==5:
        display()



# HW
    
# EMS - Employee Management System
# Employee - 
#     attributes -id,name,sall,age,contact,mailid ,doj, index   
#          ex -  1 123 Yahs 34500 23 34343 yash@ 12 jan 2023
#                 index, id,contact, mailid should be unique

#     functionality - add, update,delete, search , display
#             extra - sort by id, age, doj
