import re
from pathlib import Path

def remove_contents_page(text: str, work_type: str = "meditations")->str:
     print(f"Removing contents page...")
     match_start = None
     if work_type.lower() == "meditations":
        match = re.search(r'Book 1\s*\nDEBTS AND LESSONS', text, flags=re.IGNORECASE)
        if match:
            match_start = match.start()
        
     elif work_type.lower() == "letters":
        match = re.search(r'LETTERS\s*\n\s*Letter II', text, flags=re.IGNORECASE)
        if match:
            match_start = match.start()
     if match_start is not None:
        return text[match_start:]
     return text

def remove_notes_and_index(text:str) -> str:
     print(f"Removing notes and index...")
     split_patterns = r'^(NOTES|INDEX OF PERSONS|INDEX OF PLACES|INDEX OF PERSONS AND PLACES)\s*$'
     parts = re.split(split_patterns, text, flags=re.IGNORECASE | re.MULTILINE)
     return parts[0]

def remove_excessive_newlines(text: str) -> str:
    print(f"Removing excessive newlines...")
    return re.sub(r'\n{3,}', '\n\n', text)

def remove_whitespace(text: str) -> str:
    print(f"Removing whitespace...")
    return "\n".join(line.strip() for line in text.splitlines())

def sanitize_text(text: str) -> str:
    text = text.strip()
    text = remove_contents_page(text)
    text = remove_notes_and_index(text)
    text = remove_excessive_newlines(text)
    text = remove_whitespace(text)
    return text

def sanitize_text(text: str, work_type = "meditations") -> str:
    text = text.strip()
    text = remove_contents_page(text, work_type)
    text = remove_notes_and_index(text)
    text = remove_excessive_newlines(text)
    text = remove_whitespace(text)
    return text

def sanitize_file(input_path: Path, output_path: Path, work_type = "meditations"):
    raw_text = input_path.read_text(encoding="utf-8")
    clean_text = sanitize_text(raw_text, work_type)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(clean_text, encoding="utf-8")
    print(f"Sanitized text saved to {output_path}")

