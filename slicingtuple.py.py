t=tuple(map(int,input("enter the tuple").split(" ")))
i=int(input("enter the index value"))
t1=(t[0:i])
t2=(t[i+1:])
t3=t1+t2
print(t3)