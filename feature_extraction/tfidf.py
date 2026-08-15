from sklearn.feature_extraction.text import TfidfVectorizer

def create_tfidf():
    vectorizer=TfidfVectorizer(stop_words='english',
                               max_features=1000)
    return vectorizer