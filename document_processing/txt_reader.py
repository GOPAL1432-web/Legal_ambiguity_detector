def extract_txt_text(txt_path):
    text=""
    try:
        with open(txt_path,"r",encoding="utf-8")as file:
            text=file.read()
    except Exception as e:
        print("TXT Error:",e)
    return text