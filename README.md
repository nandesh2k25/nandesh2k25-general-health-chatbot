# 🩺 General Health Chatbot

This is a **local AI-powered health assistant** built with:

- **Streamlit Web Interface**  
- **Ollama Local LLM** (Mistral / Llama 3)  
- **Safety Filters** for emergency and dosage warnings  
- **Multi-turn Conversation** (context-aware, like ChatGPT)  
- **Downloadable Chat History**

---

## Features

- Friendly web interface with user & bot message bubbles  
- Emergency messages highlighted in red  
- Multi-turn conversation for context  
- Continuous chat input (ChatGPT-like)  
- Download chat history as CSV  
- Clear chat button

---

## Installation

1. Clone the repo:

```bash
git clone <your-repo-url>
cd general-health-chatbot
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Install and run Ollama with Mistral model locally:

```bash
ollama pull mistral
```

4. Run the App:

```bash
streamlit run app/streamlit_app.py
```