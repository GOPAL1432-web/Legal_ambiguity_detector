import spacy
nlp = spacy.load("en_core_web_sm")
def extract_entities(text):
    doc = nlp(text)
    entities = []
    seen = set()
    # Useful entity types for legal documents
    valid_labels = [
        "ORG",
        "PERSON",
        "GPE",
        "DATE",
        "MONEY"
    ]
    for ent in doc.ents:
        if ent.label_ in valid_labels:
            key = (ent.text.strip(), ent.label_)
            if key not in seen:
                seen.add(key)
                entities.append({
                    "text": ent.text.strip(),
                    "label": ent.label_
                })
    return entities