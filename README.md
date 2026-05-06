# 🤖 CLI Chatbot — Powered by Groq + Llama AI

A command-line chatbot built in Python that connects to 
Groq's API and uses the Llama 3.1 AI model to have 
real conversations — with full memory of chat history.

Built as Part of my Road to AI Engineer journey.
Version 1.0 — May 2026

---

## 🚀 What It Does

- Chat with an AI directly from your terminal
- AI remembers the full conversation history
- Clean exit by typing `quit`
- API key protected using environment variables

---

## 🛠️ Tech Stack

- Python
- Groq API (free tier)
- Llama 3.1 8B Instant model
- `requests` library
- `python-dotenv`

---

## ⚙️ Setup & Run

### 1. Clone the repo
git clone https://github.com/yourusername/cli-chatbot.git
cd cli-chatbot

### 2. Install dependencies
pip install requests python-dotenv

### 3. Create your .env file
GROQ_API_KEY=your_key_here

Get your free API key at: https://console.groq.com

### 4. Run the chatbot
python chatbot.py

---

## 💬 Example

You: What is Python?
AI: Python is a high-level programming language known for 
its simplicity and readability...

You: quit
Goodbye!

---

## 📁 Project Structure

cli-chatbot/
├── My_ReadMes/
│   └── JOURNEY_v1.md
├── Testing Files/
│   ├── hello_groq.py
│   └── test.py
├── .env
├── .gitignore
├── chatbot.py
└── README.md 

---

## 👩‍💻 Author

Anuja Gupta
Frontend Developer → AI Engineer (in progress)
GitHub: github.com/yourusername
LinkedIn: linkedin.com/in/yourprofile

---

## 🗺️ Road to AI Engineer

This is Project 1 of my AI Engineer transition journey.
Follow along as I build from CLI chatbot → RAG apps → 
AI Agents over the next 3 months.