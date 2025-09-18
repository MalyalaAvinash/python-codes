a=list(map(int,input("enter first list").split(",")))
a.sort()
result=sum(a[:3])
print(result)
