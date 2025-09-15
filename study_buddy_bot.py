import ollama
import gradio as gr

# System role (bot behavior)
SYSTEM_PROMPT = (
    "You are a helpful and friendly study buddy. "
    "You help users understand difficult topics, quiz them with questions, "
    "or summarize content they provide. Always respond clearly and positively."
)

def study_buddy(user_input, history=[]):
    # Convert chat history into Ollama format
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    for user_msg, bot_msg in history:
        messages.append({"role": "user", "content": user_msg})
        if bot_msg:
            messages.append({"role": "assistant", "content": bot_msg})

    # Add the latest user message
    messages.append({"role": "user", "content": user_input})

    # Call Ollama (ensure you have a model pulled: e.g., llama3, mistral, gemma)
    response = ollama.chat(
        model="llama3",   # change to whichever model you installed
        messages=messages
    )

    bot_reply = response["message"]["content"].strip()
    return bot_reply

# Gradio chat interface
with gr.Blocks() as demo:
    gr.Markdown("## 📚 Study Buddy Bot (Ollama)")
    gr.Markdown("Ask me to explain a topic, quiz you, or summarize something you're learning!")

    chatbot = gr.Chatbot(height=400)
    msg = gr.Textbox(placeholder="Type your question or notes here...", label="Your Message")
    clear = gr.Button("Clear Chat")

    def respond(message, chat_history):
        bot_reply = study_buddy(message, chat_history)
        chat_history.append((message, bot_reply))
        return "", chat_history

    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: None, None, chatbot, queue=False)

demo.launch()
