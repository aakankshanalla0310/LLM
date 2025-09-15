import ollama
import gradio as gr

# System role (personality of the bot)
SYSTEM_PROMPT = (
    "You are an experienced interview coach helping candidates prepare for job interviews. "
    "Ask common interview questions (behavioral or technical), provide feedback on answers, "
    "suggest improvements, and encourage the user. Be supportive but honest."
)

def interview_coach(user_input, history=[]):
    # Convert chat history into Ollama’s format
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    for user_msg, bot_msg in history:
        messages.append({"role": "user", "content": user_msg})
        if bot_msg:
            messages.append({"role": "assistant", "content": bot_msg})

    # Add the latest user input
    messages.append({"role": "user", "content": user_input})

    # Call Ollama (make sure you have a model pulled, e.g., llama3, mistral, gemma)
    response = ollama.chat(
        model="llama3",  # change to the model you want (mistral, gemma, etc.)
        messages=messages
    )

    bot_reply = response["message"]["content"].strip()
    return bot_reply

# Gradio interface (chat style)
with gr.Blocks() as demo:
    gr.Markdown("## 🎤 Interview Coach Bot (Ollama)")
    gr.Markdown("Practice job interviews with an AI coach. Ask for mock questions, answer them, and get feedback.")

    chatbot = gr.Chatbot(height=400)
    msg = gr.Textbox(placeholder="Type your answer or ask for a question...", label="Your Message")
    clear = gr.Button("Clear Chat")

    def respond(message, chat_history):
        bot_reply = interview_coach(message, chat_history)
        chat_history.append((message, bot_reply))
        return "", chat_history

    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: None, None, chatbot, queue=False)

demo.launch()
