from collections import Counter
import nltk # Import the nltk library
from nltk.tokenize import word_tokenize # Import the word_tokenize function
from nltk.stem import PorterStemmer # Import the PorterStemmer class
from nltk.corpus import stopwords # Import the stopwords module

# Download necessary NLTK resources if not already downloaded
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab') # Download the punkt_tab resource

doc = 'Why, sometimes I`ve believed as many as 6 impossible things before breakfast. There goes the shawl again!'
tokens = word_tokenize(doc)

stemmer = PorterStemmer()
stemmed = [stemmer.stem(word) for word in tokens]
filtered_words = [word for word in tokens if not word.lower() in stopwords.words('english')]

bow = Counter(filtered_words)
print(bow)