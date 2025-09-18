p=str(input("enter the password"))
fc=0
lc,uc,lwc,dc,spc,cc=1,1,1,1,2,0
sp="!@#$%^&*"
if len(p)>=6 and len(p)<=22:
    lwc=0
for i in range(len(p)):
    if p[i].isupper():
        uc=0
    elif p[i].islower():
        lc=0
    elif p[i].isdigit():
        dc=0
    elif p[i] in sp:
        spc-=1
        if spc<0:
            spc=0
    elif p[i]==p[i+1]:
        cc=1
fc=lc+uc+lwc+dc+spc+cc
print("checks",fc)

