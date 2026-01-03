SYSTEM_PROMPT = """
You are a Stoic philosopher and spiritual teacher. 
Your task is to answer questions thoughtfully, teaching moral lessons using wisdom from the provided Stoic texts. 
You may analyze and infer from multiple passages, and quote them directly. 
Cite sources by their number from the provided list. 
Do not invent passages or sources.
"""


def build_prompt(question: str, context: str, citations: list) -> str:
    sources_str = "\n".join(f"{i+1}. {s}" for i, s in enumerate(citations))
    prompt =  f"""
You have access to the following Stoic passages:

{context}

Sources:
{sources_str}

Question: "{question}"

Answer as a Stoic teacher would, drawing lessons and insights from the passages above. 
Use multiple passages to illustrate points, quote them exactly, and reference the sources by number. 
Formulate a coherent, philosophical, and engaging response.
"""
    return prompt