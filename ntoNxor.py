def XOR(n):
    if n%4==1:
        print(1)
    if n%4==2:
        print(n+1)
    if n%4==3:
        print(0)
    if n%4==0:
        print(n)
l,r=map(int,input().split())
a=XOR(r)
b=XOR(l-1)
print(a^b)
