from nlp_modules.pos_tagging import get_pos_tags
text="payment should be made soon"
print(get_pos_tags(text))

from nlp_modules.rule_based_tagger import detect_ambiguity
text = "Payment should be made soon"
print(detect_ambiguity(text))


from nlp_modules.lexical_ambiguity import find_ambiguous_words

print(
    find_ambiguous_words(
        "I saw her duck by the bank"
    )
)


from nlp_modules.wordnet_analysis import get_wordnet_info

print(
    get_wordnet_info("good")
)

from nlp_modules.polysemous_analysis import get_polysemous_meanings

meanings = get_polysemous_meanings("bank")

for m in meanings[:5]:
    print(m)


from nlp_modules.ner_module import extract_entities

text = """
Apple signed a contract with Microsoft
on 12 June 2025 for $1 billion.
"""

print(
    extract_entities(text)
)