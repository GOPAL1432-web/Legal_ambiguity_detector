import nltk
from nltk.corpus import wordnet
nltk.download("wordnet")

def get_polysemous_meanning(word):
    meanings=[]
    synsets=wordnet.synsets(word)
    for syn in synsets:
        meanings.append(syn.definition())
    return meanings