l=[1,2,3,4,44,3,3,5,6,7,8]
li=[]
for i in l:
    if l.count(i)%2!=0 and i not in li:
        li.append(i)
print(li)
