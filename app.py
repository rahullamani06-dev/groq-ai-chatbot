import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def chat(message, history):
    try:
        messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Give clear, friendly and accurate answers in simple language."
            }
        ]

        for item in history:
            messages.append({
                "role": item["role"],
                "content": item["content"]
            })

        messages.append({
            "role": "user",
            "content": message
        })

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            temperature=0.7,
            max_completion_tokens=1000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Sorry, something went wrong: {str(e)}"

demo = gr.ChatInterface(
    fn=chat,
    title="🤖 My AI Chatbot",
    description="Your personal AI assistant, powered by Groq and GPT-OSS-20B.",
    examples=[
        "Hello, who are you?",
        "Explain Python in simple words.",
        "What is Artificial Intelligence?",
        "Write a simple Python program."
    ]
)

if __name__ == "__main__":
    demo.launch()
