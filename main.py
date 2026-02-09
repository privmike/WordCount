import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from mpl_toolkits.mplot3d.art3d import rotate_axes

userGivenText = input("Please enter a text: ")

if  len(userGivenText) <=0:
    print("Input Empty")

if len(userGivenText) > 2048 :
    print("Invalid Input")


arrayOfWords = userGivenText.split()

dictionaryOfWord = {}

for word in arrayOfWords:
    if word not in dictionaryOfWord.keys():
        dictionaryOfWord.update({word:1})
        # dictionaryOfWord.update[word] = 1
    else:
        temp = dictionaryOfWord.get(word)
        temp +=1
        dictionaryOfWord.update({word : temp})

        # dictionaryOfWord.update[word] += 1

sortDescFreq = sorted(dictionaryOfWord.items(), key= lambda x:x[1], reverse=True)
print(sortDescFreq)
word, freq = zip(*sortDescFreq)

tabledata = {"Word" : word,"Frequency" : freq}


df = pd.DataFrame(tabledata)
print(df)

plt.figure(figsize=(10,5))
plt.bar(word, freq, color='skyblue')

plt.xlabel('Words')
plt.ylabel('Frequency')
plt.title('Word Frequency Analysis')

plt.tight_layout
plt.show()

