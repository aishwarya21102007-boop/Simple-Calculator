print("Simple Calculator")

a = float(input("First number: "))
b = float(input("Second number: "))

print("Add:", a + b)
print("Subtract:", a - b)
print("Multiply:", a * b)

if b != 0:
    print("Divide:", a / b)
else:
    print("Cannot divide by zero")
