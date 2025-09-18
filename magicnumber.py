n=int(input("enter the number"))
sum=0
while n>9:
    while n>0:
          d=n%10
          sum=d+sum
          n=n//10
    n=sum
if n==1:
    print("magic number")
else:
    print("not magic number")