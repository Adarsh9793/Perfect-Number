number = int(input("Enter a number: "))
sum = 0
for i in range(1,number):
    if number % i == 0:
        sum += i
if sum == number:
    print("Perfect number")
else:
    print("Not a perfect number")