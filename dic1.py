d={
    'sita':95,
    'aakash':80,
    'anvesh':56,
    'honey':41,
    'mallesh':15,
    'arjun':54,
    'mani':29
}
grade={}
for i in d:
    marks=d[i]
    if marks>90:
        grade[i]='a+'
    else:
        grade[i]='f'
print(grade)