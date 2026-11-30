def add(a,b):
    return(a+b)

def subtract(a,b):
    return(a-b)

def multiply(a,b):
    return(a*b)

def division(a,b):
    return(a//b)
a=int(input("Enter a number"))
b=int(input("Enter another number"))

value = int(input("Choose an option one for addition, two for subtraction, three for multiplication and four for division"))
one = "addition"
two = "subtraction"
three = "multiplication"
four = "division"

if value==one:
 result=(a+b)
 print("The answer for addition is", result)

elif value==two:
   result=(a-b)
   print("The answer for subtraction is,", result)

elif value==three:
   result=(a*b)
   print("The answer for multipliction is,",result)

else:
   result=(a//b)
   print("The answer for division is",result) 

