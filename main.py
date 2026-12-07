import os
import gradio as gr
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
system_message = "You are a helpful assistant."
def chat(msg, history):
  history= [{"role": h["role"], "content": h["content"]} for h in history]
  messages=[
        {
            "role": "system",
            "content": system_message
        }]+history+[{
            "role": "user", 
            "content": msg,
        }
    ]
  response = client.chat.completions.create(model="openai/gpt-oss-20b",messages=messages)
  return response.choices[0].message.content
gr.ChatInterface(fn=chat).launch(inbrowser=True)
