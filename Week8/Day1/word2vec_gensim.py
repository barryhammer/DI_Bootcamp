import nltk
from nltk.tokenize import word_tokenize
from gensim.models import Word2Vec
import gensim.downloader as api
nltk.download('punkt')

dataset = api.load("text8")  # Loading a sample text dataset

tokenized_data = [word_tokenize(doc) for doc in dataset]

model = Word2Vec(sentences=tokenized_data, vector_size=100, window=5, min_count=1, workers=4)

example_result = model.wv.most_similar(positive=['woman', 'king'], negative=['savory'], topn=1)
print(example_result)

#output
# [('queen', 0.7049933075904846)]
"""
The number you see in the output is a measure of the similarity between the resultant vector 
(from the combination of ‘woman’ + ‘king’ - ‘man’) and the vector representation of ‘queen’. 
It’s a cosine similarity score, which ranges from -1 to 1. A score closer to 1 indicates a very 
high degree of similarity.
"""