num = int(input("Enter the end number: "))
num1 = 0
num2 = 1

print("Fibonacci series:")

while num1 <= num:
    print(num1)
    num3 = num1 + num2
    num1 = num2
    num2 = num3

#-----------------------------------------------------------------

print("\n","\n")

#-----------------------------------------------------------------

num = int(input("Enter a number: "))

num1 = 0
num2 = 1

found = False

while num1 <= num:
    if num1 == num:
        found = True
        break
    num3 = num1 + num2
    num1 = num2
    num2 = num3

if found:
    print("Your number is part of the Fibonacci series")
else:
    print("Your number is not part of the Fibonacci series")