def highlight_words(text,ambiguous_words):
    for word in ambiguous_words:
        text = text.replace(
            word,
            f"<mark>{word}</mark>"
        )
        text = text.replace(
            word.capitalize(),
            f"<mark>{word.capitalize()}</mark>"
        )
    return text