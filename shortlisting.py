import docx
import pdfplumber
import csv

# Function to extract text from DOCX
def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    text = ' '.join([para.text for para in doc.paragraphs])
    return text.lower()

# Function to extract text from PDF
def extract_text_from_pdf(file_path):
    with pdfplumber.open(file_path) as pdf:
        text = ' '.join([page.extract_text() for page in pdf.pages])
    return text.lower()

# Function to calculate matching score
def calculate_score(resume_text, keywords):
    score = sum(1 for keyword in keywords if keyword.lower() in resume_text)
    return score

# Function to save report in CSV
def save_report(resume_path, score, total_keywords):
    with open("resume_report.csv", mode="a", newline='') as file:
        writer = csv.writer(file)
        writer.writerow([resume_path, f"{score}/{total_keywords}"])
