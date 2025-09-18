t=tuple(map(int,input("enter the tuple").split(" ")))
count=0
for i in t:
    if i>=2:
        count+=1
print(count)