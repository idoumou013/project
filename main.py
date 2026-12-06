def pgcd(num1 , num2):
    div1 = []
    div2 = []
    multComine = []
    for i in range(1, num1 + 1):
        if num1 % i == 0:
            div1.append(i)
    for i in range(1, num2 + 1):
        if num2 % i == 0:
            div2.append(i)
    for i in div1:
        if i in div2:
            multComine.append(i)
    return max(multComine)
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print("The PGCD of ", num1, " and ", num2, " is: ", pgcd(num1, num2))
