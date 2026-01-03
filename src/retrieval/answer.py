from src.retrieval.retrieve import retrieve_chunks
from src.retrieval.context_builder import build_context
from src.retrieval.prompt import SYSTEM_PROMPT, build_prompt

def answer_question(llm, question: str, filters= None, top_k:int = 5):
    chunks = retrieve_chunks(question, filters, top_k)
    if not chunks:
        return "I'm sorry, but I couldn't find any relevant passages."
    context, citations = build_context(chunks)
    prompt = build_prompt(question, context,citations)
    print(prompt)
    print("====================================================")
    
    response = llm.generate(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=prompt
    )
    return {
        "answer": response,
        "sources": citations
    }
