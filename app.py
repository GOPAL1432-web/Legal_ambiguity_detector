from flask import Flask,render_template,request
from document_processing.text_extractor import extract_text
from ml_models.predict_model import predict_sentence
from nlp_modules.rule_based_tagger import detect_ambiguity
from nlp_modules.ner_module import extract_entities
from reports.generate_report import generate_pdf_report
from nlp_modules.highlighter import highlight_words
# from nlp_modules.pos_tagging import get_pos_tags
from nlp_modules.wordnet_analysis import get_wordnet_info
from flask import send_file
import os

app=Flask(__name__)
Upload_folder="uploads"
app.config["Upload_folder"]=Upload_folder


#home page
@app.route("/")
def home():
    return render_template("index.html")

#upload page
@app.route("/upload")
def upload():
    return render_template("upload.html")

@app.route("/download-report")
def download_report():
    return send_file("reports/saved_reports/report.pdf",as_attachment=True)

#Analyze Document
@app.route("/analyze",methods=["POST"])
def analyze():
    file=request.files["file"]
    filepath=os.path.join(app.config["Upload_folder"],file.filename)
    file.save(filepath)

    #extract text
    text=extract_text(filepath)
    

    #rule-baserd ambiguity
    ambiguous_words=detect_ambiguity(text)

    #highlight ambiguous words
    highlighted_text = highlight_words(text,ambiguous_words)
    
    #NER
    clean_text = text[5000:]
    entities = extract_entities(clean_text[:5000])  
    # Highlight Text
    highlighted_text = highlight_words(text,ambiguous_words)

    # ambiguous_words = detect_ambiguity(text)
    # wordnet_results = []

    # for word in ambiguous_words:

    #     try:
    #         wordnet_results.append(
    #             get_wordnet_info(word)
    #         )

    #     except:
    #         pass
    #ML prediction
    prediction,confidence=predict_sentence(text[:3000])
    # pos_tags = get_pos_tags(text[:1000])
    if prediction==1 or len(ambiguous_words)>0:
        result="Ambiguous Document"
    else:
        result="Clear Document"
    
    report_file = os.path.join("reports","saved_reports","report.pdf")   

    generate_pdf_report(report_file,result,ambiguous_words,entities,text)   


    return render_template("result.html",result=result,ambiguous_words=ambiguous_words,entities=entities,text=highlighted_text[:5000],report_file=report_file,confidence=confidence)

if __name__=="__main__":app.run(debug=True)
