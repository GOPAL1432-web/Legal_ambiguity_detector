def detect_ambiguity(text):
    ambiguous_words = [

    # Modal words
    "may",
    "might",
    "could",
    "should",
    "can",

    # Subjective terms
    "reasonable",
    "reasonably",
    "appropriate",
    "adequate",
    "sufficient",
    "satisfactory",
    "acceptable",

    # Quantitative ambiguity
    "substantial",
    "significant",
    "material",
    "minor",
    "major",
    "considerable",

    # Time ambiguity
    "soon",
    "promptly",
    "immediately",
    "timely",
    "periodically",
    "occasionally",
    "from time to time",
    "as soon as practicable",

    # Frequency ambiguity
    "typically",
    "generally",
    "often",
    "normally",
    "usually",

    # Legal phrases
    "best efforts",
    "commercially reasonable",
    "unless otherwise agreed",
    "good faith",
    "to the extent possible",
    "at its discretion",
    "sole discretion",
    "mutually acceptable",
    "where appropriate",

    # Risk terms
    "necessary",
    "if required",
    "if applicable",
    "where necessary",
    "where feasible",

    # Open-ended terms
    "including but not limited to",
    "among other things",
    "etc",
    "and/or"
    ]
    
    detected=[]
    for word in ambiguous_words:
        if word in text.lower():
            detected.append(word)
    return list(set(detected))        