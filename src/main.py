from src.llm.groq_llm import GroqLLM
from src.retrieval.answer import answer_question


def main():
    llm = GroqLLM()

    while True:
        question = input("\nAsk a Stoic question (or 'exit'): ")
        if question.lower() == "exit":
            break

        result = answer_question(llm, question)
        print("\n Answer:\n")
        print(result["answer"])

        print("\n Sources:")
        for src in result["sources"]:
            print(f"- {src}")

if __name__ == "__main__":
    main()
