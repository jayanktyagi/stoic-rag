from pathlib import Path
from src.sanitization.sanitize_text import sanitize_file

# Meditations
sanitize_file(
    Path("data/extracted/meditations.txt"),
    Path("data/clean/meditations_clean.txt")
)

# Letters from a Stoic
sanitize_file(
    Path("data/extracted/letters_from_a_stoic.txt"),
    Path("data/clean/letters_clean.txt"),
    work_type="letters"
)
