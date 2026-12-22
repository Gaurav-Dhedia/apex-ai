# 💠 APEX AI — Personal Desktop Intelligence

**APEX (Advanced Personal Execution System)** is a modular, voice-enabled, privacy-first personal AI assistant built with **Python 3.14**, **Streamlit**, **Google Gemini (`gemini-3.5-flash-lite`)**, and **SQLite**.

## 🚀 Completed Roadmap (All 8 Phases)
- [x] **Phase 1 — Foundation:** Modular architecture, `.env` API security, and Gemini chatbot core.
- [x] **Phase 2 — Futuristic HUD:** Aerospace-inspired dark navy/cyan UI with animated circular AI core.
- [x] **Phase 3 — Voice Intelligence:** Browser microphone speech-to-text & neural text-to-speech replies.
- [x] **Phase 4 — Desktop Automation:** Safe allowlisted app/website launcher and folder creation with human-in-the-loop approval.
- [x] **Phase 5 — Internet Intelligence:** Live web search (`ddgs`) and URL summarization with clickable source references.
- [x] **Phase 6 — Personal Memory:** Local SQLite database persisting chat history and user-approved long-term memories.
- [x] **Phase 7 — Advanced Intelligence:** PDF/document text extraction (`pypdf`), native image understanding, and selectable skill modes (General, Coding, Research).
- [x] **Phase 8 — Optimization & Deployment:** Centralized logging (`logs/apex.log`), one-click Windows launcher (`launch_apex.bat`), and production documentation.

## 🛠️ Quick Start (Windows)
```powershell
git clone [https://github.com/Gaurav-Dhedia/apex-ai.git](https://github.com/Gaurav-Dhedia/apex-ai.git)
cd apex-ai
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env   # Add your GEMINI_API_KEY
streamlit run app.py