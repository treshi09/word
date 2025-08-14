#Write a program to print the numbers in reverse order beginning from the number entered by the user.

number = int(input("ENTER THE FIRST NUMBER: "))


for i in range(number,-1,-1):
    print(i, end = " ")