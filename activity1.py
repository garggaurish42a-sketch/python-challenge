def add(a,b):
    return(a+b)
def sub(a,b):
    return(a-b)
def div(a,b):
    return(a/b)
except ZeroDivisionError:
    print("the division could not be done with zero")
def mul(a,b):
    return(a*b)
a=float(input("enter the first number"))
b=float(input("enter the second number"))
choice=int(input("please enter your choice:1add/2subract/3division/4multiply"))
if choice==1:
    result=a+b
    print("the addition of two numbers is:,result")
if choice==2:
    result=a-b
    print("the subtraction of two numbers is:,result")
if choice==3:
    result=a/b
    print("the division of two numbers is:,result")
if choice==4:
    result=a*b
    print("the multiplication of two numbers is:,result")
except ValueError:
    print("this value is invalid")
