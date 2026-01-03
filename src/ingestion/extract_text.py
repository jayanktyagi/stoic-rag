import pdfplumber
import re
from pathlib import Path

def clean_text(text: str)-> str:
    text = re.sub(r'-\n', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' +', ' ', text)

    return text.strip()

def extract_text_from_pdf(pdf_path: Path)->str:
    all_text = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                all_text.append(page_text)
    
    raw_text = "\n\n".join(all_text)
    return clean_text(raw_text)

def save_text(text: str, output_path: Path):
    output_path.parent.mkdir(parents=True,exist_ok=True)
    output_path.write_text(text,encoding="utf-8")

