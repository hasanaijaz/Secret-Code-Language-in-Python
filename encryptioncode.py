#Encryption code 
import random
import string

userinput = input("Enter any message: ")
wordsplit = userinput.split()
wordlist = []
   
letters = string.ascii_letters
for word in wordsplit:
    start = "".join(random.choices(letters, k=3))
    end = "".join(random.choices(letters, k=3))
    if (len(word) >= 2):
        first = word[0]
        middle = word[1:-1]
        last = word[-1]
    else:
        first = ""
        middle = word[0]
        last = ""
        
    rawwords = start + middle + first + end + last
    wordlist.append(rawwords)
    
sentence = " ".join(wordlist)
print (sentence)

