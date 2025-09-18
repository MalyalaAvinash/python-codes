num=int(input("enter the number"))
sum=0
temp=num
while temp>0:
    d=temp%10
    sum=d+sum
    temp=temp//10
if num%sum==0:
    print("niven num")
else:
    print("not niven num")
