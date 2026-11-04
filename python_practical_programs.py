# Week 1 - AI & ML Internship

# 1. Addition
a = 10
b = 20
print("Sum =", a + b)

# 2. Even or Odd
num = int(input("Enter a number to check even/odd: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# 3. Largest of three numbers
a = 25
b = 40
c = 30

if a >= b and a >= c:
    print("Largest number is", a)
elif b >= a and b >= c:
    print("Largest number is", b)
else:
    print("Largest number is", c)

# 4. For loop
print("Numbers from 1 to 10:")
for i in range(1, 11):
    print(i)

# 5. While loop
print("While loop:")
i = 1
while i <= 10:
    print(i)
    i += 1

# 6. Function
def square(number):
    return number * number

print("Square of 6 =", square(6))

# 7. List average
marks = [80, 90, 75, 85, 95]
average = sum(marks) / len(marks)
print("Average =", average)

# 8. Factorial
number = 5
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial of 5 =", factorial)

# 9. Multiplication table
print("Multiplication table of 5")
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)

# 10. Sum using while loop
i = 1
total = 0

while i <= 5:
    total += i
    i += 1

print("Sum from 1 to 5 =", total)
