def is_palindrome(word):
    word = word.lower().replace(" ", "")  
    return word == word[::-1]

# Take input from user
text = input("Enter a word or number: ")

if is_palindrome(text):
    print("Palindrome")
else:
    print("Not a Palindrome")
