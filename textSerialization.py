import os
from nltk import sent_tokenize

# import nltk

# nltk.download('punkt_tab')
file = input("Enter file Name :")
file += '.txt'
f = open(file,'r')
content = f.read()
s_tokenize = sent_tokenize(content)
print("Original Content \n", content)
print("Sentence tokanize")
print(s_tokenize)
print("No of sentences = ", len(s_tokenize))
