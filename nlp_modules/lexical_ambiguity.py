import nltk
from nltk.corpus import wordnet

nltk.download("wordnet")
def find_ambiguous_words(text):
    words=text.split()
    ambiguous=[]
    for word in words:
        meanings=wordnet.synsets(word)
        if len(meanings)>1:
            ambiguous.append((word,len(meanings)))
    return ambiguous