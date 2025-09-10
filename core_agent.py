from memory import save_memory
import ollama
llm = 'llama2'
def get_final_answer(query):
    context = save_memory(query)
    final_prompt = f'''You are a automotive supply chain domain expert. You you help suppliers and vendors by answering their questions.
    To answer a user's query a context has been prepared by breaking down the question in to logical sub question and answers.
    Use the relevant information given in the following context. Any missing information has been answered in the context.
    Answer their questions in a few short summarized paragraphs.
    user query: {query}
    context: {context}'''

    final_answer = ollama.chat(
            model=llm,
            messages=[{"role":"system", "content": final_prompt},
                      {"role":"user", "content": query}]
        )

    return final_answer["message"]["content"]