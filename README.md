# 💠 APEX AI (Advanced Personal Execution System)

APEX AI is a modular, JARVIS-inspired personal AI assistant built from scratch in Python. Designed with a clean layered architecture, APEX aims to evolve from a context-aware conversational core into a full voice-controlled, desktop-automating personal operating assistant.

## Current Status: Phase 1 (Foundation & Conversational Core)
- [x] Modular project architecture (`config`, `services`, `app`)
- [x] Secure environment variable management
- [x] Google Gemini API integration (`google-genai` SDK)
- [x] Multi-turn contextual conversation memory
- [x] Graceful API error handling and Streamlit UI

## Tech Stack
- **Language:** Python 3.14.10
- **AI Engine:** Google Gemini API (`gemini-3.5-flash-lite`)
- **Frontend:** Streamlit
- **Security:** `python-dotenv`

## Local Setup (Windows PowerShell)
1. Clone the repository:
   ```powershell
   git clone [https://github.com/YOUR_USERNAME/apex-ai.git](https://github.com/YOUR_USERNAME/apex-ai.git)
   cd apex-ai