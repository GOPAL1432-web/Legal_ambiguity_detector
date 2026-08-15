from ml_models.predict_model import predict_sentence
sentence=input("Enter a sentence to predict ambiguity: ")
result = predict_sentence(sentence)

if result ==1:
    print("\nAmbiguous sentence")
else:
    print("\nclear sentence")