a=list(map(int,input("enter first list").split(",")))
a[0],a[-1]=a[-1],a[0]
print(a)