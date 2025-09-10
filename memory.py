
from agent_planner import decomposition
from final_answer import final_answer
from pydantic import BaseModel  # Import BaseModel
import ollama  # Import ollama or replace with correct import if needed

class Memory:
    def __init__(self):
        self.QnA_list = []  # List to store sub-questions and answers
    
    def save_sub_question_answer(self, sub_question, sub_answer):
        """
        Save sub-question and sub-answer in memory (list).
        """
        self.QnA_list.append({"sub_question": sub_question, "sub_answer": sub_answer})
    
    def get_all_QnA(self):
        """
        Retrieve all stored QnA pairs from memory.
        """
        return self.QnA_list

class tool_input_structure(BaseModel):
    question: str
    tool_to_use: str

class tool_output_structure(BaseModel):
    question: str
    answer: str

llm = "llama2"  # Define your model name here

def save_memory(question):
    final_obj = final_answer()
    sub_questions = decomposition(question)
    memory = Memory()
    prompt = """You are a domain expert, your task is to identify a tool that would be required to answer a question.
    You can use the a tool only once to answer a question. If you do not have enough information to answer a question, use the 
    serp_api_search_tool. If you have enough information to answer the user's question use the `final_answer` tool.
    """   
    for sub_q in sub_questions:
        response = ollama.chat(model=llm,
                               messages=[{"role": "system", "content": prompt + "\n" + final_obj.prompt_tools},
                                         {"role": "user", "content": sub_q}],
                               format=tool_input_structure.model_json_schema()
                              )
        tool_input = tool_input_structure.model_validate_json(response.message.content)

        if tool_input.tool_to_use == "serp_api_search_tool":
            context = final_obj.serp_api_search_tool(sub_q)
            response = ollama.chat(model=llm,
                                   messages=[{"role": "system", "content": "Give me the most accurate answer using the following information:" + f'{context}'},
                                             {"role": "user", "content": sub_q}],
                                   format=tool_output_structure.model_json_schema()
                                  )
            tool_output = tool_output_structure.model_validate_json(response.message.content)
            
        elif tool_input.tool_to_use == "finalanswer_tool":
            response = ollama.chat(model=llm,
                                   messages=[{"role": "system", "content": "You are a domain expert, give me answer to the user query"},
                                             {"role": "user", "content": sub_q}],
                                   format=tool_output_structure.model_json_schema()
                                  )
            tool_output = tool_output_structure.model_validate_json(response.message.content)
        else:
            print(f"Unexpected tool_to_use value: {tool_input.tool_to_use} for question: {sub_q}")
            continue
        if tool_output:
            answer = tool_output.answer
            memory.save_sub_question_answer(sub_q, answer)
           
    all_QnA = memory.get_all_QnA()                       
    return all_QnA