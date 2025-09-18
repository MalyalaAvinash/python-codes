s=str(input("enter the string"))
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
count=0
for i in d:
    if d[i]>=count:
        count=d[i]
        mostreapeted=i
print("most rereated",mostreapeted)
print(count)
