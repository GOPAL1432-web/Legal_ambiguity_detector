import nltk
from nltk import word_tokenize,pos_tag
nltk.download("punkt")
nltk.download("averaged_perceptron_tagger_eng")

def get_pos_tags(text):
    words=word_tokenize(text)
    tags=pos_tag(words)
    return tags
