def add(a,b):
    return(a+b)

def subtract(a,b):
    return(a-b)

def multiply(a,b):
    return(a*b)

def division(a,b):
    return(a//b)

try:
    a=int(input("Enter a number"))
    b=int(input("Enter another number"))
except ValueError:
 print("Only numbers are allowed")
value = int(input("Choose an option 1 for addition, 2 for subtraction, 3 for multiplication and 4 for division"))
1 =="addition"
2 == "subtraction"
3 =="multiplication"
4 == "division"

if value==1:
        result=add(a,b)
        print("The answer for addition is", result)

elif value==2:
        result=subtract(a, b)
        print("The answer for subtraction is,", result)
elif value==3:
        result=multiply(a,b)
        print("The answer for multipliction is,",result)

elif value==4:
        result=division(a,b)
        print("The answer for division is",result) 

