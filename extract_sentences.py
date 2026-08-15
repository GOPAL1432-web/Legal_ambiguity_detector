import os
import nltk
import pandas as pd
from nltk.tokenize import sent_tokenize

# Download resources
nltk.download('punkt')
nltk.download('punkt_tab')

# CUAD Dataset Path
MAIN_FOLDER = "D:/ML2_project/legal_ambiguity_detector/dataset/cuad/CUAD_v1/full_contract_txt"
# Read Contract Files
all_text = ""
print("Reading contract files...")

for subfolder in os.listdir(MAIN_FOLDER):

    subfolder_path = os.path.join(MAIN_FOLDER, subfolder)

    if os.path.isdir(subfolder_path):

        print(f"Processing {subfolder}")

        for filename in os.listdir(subfolder_path):

            if filename.endswith(".txt"):

                file_path = os.path.join(
                    subfolder_path,
                    filename
                )

                try:

                    with open(file_path,"r",encoding="utf-8") as file:
                        all_text += file.read()
                        all_text += "\n"
                except Exception as e:
                    print(
                        f"Error reading {filename}: {e}"
                    )

print("Finished reading files")
# Sentence Tokenization
print("Splitting sentences...")

sentences = sent_tokenize(all_text)

print(
    f"Total Sentences Found: {len(sentences)}"
)

# =====================================
# Ambiguous Words List
# =====================================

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

# 
# Dataset Creation


dataset = []

for sentence in sentences:

    sentence = sentence.strip()

    if len(sentence) < 10:
        continue

    label = 0

    detected_word = ""

    for word in ambiguous_words:

        if word in sentence.lower():

            label = 1
            detected_word = word

            break

    dataset.append(
        [
            sentence,
            label,
            detected_word
        ]
    )

# =====================================
# Create DataFrame
# =====================================

df = pd.DataFrame(

    dataset,

    columns=[
        "sentence",
        "label",
        "ambiguity_word"
    ]

)

# =====================================
# Save CSV
# =====================================

output_path = "ambiguity_dataset.csv"

df.to_csv(
    output_path,
    index=False
)

print("\nDataset Saved Successfully")

print(
    f"Total Records: {len(df)}"
)

print("\nSample Data:\n")

print(df.head(10))