n = int(input("Please enter a number you were like to know the power of: "))
exponent = int(input("Enter the power: "))

result = 1

for i in range(exponent):
    result = result * n

print("Answer is:", result)
