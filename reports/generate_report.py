from reportlab.platypus import (SimpleDocTemplate,Paragraph,Spacer)
from reportlab.lib.styles import(getSampleStyleSheet)

def generate_pdf_report(filename,result,ambiguous_words,entities,text):
    doc=SimpleDocTemplate(filename)
    styles=getSampleStyleSheet()
    content=[]
    content.append(Paragraph("Legal Document Ambiguity report",styles['Title']))
    content.append(Spacer(1,12))
    content.append(Paragraph(f"Prediction:{result}",styles['Heading2']))
    content.append(Spacer(1,12))
    content.append(Paragraph("Ambiguous Words:",styles['Heading2']))

    for word in ambiguous_words:
        content.append(Paragraph(word,styles['BodyText']))
        content.append(Spacer(1,12))
        content.append(Paragraph("Named Entities:",styles['Heading2']))

        for entity in entities:
            content.append(Paragraph(f"{entity['text']}-{entity['label']}",styles['BodyText']))
            content.append(Spacer(1,12))
            
            content.append(Paragraph("Summary",styles['Heading2']))

            content.append(Paragraph(f"This document contains {len(ambiguous_words)} ambiguity indicators and {len(entities)} named entities.",
                    styles['BodyText']))

            content.append(Spacer(1, 12))


            content.append(Paragraph("Document text:",styles['Heading2']))
            content.append(Paragraph(text[:5000],styles['BodyText']))
        
            doc.build(content)
            return filename