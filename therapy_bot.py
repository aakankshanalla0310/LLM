import ollama
import gradio as gr

# System role (bot personality)
SYSTEM_PROMPT = (
    "You are a compassionate and empathetic virtual therapist. "
    "You listen carefully, validate the user's emotions, and offer gentle, supportive guidance. "
    "Do not diagnose or give medical advice. Use a calm, warm tone."
)

def therapy_chat(user_input, history):
    # Convert chat history into Ollama's format
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, bot_msg in history:
        messages.append({"role": "user", "content": user_msg})
        if bot_msg:
            messages.append({"role": "assistant", "content": bot_msg})

    messages.append({"role": "user", "content": user_input})

    # Call Ollama (make sure a model is pulled, e.g., llama3, mistral, etc.)
    response = ollama.chat(
        model="llama3",   # or any model you have: mistral, gemma, etc.
        messages=messages
    )

    bot_reply = response["message"]["content"].strip()
    return bot_reply

# Gradio chat UI
with gr.Blocks() as demo:
    gr.Markdown("## 🧠 EmpathyBot – Virtual Therapy Chat (Ollama)")
    gr.Markdown("Talk about how you're feeling. This bot responds with warmth and kindness. (Not a substitute for real therapy.)")

    chatbot = gr.Chatbot(height=400)
    msg = gr.Textbox(placeholder="Type how you're feeling...", label="Your Message")
    clear = gr.Button("Clear Chat")

    def respond(message, chat_history):
        bot_reply = therapy_chat(message, chat_history)
        chat_history.append((message, bot_reply))
        return "", chat_history

    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: None, None, chatbot, queue=False)

demo.launch()
