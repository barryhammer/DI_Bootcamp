import json
from sklearn.feature_extraction.text import TfidfVectorizer


with open('famous_poems.json', 'r') as f:
    data = json.load(f)

processed_poems = []
#cleaning stopwords
for poem in data:
    tokens = word_tokenize(poem['text'])
    filtered_tokens = [word for word in tokens if not word.lower() in stopwords.words('english') and word.isalpha()]
    processed_poems.append(' '.join(filtered_tokens))

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(processed_poems)

print(vectorizer.get_feature_names_out())
print(X.toarray())