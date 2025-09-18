num=int(input("enter the number"))
sum=0
mul=1
while num>0:
    d=num%10
    sum=sum+d
    mul=d*mul
    num=num//10
if mul==sum:
    print("spy number")
else:
    print("not spy number")