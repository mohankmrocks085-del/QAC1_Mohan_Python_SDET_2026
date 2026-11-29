# Check Whether a Number Is Prime or Not
num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not a prime number")
else:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")

#Check Whether a Year Is a Leap Year
year = int(input("Enter a year: "))

if year % 400 == 0:
    print(year, "is a leap year")
elif year % 100 == 0:
    print(year, "is not a leap year")
elif year % 4 == 0:
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

# Find the Factorial of a Number
num = int(input("Enter a number: "))
factorial = 1

if num == 0:
    print("The factorial of 0 is 1")
else:
    for i in range(1, num + 1):
        factorial = factorial * i
    print("The factorial of", num, "is", factorial)

#Generate the Fibonacci Series
n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")

    c = a + b
    a = b
    b = c

#Reverse a String
text = input("Enter a string: ")

reverse = text[::-1]

print("Reversed string:", reverse)

#Check Whether a String Is a Palindrome
text = input("Enter a string: ")

reverse = text[::-1]

if text == reverse:
    print("It is a palindrome")
else:
    print("It is not a palindrome")

#Count the Occurrence of Characters in a String
text = input("Enter a string: ")

count = {}

for char in text:
    if char in count:
        count[char] += 1
    else:
        count[char] = 1

print(count)