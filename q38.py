num = int(input("Enter an integer: "))
total = 0
temp = abs(num)

while temp > 0:
    total += temp % 10
    temp //= 10

print("Sum of digits:", total)