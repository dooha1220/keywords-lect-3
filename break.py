# Take user input
a = input("Enter a word: ")

# Program to check use of 'break' keyword
for i in a:  # iterate through each character
    if i == 'A':  # condition 1
        print("A is found")
        break  # break statement exits the loop
else:
    # This part executes only if the loop completes without 'break'
    print("A not found")
