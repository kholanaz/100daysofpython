# WRITE A PYTHON PROGRAM TO TRANSLATE A MESSAGE INTO SECRET CODE LAGUAGE. USE THE RULES BELOW TO TRANSLATE NORMAL ENGLISH INTO SECRET CODE LANGUAGE.
# CODING:
# IF THE WORDS CONTAINS AT LEAST 3 CHARACTERS, REMOVE THE FIRST LETTER AND APPEND IT AT THE END 
# NOW APPEND THREE RANDOM CHARACTERS AT THE STARTING AND AT THE END
# ELSE:
#   SIMPLE REVERSE THE STRING
# DECODING:
# IF THE WORD CONTAINS LESS THAN 3 CHARACTERS, REVERSE IT
# ELSE:
#   REMOVE 3 RANDOM CHARACTERS FROM START AND END. NOW REMOVE THE LAST LETTER AND APPEND IT TO THE BEGINNING
  
st = "Ayesha is good"
coding = True 
if(coding):
    if(len(st)>=3):
        st = st[1:] + st[0]
        print(st)

else:
    pass 

st = input("Enter your message")
coding = True 
if(coding):
    r1 = "jhg"
    r2 = "ytr"
    if(len(st)>=3):
        st = r1 + st[1:] + st[0] + r2
        print(st)

else:
    pass 

st = input("Enter your message")
words = st.split(" ")
coding = input("1 for Coding or 0 for Decoding")
coding = True if (coding=="1") else False
print(coding)
if(coding):
    nwords = []
    for word in words:
        if(len(word)>=3):
            r1 = "jhg"
            r2 = "ytr"
            stnew = r1 + word[1:] + word[0] + r2
            nwords.append(stnew)
        else:
            nwords.append(word[::-1])
            print(" ".join(nwords))

else:
    nwords = []
    for word in words:
        if(len(word)>=3):
            stnew = word[3:-3]
            stnew = stnew[-1] + stnew[:-1]
            nwords.append(stnew)
        else:
            nwords.append(word[::-1])
        print(" ".join(nwords))
