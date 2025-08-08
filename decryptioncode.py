# Decryption Code
encmsg = input ("Enter/Paste the encrypted message: ")
encwords = encmsg.split()
sentencelist = []
for eachword in encwords:
    if (len(eachword) >= 8):
        first = eachword[-5]
        middle = eachword[3:-5]
        last = eachword[-1]
    else:
        first = ""
        middle = eachword[3]
        last = ""
        
    finalmsg = first + middle + last
    sentencelist.append(finalmsg)
sentence = " ".join(sentencelist)
print (sentence)    
        