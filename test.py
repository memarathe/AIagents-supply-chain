import ollama
import gradio as gr

def handle_user_input(query):
    user_text = query
    llm = 'llama2'
    response = ollama.chat(model = llm, messages=[
        {"role": "system", "content":""},
        {"role": "user", "content": user_text}
    ])
    print(response["message"]["content"])
    return response["message"]["content"]

def build_ui():
    input_textbox = gr.Textbox(label="input text box", placeholder="Ask me about automotive supplychain", lines = 5, max_lines=10)
    output_textbox = gr.Textbox(label="Response", interactive=False)
    #stop_btn = gr.Button("Stop")
    interface = gr.Interface(
        fn=handle_user_input,
        inputs=input_textbox,
        outputs=output_textbox,
        title="Supply Chain Assistant",
        theme="default",
        allow_flagging="never",
        live=False
    )
    # Add the stop button to the interface
    #interface.add_component(stop_btn)
    return interface

if __name__ == "__main__":
    build_ui().launch()