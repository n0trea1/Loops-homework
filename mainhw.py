num = int(input("Enter number to be checked: "))

flag = False

if num>0:
     # check for Armstrong number
    power = len(str(num))
sum_of_powers = 0

for digit in str(num):
    sum_of_powers += int(digit) ** power

if num == sum_of_powers:
    flag = True

if flag:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
