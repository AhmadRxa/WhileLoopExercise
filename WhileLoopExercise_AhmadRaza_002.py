#Question no.1
i = 1
while i <= 10:
    print(i)
    i += 1

#Question no.2
num = int(input("Enter a starting number: "))
while num >= 0:
    print(num)
    num -= 1

#Question n.3
n = int(input("Enter a positive number: "))
i = 1
total = 0
while i <= n:
    total += i
    i += 1
print("Sum:", total)

#Question no.4
num = int(input("Enter a number: "))
i = 1
while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1

#Question no.5
num = int(input("Enter a positive number: "))
while num <= 0:
    print("Invalid! Try again.")
    num = int(input("Enter a positive number: "))
print("You entered:", num) 

#Question no.6
password = "admin123"
user_input = input("Enter password: ")
while user_input != password:
    print("Wrong password!")
    user_input = input("Enter password: ")
print("Access granted!")

#Question no.7
num = int(input("Enter a number: "))
count = 0
if num == 0:
    count = 1
else:
    while num != 0:
        num //= 10
        count += 1
print("Number of digits:", count)

#Question no.8
total = 0
num = int(input("Enter a number (0 to stop): "))
while num != 0:
    total += num
    num = int(input("Enter a number (0 to stop): "))
print("Final total:", total)

#Question no.9
num = 101
while True:
    if num % 7 == 0:
        print("First multiple of 7 greater than 100 is:", num)
        break
    num += 1

#Question no.10
secret = 25
guess = int(input("Guess the number: "))
attempts = 1
while guess != secret:
    if guess > secret:
        print("Too high!")
    else:
        print("Too low!")
    guess = int(input("Guess again: "))
    attempts += 1
print("Correct! Attempts:", attempts)
