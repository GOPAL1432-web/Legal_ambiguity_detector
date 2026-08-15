import joblib
model=joblib.load("models/model.pkl")
vectorizer=joblib.load("models/vectorizer.pkl")

def predict_sentence(text):
    text_vector=vectorizer.transform([text])
    prediction=model.predict(text_vector)[0]
    confidence=max(model.predict_proba(text_vector)[0])
    return prediction,round(confidence * 100,2)