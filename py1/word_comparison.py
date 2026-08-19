#user word subbmission 
word1 = input("Please enter word 1.")
word2 = input("Please enter word 2.")
word3 = input("Please enter word 3.")

#similarity condition 
if word1.lower() == word2.lower() == word3.lower():
    print ("all three are the same")
elif word1.lower() == word2.lower() :
    print ("two words are the same")
elif word1.lower() == word3.lower(): 
    print ("two words are the same")
elif word2.lower() == word3.lower():
    print ("two words are the same")

else:
    print ("there are no words that are the same.")
