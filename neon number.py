n=int(input("enter the number"))
num=n**2
sum=0
while num>0:
    d=num%10
    sum=d+sum
    num=num//10
if sum==n:
    print("is a neon number")
else:
    print("is not a neon number")