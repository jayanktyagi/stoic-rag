from pathlib import Path
from src.ingestion.chunk_text import process_file

output = Path("data/chunks/stoic_chunks.jsonl")

process_file(
    Path("data/clean/meditations_clean.txt"),
    output,
    work_type="meditations"
)

process_file(
    Path("data/clean/letters_clean.txt"),
    output,
    work_type="letters"
)