import sys
import os
import tkinter as tk
from tkinter import messagebox

# Explicitly add the folder containing shortlisting.py to the sys.path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

# Import the necessary functions from shortlisting.py
from shortlisting import extract_text_from_docx, extract_text_from_pdf, calculate_score, save_report

# Create a function to handle the resume processing and display the results
def process_resumes():
    # Get input from the user (add job-specific keywords if necessary)
    keywords = entry_keywords.get().split(",")  # Accept comma-separated keywords
    
    if not keywords or len(keywords) == 0:
        messagebox.showwarning("Input Error", "Please enter job-specific keywords!")
        return

    resumes = [entry_pdf.get(), entry_docx.get()]  # Resume files entered by the user
    results = []
    
    for resume in resumes:
        if resume.endswith('.pdf'):
            text = extract_text_from_pdf(resume)
        elif resume.endswith('.docx'):
            text = extract_text_from_docx(resume)
        else:
            continue
        
        score = calculate_score(text, keywords)
        results.append(f"{resume} - Matching Score: {score}/{len(keywords)}")

    # Display the results in a message box
    results_str = "\n".join(results)
    messagebox.showinfo("Results", results_str)

# Create a Tkinter window (GUI)
root = tk.Tk()
root.title("Resume Shortlisting System")

# Create and place input fields and labels
tk.Label(root, text="Enter keywords (comma-separated):").pack(pady=10)
entry_keywords = tk.Entry(root, width=50)
entry_keywords.pack(pady=10)

tk.Label(root, text="Enter PDF resume path:").pack(pady=10)
entry_pdf = tk.Entry(root, width=50)
entry_pdf.pack(pady=10)

tk.Label(root, text="Enter DOCX resume path:").pack(pady=10)
entry_docx = tk.Entry(root, width=50)
entry_docx.pack(pady=10)

# Create a submit button that will trigger the resume processing
btn_process = tk.Button(root, text="Process Resumes", command=process_resumes)
btn_process.pack(pady=20)

# Run the GUI application
root.mainloop()