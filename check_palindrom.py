#step 1: take string input from user

text = input("Write Word For Check Palindrom:")

#step 2: store original word

original_word = text

#step 3: reverse word

reverse_word = text[::-1]

#step 4: check both are same or not

if (original_word == reverse_word):
    
    print(f"You enterd {original_word} word is palindrom !!! ")

else:
    
    print(f"You entred {original_word} is not palindrom!!")