num=int(input("enter the number"))
sum=0
temp=num
fact=1
while temp>0:
    d=temp%10
    for i in range(1,d+1):
        fact=fact*i
    sum=sum+fact
    temp=temp//10
    fact=1
if sum==num:
    print("strong num")
else:
    print("not strong num")

