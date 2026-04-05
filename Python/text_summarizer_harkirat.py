import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# nltk.download('punkt')
# nltk.download('stopwords')

text = """Machine learning is a field of artificial intelligence that focuses on
building systems that learn from data. It is widely used in many applications
such as recommendation systems, image recognition, and natural language processing."""

stop_words = set(stopwords.words("english"))
words = word_tokenize(text)

freq = {}
for word in words:
    if word.lower() not in stop_words:
        freq[word] = freq.get(word, 0) + 1

sentences = sent_tokenize(text)
scores = {}

for sent in sentences:
    for word in word_tokenize(sent):
        if word in freq:
            scores[sent] = scores.get(sent, 0) + freq[word]

summary = max(scores, key=scores.get)

print("Original Text:\n", text)
print("\nSummary:\n", summary)