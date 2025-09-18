l=[1,-1,1,1,-1,-1,-1]
police=0
unsolvedcases=0
for i in l:
    if i!=-1:
        police=police+i
    else:
        if police > 0:
             police -= 1   
        else:
             unsolvedcases += 1
print(unsolvedcases,"unsolved cases")