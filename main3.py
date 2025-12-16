import nltk
import string
import matplotlib.pyplot as plt
from nltk.corpus import gutenberg, stopwords
from collections import Counter

nltk.download('gutenberg')
nltk.download('stopwords')

text = gutenberg.raw('chesterton-brown.txt')

words = text.split()

print(len(words))

freq = Counter(words)
top10 = freq.most_common(10)
print(top10)

labels = [w for w, c in top10]
values = [c for w, c in top10]

plt.bar(labels, values)
plt.show()

stop_words = stopwords.words('english')

clean_words = []
for word in words:
    word = word.lower()
    if word.isalpha() and word not in stop_words and word not in string.punctuation:
        clean_words.append(word)

clean_freq = Counter(clean_words)
clean_top10 = clean_freq.most_common(10)
print(clean_top10)

labels2 = [w for w, c in clean_top10]
values2 = [c for w, c in clean_top10]

plt.bar(labels2, values2)
plt.show()
