a=int(input("enter the first number"))
b=int(input("enter the second number"))
c=int(input("enter the third number"))
if a>=b and a>=c:
    print("a is largest number",a)
elif b>=a and b>=c:
    print("b is the largest number",b)
else :
    print("c is the largest number",c)


To take inputs one line



a,b,c=map(int,input("enter the  numbers a,b and c").split(","))
if a>=b and a>=c:
    print("a is largest number",a)
elif b>=a and b>=c:
    print("b is the largest number",b)
else :
    print("c is the largest number",c)