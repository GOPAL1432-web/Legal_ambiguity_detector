import os
from document_processing.pdf_reader import(extract_pdf_text)
from document_processing.docx_reader import(extract_docx_text)
from document_processing.txt_reader import(extract_txt_text)

def extract_text(file_path):
    extension=os.path.splitext(file_path)[1].lower()
    if extension==".pdf":
        return extract_pdf_text(file_path)
    elif extension==".docx":
        return extract_docx_text(file_path)
    elif extension==".txt":
        return extract_txt_text(file_path)
    else:
        return f"Unsupported file type: {extension}"