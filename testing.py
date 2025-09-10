from core_agent import get_final_answer

if __name__ == "__main__":
    query = "Who are one of the suppliers of Visteon Corporation?"
    answer = get_final_answer(query)
    print("\nFinal Answer:\n", answer)
