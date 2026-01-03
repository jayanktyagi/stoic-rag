def format_citation(metadata:dict)-> str:
    if metadata["source"] == "meditations":
        return f"(Meditations, Book {metadata['book']}, Meditation {metadata['section']})"
    else: 
        return f"(Letters from a Stoic, Letter {metadata['section']})"

def build_context(chunks):
    context_blocks = []
    citations = []
    
    for i, chunk in enumerate(chunks, start=1):
        citation = format_citation(chunk["metadata"])
        context_blocks.append(f"[{i}] {chunk['text']} - [{chunk['metadata']['author']}]")
        citations.append(f"[{i}] {citation}")

    return "\n\n".join(context_blocks), citations

