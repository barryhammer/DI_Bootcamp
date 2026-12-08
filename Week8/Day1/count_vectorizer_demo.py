from sklearn.feature_extraction.text import CountVectorizer

docs = ['This is the first document.','This document is the second document.','And this is the third one.', 'This one is the 4th']

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(docs)

print("Feature names:", vectorizer.get_feature_names_out())
print("Vectorized representation:\n", X.toarray())
