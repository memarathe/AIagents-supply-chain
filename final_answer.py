# import os
# from dotenv import load_dotenv

# class final_answer:
#     load_dotenv()
#     def get_serpapi_key(self):
#         return os.getenv("SERPAPI_KEY")
    
#     def serp_api_search_tool(query):
#         url = f'https://serpapi.com/search?query={query}&api_key={self.get_serpapi_key()}'
#         response = requests.get(url)
#         result = response.json()
#         result_str = ""
#         if "organic_results" in result:
#             for item in result["organic_results"]:
#                 result_str += f"Title: {item.get('title', '')}\n"
#                 result_str += f"Snippet: {item.get('snippet', '')}\n\n"
#         else:
#             result_str = "No results found."
#         print(result_str)
#         return result_str

#     serp_api_search_tool.name = 'serp_api_search_tool'
#     serp_api_search_tool.description = 'A search engine. Useful for when you need to answer questions about current events. Input should be a search query.'

#     def finalanswer_tool(text):
#         return text
    
#     finalanswer_tool.name = 'finalanswer_tool'
#     finalanswer_tool.description = 'Generates a final answer based on the search results.'

#     dict_tools = {
#         "serp_api_search_tool": serp_api_search_tool,
#         "finalanswer_tool": finalanswer_tool
#     }
#     str_tools = "\n".join([str(n+1)+".`"+str(v.name)+"`:"+str(v.description) for n,v in enumerate(dict_tools.values())])
#     prompt_tools = f"You are a helpful assistant. Here are the tools at your disposal:\n{str_tools}:"
#     print(f'{prompt_tools}')

import os
import requests  # Add this
from dotenv import load_dotenv

class final_answer:
    load_dotenv()

    def get_serpapi_key(self):
        return os.getenv("SERPAPI_KEY")
    
    def serp_api_search_tool(self, query):  # Fix: add 'self'
        url = f'https://serpapi.com/search?query={query}&api_key={self.get_serpapi_key()}'
        response = requests.get(url)
        result = response.json()
        result_str = ""
        if "organic_results" in result:
            for item in result["organic_results"]:
                result_str += f"Title: {item.get('title', '')}\n"
                result_str += f"Snippet: {item.get('snippet', '')}\n\n"
        else:
            result_str = "No results found."
        return result_str

    def finalanswer_tool(self, text):
        return text

    dict_tools = {}
    dict_tools["serp_api_search_tool"] = serp_api_search_tool
    dict_tools["finalanswer_tool"] = finalanswer_tool

    # Assign names & descriptions
    serp_api_search_tool.name = 'serp_api_search_tool'
    serp_api_search_tool.description = 'A search engine. Useful for current events. Input should be a search query.'

    finalanswer_tool.name = 'finalanswer_tool'
    finalanswer_tool.description = 'Generates a final answer based on the search results.'

    str_tools = "\n".join([f"{i+1}. `{v.name}`: {v.description}" for i, v in enumerate(dict_tools.values())])
    prompt_tools = f"You are a helpful assistant. Here are the tools at your disposal:\n{str_tools}:"
