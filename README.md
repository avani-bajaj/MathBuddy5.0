# MathBuddy 5.0

MathBuddy 5.0 is a Streamlit app for grade‑school math practice. It mixes adaptive multiple‑choice quizzes, gentle UI customization, downloadable reports, and optional text‑to‑speech so learners can hear each question read aloud. Everything lives in `app.py`, so you can deploy or run it locally without extra modules.

## Features
- **Guided onboarding:** Collects student name, class, subject, and preferred theme (light/dark) before starting.
- **Adaptive quiz logic:** Keeps per‑session state, rotates through unasked questions, and adjusts difficulty based on correct/incorrect streaks.
- **Rich question metadata:** Questions include theme, difficulty, explanations, and curated distractors for better feedback.
- **Accessibility helpers:** Optional text‑to‑speech via `pyttsx3` or OS fallbacks, plus a dark theme and larger typography tweaks.
- **Progress tracking:** Stores answers, scores, and streaks with a summary report and downloadable CSV of the session.
- **Kid‑friendly design:** Custom CSS for “cards,” chips, and top bar controls keeps the interface tidy on tablets and laptops.

## Requirements
Install the Python dependencies once per environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
pip install -r requirements.txt
```

`pyttsx3` handles offline TTS. On macOS and Linux the app also attempts to fall back to `say`/`afconvert` or `espeak` if `pyttsx3` is unavailable. These tools are optional, but without them the TTS button will display a friendly error instead of audio.

## Running the app
```bash
streamlit run app.py
```

By default the app serves at <http://localhost:8501>. Use the Streamlit sidebar to toggle the UI theme, pick math topics, set quiz length, and download results.

## Project structure
```
.
├── app.py          # Streamlit application
├── requirements.txt
└── README.md
```

No additional backend services or databases are required. Update `QUESTIONS` inside `app.py` if you need a bigger question bank or different grade levels.
