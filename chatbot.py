import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

messages = []
print("Chatbot is ready! Type 'quit' to exit.")
print("---")

while True:
  user_input = input("You: ")
  
  if user_input.lower() == "quit":
    print("Goodbye!")
    break
  
  messages.append({
    "role": "user",
    "content": user_input
  })
  
  response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": messages
        }
    )
  if response.status_code == 200:
        data = response.json()
        ai_reply = data["choices"][0]["message"]["content"]
        print(f"AI: {ai_reply}")
        
        messages.append({
            "role": "assistant",
            "content": ai_reply
        })
  else:
        print("Error:", response.status_code, response.text)
print(messages)