# JOURNEY_v1.md — Day 1: The Day I Built My First AI Chatbot

**Date:** 2nd May 2026  
**Author:** Anuja Gupta  
**Project:** CLI Chatbot using Groq API + Llama AI  
**Status:** Version 1 — Complete  

---

## 🌅 How This Day Started

It was 2nd May 2026. April had slipped away faster than I wanted.
I had committed to a "4 day Python spree" on April 27th — and 
honestly, life happened. But today I picked it up again.

I came into this day knowing some Python basics. I had watched 
Corey Schafer's Python tutorials. But I had never made a real 
API call. I had never connected Python to an AI. I had never 
built anything that felt like a "real" project.

Today that changed.

---

## 🧠 What I Was Trying to Build

The goal was always clear from my roadmap:
- Learn Python fundamentals
- Learn how to call APIs from Python
- Build a CLI chatbot that talks to an AI
- Push it to GitHub as proof of work

Today was supposed to be the API learning day.
It turned into the day I built the whole chatbot.

---

## 📚 What I Learned — Step by Step

### Step 1: JSON Module

Before touching any API, I needed to understand JSON deeply.
I watched Corey Schafer's JSON video (20 mins) and then practiced.

**What JSON is:**
JSON is just a way to store and transfer data. In Python, 
it looks exactly like a dictionary. The two key functions are:

- `json.dumps()` — converts Python dictionary TO a JSON string
  (the `s` stands for string)
- `json.dump()` — writes JSON directly TO a file (no `s`)
- `json.loads()` — converts JSON string BACK to Python dictionary
- `json.load()` — reads JSON FROM a file

**Parameters I learned:**
```python
json.dumps(obj, indent=4, sort_keys=True)
# obj = the dictionary to convert
# indent = spacing for pretty formatting
# sort_keys = sorts keys alphabetically

json.loads(s)
# s = the JSON string to convert back to dictionary
```

**What confused me:**
I didn't understand what `f` was in `json.dump(person, f)`.
Turns out `f` is just a nickname for the open file.
You can name it anything — `file`, `myfile`, `x`.
It's just a handle that says "write into this open file."

**Practice I did:**
```python
import json

person = {"name": "Anuja", "age": 25, "skills": ["Python", "Angular"]}

# Convert to JSON string
json_string = json.dumps(person, indent=4)
print(json_string)

# Convert back to dictionary
person_dict = json.loads(json_string)
print(person_dict["name"])

# Write to file and read back
with open("person.json", "w") as f:
    json.dump(person, f, indent=4)

with open("person.json", "r") as f:
    loaded = json.load(f)
    print(loaded["skills"])
```

---

### Step 2: Requests Library

Next I watched Corey Schafer's Requests tutorial (45 mins).
This is how Python talks to the internet.

**Key concepts:**
- `requests.get(url)` — fetches data FROM a URL
- `requests.post(url, headers, json)` — SENDS data TO a URL
- `.json()` — converts the raw HTTP response into a Python dictionary

**The most important thing I learned:**
When you call `requests.get(url)`, what comes back is NOT 
a dictionary. It's a raw Response object. You MUST call 
`.json()` on it before you can extract anything.

```python
response = requests.get("https://opentdb.com/api.php?amount=3")

print(type(response))       # <class 'requests.models.Response'>

data = response.json()
print(type(data))           # <class 'dict'>  ← NOW it's usable
```

This was a big "click" moment for me.

---

### Step 3: Status Codes

Every API call returns a number telling you what happened:

| Code | Meaning |
|------|---------|
| 200  | ✅ Success |
| 401  | 🔒 Unauthorized — wrong API key |
| 404  | ❌ Not found — wrong URL |
| 500  | 💥 Server error — their problem |

**Real lesson I learned:**
A 200 doesn't always mean you got useful data.
Always check the actual content too — not just the status code.

```python
if response.status_code == 200:
    data = response.json()
    results = data["results"]
    
    if len(results) == 0:
        print("Call succeeded but no data returned!")
    else:
        print("Success! Got", len(results), "questions")
```

---

### Step 4: Headers

This was the most confusing concept of the day — but also 
the most important for the Anthropic/Groq API.

**What headers are:**
Headers are like an envelope label on your API call.
They carry extra information ABOUT your request — not the 
request itself. They tell the server:
- Who you are (API key = proof of authorization)
- What format you're sending (Content-Type)
- What format you want back

**The simple rule:**
- Your MESSAGE goes in `json={}` body
- Your IDENTITY goes in `headers={}`

```python
headers = {
    "Authorization": f"Bearer {api_key}",  # proves it's you
    "Content-Type": "application/json"     # tells server: sending JSON
}
```

**Why POST and not GET?**
- GET = ask for data (like opening a URL in browser)
- POST = send data (like submitting a form)

We're SENDING a message to the AI, so we use POST.

---

### Step 5: Environment Variables (.env files)

Before calling any real API, you need to protect your API key.
Never hardcode it in your Python file — if you push to GitHub,
the whole world can see it and use your account.

**The solution: .env files**

```
# .env file
GROQ_API_KEY=your_actual_key_here
```

```python
# In your Python file
import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file
api_key = os.getenv("GROQ_API_KEY")  # fetches value by name
```

**Also important: .gitignore**
Create a `.gitignore` file with just this inside:

This tells Git: never push the .env file to GitHub. Ever.

---

### Step 6: Connecting to Groq API

I chose Groq instead of Anthropic because Groq is completely 
free. Groq is a company that hosts AI models — including Llama 
(Meta's open source AI). So when I call Groq, I'm talking to 
Llama AI through Groq's servers.

**The flow in plain English:**
1. I type a message in my terminal
2. Python sends it to Groq's server via POST request
3. Groq passes it to Llama AI
4. Llama generates a response
5. Groq sends it back to my Python script
6. I extract and print the response

**How do I know what the response looks like?**
I read the API documentation. Groq told me:
"The response will look like this:"

```json
{
  "choices": [
    {
      "message": {
        "content": "Hello! How can I help?"
      }
    }
  ]
}
```

So I navigate it like this:
```python
data["choices"][0]["message"]["content"]
```

---

## 🐛 Errors I Hit and Fixed

### Error 1: 401 Unauthorized
**What happened:** My API key was being read but rejected.
**What caused it:** I had TWO bugs in my code:
- Spelled "Authorization" as "Authorisation" (British spelling!)
- Used wrong model name: `llama2-8b-8192` instead of `llama3-8b-8192`
- Used `"message"` instead of `"messages"` in the body

**Lesson:** APIs are case sensitive and spelling sensitive.
One wrong letter = complete failure. Read your code carefully.

### Error 2: Model Decommissioned
**What happened:** Got error saying model no longer supported.
**What caused it:** `llama3-8b-8192` was deprecated by Groq.
**Fix:** Changed to `llama-3.1-8b-instant` — the current model.

**Lesson:** AI models get deprecated. Always check current docs.

### Error 3: API key split across two lines in .env
**What happened:** Key was wrapping to line 2 in VS Code.
**Fix:** Made sure the entire key was on ONE single line.

---

## 🏗️ The Final Chatbot Code — Explained Line by Line

```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

messages = []  # stores full conversation history

print("Chatbot is ready! Type 'quit' to exit.")
print("---")

while True:  # keep running forever until user types quit
    user_input = input("You: ")  # display "You: " and wait for input
    
    if user_input.lower() == "quit":  # .lower() handles QUIT, Quit etc
        print("Goodbye!")
        break  # exit the while loop
    
    # Add user message to history
    messages.append({
        "role": "user",
        "content": user_input
    })
    
    # Send entire conversation history to Groq
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": messages  # full history, not just latest message
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        ai_reply = data["choices"][0]["message"]["content"]
        print(f"AI: {ai_reply}")
        
        # Add AI reply to history too
        messages.append({
            "role": "assistant",
            "content": ai_reply
        })
    else:
        print("Error:", response.status_code, response.text)
```

**Why do we append BOTH user and assistant messages?**
Because the AI has no memory between calls. Every time we 
make a new API call, we send the FULL conversation history.
This is how the AI "remembers" what was said before.

---

## 💡 Concepts That Confused Me (Honest Reflection)

1. **How do I know what to extract from the response?**
   Answer: Read the API documentation. You never guess.
   The docs show you exactly what the response looks like.

2. **Why can't I write this code from scratch?**
   This is normal. It's called the recognition vs recall gap.
   You understand code when you read it before you can write it.
   The writing comes with repetition. Senior developers also
   look up syntax — they don't memorize everything.

3. **What is Groq exactly?**
   Groq is a company that provides fast AI inference.
   They host models like Llama and give you an API to call them.
   Think of it as: Groq = the server, Llama = the brain.

4. **Does a new connection happen every time I ask a question?**
   Yes. Every message = a new API call = a new connection.
   But we send the full messages list each time so the AI
   remembers the conversation.

5. **What is `while True` and why?**
   It's an infinite loop. It runs forever BY DESIGN.
   We WANT it to keep running until the user types "quit".
   The `break` statement is what stops it.

---

## 🎯 What I Built

A CLI chatbot that:
- Runs entirely in the terminal
- Connects to Groq API (free)
- Uses Llama 3.1 AI model
- Remembers full conversation history
- Exits cleanly when you type "quit"
- Stores API key safely in .env file
- Has .gitignore to protect secrets

---

## 📁 Project Structure
cli-chatbot/
├── .env              # API key (never pushed to GitHub)
├── .gitignore        # tells Git to ignore .env
├── chatbot.py        # the main chatbot
├── hello_groq.py     # test file used during learning
└── test.py           # .env practice file

---

## 🚀 What's Next (Version 2)

- Wrap this in a FastAPI backend
- Connect a React frontend
- Deploy it live with a real URL
- Add a system prompt to give the AI a persona
- Add conversation history display in the UI

---

## 💬 How I Felt at the End of Day 1

When the chatbot responded for the first time I typed:
*"aaaaaaaaaaaahhhhhhhhhhhhhh waoooooooooo"*

That's the most accurate description of how it felt.

---

*This journey document is part of my Road to AI Engineer series.*  
*Started: May 2026 | Goal: AI Engineer role by end of 2026*