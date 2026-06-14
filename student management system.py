# Student management system:

num_student=int(input("Enter number of student:"))
for i in range(1,num_student+1):
    print("\nstudent",i)
    Name=input("Enter Name of student:")
    
    m1=float(input("Enter Python marks:"))
    m2=float(input("Enter Maths marks:"))
    m3=float(input("Enter English marks:"))
    total=m1+m2+m3
    average=total/3
    print("Name:",Name)
    print("total:",total)
    print("average:",average)
    
    if average>=90:
         print("grade:A")
    elif average>=75:
         print("grade:B")
    elif average>=60:
         print("grade:C")
    else:
         print("grade:FAIL")


                      
