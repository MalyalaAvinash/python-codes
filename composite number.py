num = int(input("Enter a number: "))

if num > 1:
    # check if num has any divisor other than 1 and itself
    for i in range(2, num):
        if num % i == 0:
            print(num, "is a Composite number")
            break
    else:
        print(num, "is NOT a Composite number")
else:
    print(num, "is neither Prime nor Composite")
