# ✨ NEXUS AI — Your Intelligent AI Companion

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini_API-4285F4)

## 📌 Project Overview

NEXUS AI is a conversational AI application powered by the Google Gemini API and built with Python and Streamlit. It provides context-aware conversations, customizable system instructions, configurable model parameters, structured JSON responses and token usage analytics through a modern dark-themed interface.

The project demonstrates practical LLM API integration and end-to-end AI application development.

## 🚀 Key Features

- Multi-turn conversations with session-based chat history
- Custom system instructions
- Configurable temperature, Top-P and maximum output tokens
- Context optimization using recent conversation turns
- Text and structured JSON response modes
- Input, output and total token monitoring
- API authentication using environment variables
- Error handling for invalid requests, quota limits and API failures
- Clear conversation functionality
- High-contrast dark-themed Streamlit interface

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Google Gemini API | LLM inference |
| Google GenAI SDK | API integration |
| Streamlit | Interactive frontend |
| Python-dotenv | Environment configuration |
| JSON | Structured responses |
| Streamlit Session State | Conversation history |
| Streamlit Community Cloud | Public deployment |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Interface - app.py]
    B --> C[Chatbot Backend - chatbot.py]
    D[Session State - Chat History] --> C
    E[System Instructions and Model Parameters] --> C
    C --> F[Google Gemini API]
    F --> G[Response and Token Usage]
    G --> B
    B --> D
```

## 📂 Project Structure

```text
NEXUS-AI/
├── .streamlit/
│   └── config.toml
├── LLM_API_Experiments.ipynb
├── chatbot.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

- `chatbot.py`: Gemini API integration, context preparation, response generation and token extraction.
- `app.py`: Streamlit frontend, session state, model settings and conversation display.
- `LLM_API_Experiments.ipynb`: Practical experiments for LLM APIs, conversation management and structured outputs.
- `.streamlit/config.toml`: Dark theme configuration.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/NEXUS-AI.git
cd NEXUS-AI
```

Replace `YOUR_USERNAME` with the repository owner's GitHub username.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

Required packages: `streamlit`, `google-genai`, `python-dotenv`.

### 3. Configure Gemini API credentials

Create an API key at [Google AI Studio](https://aistudio.google.com/apikey).

Create a local `.env` file in the project root:

```ini
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_available_gemini_model_id
```

Use a model available to your Gemini API project. Never commit your `.env` file or API key to GitHub.

### 4. Run the application

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 💬 Conversation Management

The application stores user and assistant messages in `st.session_state`. For each request, the backend converts recent messages into Gemini's native message format and sends them together with the current question and system instructions. This enables context-aware follow-up responses while limiting repeated input tokens.

## 📊 Token and API Usage

Gemini response metadata is used to monitor token consumption. The application supports configurable output limits and recent-history selection to manage usage. Eligible free-tier requests have no per-token charge, but model availability, quotas and rate limits still apply. Paid usage depends on the selected model and current pricing.

## 🌐 Live Application

**Live Demo:** Add your public Streamlit application URL here after deployment.

To deploy:

1. Push the project to GitHub without the `.env` file.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Select the repository, branch and `app.py` as the main file.
4. Add the following under Advanced settings → Secrets:

```toml
GEMINI_API_KEY = "your_api_key"
GEMINI_MODEL = "your_available_gemini_model_id"
```

5. Deploy and test the generated public URL.

## 📸 Application Screenshots

<!-- Add your actual NEXUS AI screenshots here after uploading them to GitHub. -->

## 🎯 Learning Outcomes

- LLM API authentication and Python integration
- System, user and model message management
- Multi-turn conversation and context optimization
- Model parameter configuration
- Structured JSON generation and validation
- API error handling and token usage management
- Streamlit application development and cloud deployment

## Limitations

Chat history is session-based and is not permanently stored in a database. AI-generated responses may contain inaccuracies. Public application usage consumes the configured Gemini project's quota; a per-session request limit is not a global usage cap.

## 👩‍💻 Author

**Payal Babar**  
B.Tech — Artificial Intelligence & Data Science

Developed as part of the **LLM APIs & Application Development** module with Codomax Digital Solutions.
"# NEXUS-AI" 
