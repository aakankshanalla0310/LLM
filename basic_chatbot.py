import openai
import os

# Set API key
openai.api_key = os.getenv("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")

def chat_with_gpt(prompt):
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",  # or "gpt-4"
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    # The new interface uses `response.choices[0].message.content`
    return response.choices[0].message.content

print("Welcome to the GPT Chatbot! Type 'exit' to quit.")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break
    reply = chat_with_gpt(user_input)
    print("AI:", reply)
