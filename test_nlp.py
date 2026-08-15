from nlp_modules.pos_tagging import get_pos_tags
from nlp_modules.rule_based_tagger import detect_ambiguity
from nlp_modules.lexical_ambiguity import find_ambiguous_words
from nlp_modules.ner_module import extract_entities

text="""The tenant may terminate the agreement.
Apple signed a contract with microsoft.
"""
print("\nPOS TAGS")
print(get_pos_tags(text))
print("\nRULE-BASED AMBIGUITY")
print(detect_ambiguity(text))
print("\nLEXICAL AMBIGUITY")
print(find_ambiguous_words(text))
print("\nNAMED ENTITIES")
print(extract_entities(text))

