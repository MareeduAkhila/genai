from sklearn.feature_extraction.text import TfidfVectorizer
senetences=["Apple is a fruit,"
            "Apple is a company"]
a=TfidfVectorizer()
b=a.fit_transform(senetences)
print(b.toarray())