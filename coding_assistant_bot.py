import os
import openai
import gradio as gr
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to simulate a conversation with a career advisor
def career_advisor(user_input):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # upgrade to newer model
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional career advisor. Help users explore career options, improve their resumes, "
                        "prepare for interviews, and set goals. Ask thoughtful follow-up questions when needed. "
                        "Offer practical and motivational advice tailored to their background."
                    )
                },
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

# Gradio UI setup
iface = gr.Interface(
    fn=career_advisor,
    inputs="text",
    outputs="text",
    title="🎯 Career Advisor Chatbot",
    description=(
        "Ask for help with your career direction, resume tips, or interview advice. "
        "Examples: 'What jobs can I explore with a psychology degree?', 'Review my resume summary', "
        "or 'How do I prepare for a product manager interview?'"
    )
)

# Launch the Gradio web app
if __name__ == "__main__":
    iface.launch()
