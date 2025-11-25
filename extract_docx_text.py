import docx

doc = docx.Document("sample_resume.docx")
for para in doc.paragraphs:
    print(para.text)
