from document_processing.text_extractor import (extract_text)

file_path=input("Enter the file path:")
text=extract_text(file_path)
print("\nExtracted text:\n")
print(text[:2000])
