#Calculator

def add(A, B):
    return A+B

def subtract(A, B):
    return A-B

def multiply(A, B):
    return A*B

def divide(A, B):
    return A/B

print("Please select the operation.")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Please enter choice (1 / 2 / 3 / 4): ")

Num1 = int(input("Please enter the first number: "))

Num2 = int(input("Please enter the second number: "))

if choice == '1':
    print(Num1, "+", Num2, " = ", add(Num1,Num2))
elif choice == '2':
    print(Num1, "-", Num2, " = ", subtract(Num1,Num2))
elif choice == '3':
    print(Num1, "*", Num2, " = ", multiply(Num1,Num2))
elif choice == '4':
    print(Num1, "/", Num2, " = ", divide(Num1,Num2))
else:
    print("Incorrect option")
