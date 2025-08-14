#Write a program to reverse the string entered by the user.

word = input("ENTER A WORD: ")
lenght = len(word)



for i in range(lenght-1,-1,-1):
    print(word[i], end = " ")