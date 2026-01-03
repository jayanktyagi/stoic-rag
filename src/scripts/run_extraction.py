from pathlib import Path
from src.ingestion.extract_text import extract_text_from_pdf, save_text

RAW_DIR = Path("data/raw")
OUT_DIR = Path("data/extracted")

PDF_MAP = {
    "meditations.pdf": "meditations.txt",
    "letters_from_a_stoic.pdf": "letters_from_a_stoic.txt"
}

def main():
    for pdf_name, out_name in PDF_MAP.items():
        pdf_path = RAW_DIR/ pdf_name
        out_path = OUT_DIR/ out_name

        print(f"Extracting {pdf_name}...")

        text = extract_text_from_pdf(pdf_path)
        save_text(text,out_path)

        print(f"Saved -> {out_path}")

if __name__ == "__main__":
    main()
