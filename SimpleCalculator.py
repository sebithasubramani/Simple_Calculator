'''Simple Calculator 
Handles multiple operations + error handling'''
print("Simple Calculator")
num=int(input("Enter the Length of Number you want to calculate (min 2):"))
i=1
if num < 2:
    print("Need Atleast 2 numbers to calculate")
else:
    a=int(input("Enter a Number:"))
    if a!=-1:
        c=input("Choose your Operation + , - ,* ,/ :")
        for i in range(1):
            b=int(input("Enter a Number:"))
            i=i+1
            if c=="+":
                a=a+b
                print("The Addition is:",a)
            elif c=="-":
                a=a-b
                print("The Subtraction is:",a)
            elif c=="*":
                a=a*b
                print("The Multiplication is:",a)
            elif c=="/":
                a=a/c
                print("The Division is:",a)
            else:
               print("Invalid Operation")

            

