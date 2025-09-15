import gradio as gr
import ollama

# Example FAQ context (replace with your own)
faq_context = """
1. Our business hours are 9 AM - 6 PM, Monday to Friday.
2. You can contact support via email at support@example.com.
3. Returns are accepted within 30 days of purchase with a receipt.
"""

def get_faq_response(user_input):
    messages = [
        {"role": "system", "content": "You are a helpful customer support agent. Use the FAQ information below to answer questions as accurately as possible.\n" + faq_context},
        {"role": "user", "content": user_input}
    ]
    try:
        # Call Ollama with llama3 model (you can also try mistral, phi3, etc.)
        response = ollama.chat(model="llama3", messages=messages)
        return response['message']['content'].strip()
    except Exception as e:
        return f"Error: {str(e)}"

# Gradio UI
iface = gr.Interface(
    fn=get_faq_response,
    inputs="text",
    outputs="text",
    title="Customer Support FAQ Bot (Local Ollama)",
    description="Ask any frequently asked question. Example: 'What are your business hours?'"
)

iface.launch()
