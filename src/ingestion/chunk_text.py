import re
import json
from pathlib import Path

MAX_CHARS = 2000


def safe_str(value):
    return str(value) if value is not None else "UNKNOWN"


# =========================
# Meditations
# =========================
def chunk_meditations(text: str):
    chunks = []

    current_book = "UNKNOWN"
    current_meditation = "UNKNOWN"
    current_chunk = []
    chunk_index = 0

    meditation_pattern = re.compile(r'^(\d+)[\.\s]+')

    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue

        book_match = re.match(r'Book\s+(\d+)', line, re.IGNORECASE)
        if book_match:
            current_book = book_match.group(1)
            continue

        meditation_match = meditation_pattern.match(line)
        if meditation_match:
            # flush previous meditation
            if current_chunk:
                chunks.append({
                    "text": " ".join(current_chunk),
                    "metadata": {
                        "author": "Marcus Aurelius",
                        "work": "Meditations",
                        "source": "meditations",
                        "book": current_book,
                        "section": current_meditation,
                        "chunk_index": str(chunk_index)
                    }
                })
                chunk_index += 1
                current_chunk = []

            current_meditation = meditation_match.group(1)
            # remove the leading number from the line
            content = meditation_pattern.sub("", line).strip()
            if content:
                current_chunk.append(content)
            continue

        current_chunk.append(line)
        
    if current_chunk:
        chunks.append({
            "text": " ".join(current_chunk),
            "metadata": {
                "author": "Marcus Aurelius",
                "work": "Meditations",
                "source": "meditations",
                "book": current_book,
                "section": current_meditation,
                "chunk_index": str(chunk_index)
            }
        })

    if not chunks:
        raise RuntimeError("No Meditations chunks created — check regex or sanitization")

    return chunks

# =========================
# Letters from a Stoic
# =========================
def chunk_letters(text: str):
    chunks = []

    current_letter = "UNKNOWN"
    current_chunk = []
    chunk_index = 0

    letter_pattern = re.compile(r'^LETTER\s+([IVXLCDM]+)\b', re.IGNORECASE)

    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue

        letter_match = letter_pattern.match(line)
        if letter_match:
            if current_chunk:
                chunks.append({
                    "text": " ".join(current_chunk),
                    "metadata": {
                        "author": "Seneca",
                        "work": "Letters from a Stoic",
                        "source": "letters",
                        "book": "UNKNOWN",
                        "section": safe_str(current_letter),
                        "chunk_index": str(chunk_index)
                    }
                })
                chunk_index += 1
                current_chunk = []

            current_letter = letter_match.group(1)
            continue

        current_size = sum(len(x) for x in current_chunk)
        if current_size + len(line) <= MAX_CHARS:
            current_chunk.append(line)
        else:
            chunks.append({
                "text": " ".join(current_chunk),
                "metadata": {
                    "author": "Seneca",
                    "work": "Letters from a Stoic",
                    "source": "letters",
                    "book": "UNKNOWN",
                    "section": safe_str(current_letter),
                    "chunk_index": str(chunk_index)
                }
            })
            chunk_index += 1
            current_chunk = [line]

    # flush last letter
    if current_chunk:
        chunks.append({
            "text": " ".join(current_chunk),
            "metadata": {
                "author": "Seneca",
                "work": "Letters from a Stoic",
                "source": "letters",
                "book": "UNKNOWN",
                "section": safe_str(current_letter),
                "chunk_index": str(chunk_index)
            }
        })

    return chunks


# =========================
# File processing
# =========================
def process_file(input_path: Path, output_path: Path, work_type: str):
    text = input_path.read_text(encoding="utf-8")

    if work_type == "meditations":
        chunks = chunk_meditations(text)
    elif work_type == "letters":
        chunks = chunk_letters(text)
    else:
        raise ValueError("work_type must be 'meditations' or 'letters'")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("a", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"Created {len(chunks)} chunks from {work_type}")
