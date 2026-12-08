import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize, sent_tokenize
import spacy

nltk.download('stopwords')
from nltk.corpus import stopwords

# Download the 'punkt_tab' resource
nltk.download('punkt_tab')

#load spaCy's English language model
nlp = spacy.load('en_core_web_sm')

doc = '''Charles Lutwidge Dodgson, better known by his pen name Lewis Carroll, was an English author, poet, mathematician and photographer. His most notable works are Alice's Adventures in Wonderland (1865) and its sequel Through the Looking-Glass (1871).'''

# Tokenize the document
tokens = word_tokenize(doc)

# Remove stop words and non-words for stemming
stop_words = set(stopwords.words('english'))
filtered_tokens_stemming = [word for word in tokens if word.isalnum() and word not in stop_words]

stemmer = PorterStemmer()
stemmed = [stemmer.stem(word) for word in filtered_tokens_stemming] # Use filtered_tokens_stemming here
print('Stemmed:' ,stemmed)

nlp = spacy.load('en_core_web_sm')

#process the text using spaCy
doc = nlp(doc)

# Remove stop words for lemmatization
filtered_doc_lemm = [token.lemma_ for token in doc if token.text.lower() not in stop_words and token.is_alpha] # Define and assign filtered_doc_lemm

print('Lemmatized: ', filtered_doc_lemm) # Print the lemmatized output

""" 
Stemmed: ['charl', 'lutwidg', 'dodgson', 'better', 'known', 'pen', 'name', 'lewi', 'carrol', 'english', 'author', 'poet', 'mathematician', 'photograph', 'hi', 'notabl', 'work', 'alic', 'adventur', 'wonderland', '1865', 'sequel', 'through', '1871']
Lemmatized:  ['Charles', 'Lutwidge', 'Dodgson', 'well', 'know', 'pen', 'name', 'Lewis', 'Carroll', 'english', 'author', 'poet', 'mathematician', 'photographer', 'notable', 'work', 'Alice', 'Adventures', 'Wonderland', 'sequel', 'Looking', 'Glass']
"""