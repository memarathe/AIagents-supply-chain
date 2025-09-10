# from pydantic import BaseModel
# class sub_questions(BaseModel):
#     sub_qs: list[str]
    
# def decomposition(user_query):   
#     prompt = f"""You task is to break down a user question into simpler sub questions to be searched online. Look for any missing details that are needed to answer the question. 
#     For example, companies, events, news on auto parts import tariffsor any other relevant context. Make sure you pull the latest information through these questions."""
#     response = ollama.chat(model=llm,
#                            messages=[{"role":"system","content":prompt},
#                                      {"role":"user","content":user_query}],
#                            format=sub_questions.model_json_schema()
#                           )
#     sub_ques = sub_questions.model_validate_json(response.message.content)
#     sub_ques_list=sub_ques.sub_qs
#     return sub_ques_list

# sub_question_list = decomposition(query)
# print(sub_question_list)
from pydantic import BaseModel
import ollama  # Add this

class sub_questions(BaseModel):
    sub_qs: list[str]

def decomposition(user_query):   
    prompt = """Your task is to break down a user question into simpler sub questions to be searched online.
    Look for any missing details that are needed to answer the question. For example, companies, events, news on auto parts import tariffs or any other relevant context.
    Make sure you pull the latest information through these questions."""
    
    response = ollama.chat(
        model="llama2",  # or your preferred model
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_query}
        ],
        format=sub_questions.model_json_schema()
    )

    sub_ques = sub_questions.model_validate_json(response["message"]["content"])
    return sub_ques.sub_qs
