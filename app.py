import streamlit as st
import random
import pandas as pd
import tempfile
import os
import time

# --------------------------------------------
# App Setup
# --------------------------------------------
st.set_page_config(page_title="MathBuddy 5.0", layout="wide")


# --------------------------------------------
# Mock Question Bank (extendable)
# --------------------------------------------
QUESTIONS = [
    {
        "id": 1,
        "question_text": "What is 3/4 of 20?",
        "options": ["10", "12", "15", "18"],
        "correct_option": "15",
        "difficulty": "medium",
        "theme": "fractions",
        "explanation": "3/4 of 20 = 3 × (20/4) = 3 × 5 = 15."
    },
    {
        "id": 2,
        "question_text": "Which fraction is equivalent to 2/3?",
        "options": ["4/9", "6/9", "8/12", "10/18"],
        "correct_option": "6/9",
        "difficulty": "easy",
        "theme": "fractions",
        "explanation": "Multiply numerator and denominator by the same number: 2×3 / 3×3 = 6/9."
    },
    {
        "id": 3,
        "question_text": "Compare: Which is greater, 5/8 or 1/2?",
        "options": ["5/8", "1/2", "They are equal", "Cannot be determined"],
        "correct_option": "5/8",
        "difficulty": "medium",
        "theme": "fractions",
        "explanation": "1/2 = 4/8, and 5/8 is greater than 4/8."
    },
    {
        "id": 4,
        "question_text": "Add the fractions: 1/4 + 2/4 = ?",
        "options": ["1/8", "1/2", "3/4", "1"],
        "correct_option": "3/4",
        "difficulty": "easy",
        "theme": "fractions",
        "explanation": "Same denominator: (1+2)/4 = 3/4."
    },
    {
        "id": 5,
        "question_text": "3/5 + 2/15 = ?",
        "options": ["1/3", "11/15", "13/15", "15/15"],
        "correct_option": "11/15",
        "difficulty": "hard",
        "theme": "fractions",
        "explanation": "Common denominator 15: 3/5 = 9/15, 9/15 + 2/15 = 11/15."
    },
    {
        "id": 6,
        "question_text": "What is 0.6 + 0.75?",
        "options": ["1.15", "1.25", "1.30", "1.35"],
        "correct_option": "1.35",
        "difficulty": "medium",
        "theme": "decimals",
        "explanation": "0.6 + 0.75 = 1.35."
    },
    {
        "id": 7,
        "question_text": "Which is larger: 0.49 or 0.5?",
        "options": ["0.49", "0.5", "They are equal", "Cannot be determined"],
        "correct_option": "0.5",
        "difficulty": "easy",
        "theme": "decimals",
        "explanation": "0.49 is slightly less than 0.5."
    },
    {
        "id": 8,
        "question_text": "Multiply: 0.5 × 0.8 = ?",
        "options": ["0.04", "0.4", "4.0", "0.08"],
        "correct_option": "0.4",
        "difficulty": "medium",
        "theme": "decimals",
        "explanation": "Half of 0.8 is 0.4."
    },
    {
        "id": 9,
        "question_text": "A rectangle has length 8 cm and width 5 cm. What is its perimeter?",
        "options": ["13 cm", "16 cm", "26 cm", "40 cm"],
        "correct_option": "26 cm",
        "difficulty": "easy",
        "theme": "geometry",
        "explanation": "Perimeter = 2 × (L + W) = 2 × (8 + 5) = 26 cm."
    },
    {
        "id": 10,
        "question_text": "A triangle has base 10 cm and height 6 cm. What is its area?",
        "options": ["16 cm²", "30 cm²", "60 cm²", "120 cm²"],
        "correct_option": "30 cm²",
        "difficulty": "medium",
        "theme": "geometry",
        "explanation": "Area = 1/2 × base × height = 1/2 × 10 × 6 = 30 cm²."
    },
    {
        "id": 11,
        "question_text": "What is the sum of angles in a triangle?",
        "options": ["90°", "180°", "270°", "360°"],
        "correct_option": "180°",
        "difficulty": "easy",
        "theme": "geometry",
        "explanation": "Angles in any triangle add up to 180°."
    },
    {
        "id": 12,
        "question_text": "Calculate: 36 × 7",
        "options": ["242", "252", "262", "272"],
        "correct_option": "252",
        "difficulty": "medium",
        "theme": "arithmetic",
        "explanation": "36 × 7 = 252."
    },
    {
        "id": 13,
        "question_text": "Compute: 84 ÷ 6",
        "options": ["12", "13", "14", "15"],
        "correct_option": "14",
        "difficulty": "easy",
        "theme": "arithmetic",
        "explanation": "84 ÷ 6 = 14."
    },
    {
        "id": 14,
        "question_text": "Evaluate: 5 + 3 × 4",
        "options": ["32", "17", "20", "24"],
        "correct_option": "17",
        "difficulty": "medium",
        "theme": "arithmetic",
        "explanation": "Multiplication first: 3×4=12, then 5+12=17."
    },
    {
        "id": 15,
        "question_text": "Convert 250 centimeters to meters.",
        "options": ["0.25 m", "2.5 m", "25 m", "2500 m"],
        "correct_option": "2.5 m",
        "difficulty": "easy",
        "theme": "measurement",
        "explanation": "100 cm = 1 m, so 250 cm = 2.5 m."
    },
    {
        "id": 16,
        "question_text": "A train travels 120 km in 2 hours. What is its average speed?",
        "options": ["40 km/h", "50 km/h", "60 km/h", "70 km/h"],
        "correct_option": "60 km/h",
        "difficulty": "medium",
        "theme": "measurement",
        "explanation": "Speed = distance ÷ time = 120 ÷ 2 = 60 km/h."
    },
    {
        "id": 17,
        "question_text": "Word problem: Mia has 36 stickers. She shares them equally among 4 friends. How many stickers does each friend get?",
        "options": ["6", "7", "8", "9"],
        "correct_option": "9",
        "difficulty": "easy",
        "theme": "word problems",
        "explanation": "36 ÷ 4 = 9."
    },
    {
        "id": 18,
        "question_text": "Word problem: A bakery makes 125 cupcakes. They pack them into boxes of 8. How many full boxes can they make and how many cupcakes are left?",
        "options": ["15 boxes, 5 left", "15 boxes, 7 left", "16 boxes, 5 left", "16 boxes, 7 left"],
        "correct_option": "15 boxes, 5 left",
        "difficulty": "hard",
        "theme": "word problems",
        "explanation": "125 ÷ 8 = 15 remainder 5, so 15 boxes with 5 left."
    }
]

ALL_THEMES = ["All", "fractions", "decimals", "geometry", "arithmetic", "measurement", "word problems"]
CLASSES = [f"Class {i}" for i in range(3, 9)]  # Class 3 to Class 8


# --------------------------------------------
# Helpers: Session State and Theming
# --------------------------------------------
def init_session_state():
    """Initialize all session_state keys to ensure stable reruns."""
    defaults = {
        "theme": "light",
        "user_name": "",
        "user_class": "Class 5",
        "user_subject": "Math – Grade 5",
        "user_theme": "All",
        "quiz_started": False,
        "quiz_finished": False,
        "current_difficulty": "easy",
        "questions_asked": [],
        "answers": [],
        "score": 0,
        "streak_correct": 0,
        "streak_incorrect": 0,
        "current_question_id": None,
        "quiz_length": 10,
        "selected_option": None,
        "tts_error": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def apply_theme_css(theme: str):
    """Inject simple light/dark CSS for a clean, kid-friendly look."""
    if theme == "dark":
        bg = "#0f172a"  # slate-900
        text = "#e2e8f0"  # slate-200
        card_bg = "#1e293b"  # slate-800
        accent = "#38bdf8"  # sky-400
        badge_easy = "#22c55e"   # green-500
        badge_med = "#f59e0b"    # amber-500
        badge_hard = "#ef4444"   # red-500
        control_border = "rgba(226,232,240,0.25)"
        placeholder = "rgba(226,232,240,0.65)"
    else:
        bg = "#f8fafc"  # slate-50
        text = "#0f172a"  # slate-900
        card_bg = "#ffffff"
        accent = "#0284c7"  # sky-700
        badge_easy = "#16a34a"   # green-600
        badge_med = "#d97706"    # amber-600
        badge_hard = "#dc2626"   # red-600
        control_border = "rgba(15,23,42,0.15)"
        placeholder = "rgba(15,23,42,0.55)"

    # Persist key theme colors for inline-styled elements (e.g., sidebar labels)
    st.session_state["_theme_colors"] = {
        "text": text,
        "bg": bg,
        "card_bg": card_bg,
        "accent": accent,
    }

    st.markdown(
        f"""
        <style>
        html, body, [data-testid="stAppViewContainer"] {{
            background-color: {bg};
            color: {text};
        }}
        /* Sidebar visibility */
        [data-testid="stSidebar"] {{
            background-color: {card_bg} !important;
        }}
        [data-testid="stSidebar"], [data-testid="stSidebar"] * {{ color: {text} !important; }}
        /* Ensure headings and markdown text are readable in dark mode */
        h1, h2, h3, h4, h5, h6 {{
            color: {text} !important;
        }}
        [data-testid="stMarkdownContainer"], .stMarkdown p, .stMarkdown span, label {{
            color: {text} !important;
        }}
        /* Inputs / selects visibility across app and sidebar */
        .stTextInput input, .stTextArea textarea, .stNumberInput input {{
            background: {card_bg};
            color: {text};
            border: 1px solid {control_border};
        }}
        .stTextInput input::placeholder, .stTextArea textarea::placeholder {{
            color: {placeholder};
        }}
        [data-baseweb="select"] > div {{
            background: {card_bg};
            color: {text};
            border: 1px solid {control_border};
        }}
        .math-card {{
            background: {card_bg};
            border-radius: 12px;
            padding: 1.25rem;
            border: 1px solid rgba(0,0,0,0.05);
        }}
        .title-accent {{
            color: {accent};
        }}
        .chip {{
            display:inline-block; padding:0.25rem 0.6rem; border-radius:9999px;
            font-size:0.85rem; margin-right:0.4rem; border:1px solid rgba(0,0,0,0.08);
        }}
        .chip.easy {{ background: rgba(34,197,94,0.12); color: {badge_easy}; }}
        .chip.medium {{ background: rgba(245,158,11,0.12); color: {badge_med}; }}
        .chip.hard {{ background: rgba(239,68,68,0.12); color: {badge_hard}; }}
        .topbar {{ display:flex; justify-content:flex-end; align-items:center; gap: 0.5rem; margin-bottom: 0.5rem; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# --------------------------------------------
# Helpers: TTS
# --------------------------------------------
def generate_tts_audio(text: str, qid: int):
    """
    Generates a TTS audio file for the question using pyttsx3 (offline).
    Returns a file path to a .wav file or None if generation failed.

    Install dependency locally if needed:
      pip install pyttsx3

    Some systems (e.g., macOS) may not support saving directly; we handle errors gracefully.
    """
    try:
        import pyttsx3  # Lazy import so the app still runs without it
        tmpdir = tempfile.gettempdir()
        out_path = os.path.join(tmpdir, f"mathbuddy_q{qid}_{int(time.time())}.wav")
        engine = pyttsx3.init()
        # Slightly slower rate for clarity with kids
        try:
            rate = engine.getProperty("rate")
            engine.setProperty("rate", int(rate * 0.9))
        except Exception:
            pass
        engine.save_to_file(text, out_path)
        engine.runAndWait()
        if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
            return out_path
        else:
            raise RuntimeError("pyttsx3 did not produce an audio file")
    except Exception:
        # Fallbacks using system tools
        try:
            import sys, shutil, subprocess
            tmpdir = tempfile.gettempdir()
            ts = int(time.time())
            if sys.platform == "darwin":
                aiff_path = os.path.join(tmpdir, f"mathbuddy_q{qid}_{ts}.aiff")
                subprocess.run(["say", "-o", aiff_path, text], check=True)
                # Convert to WAV if possible for broader browser support
                if shutil.which("afconvert"):
                    wav_path = os.path.join(tmpdir, f"mathbuddy_q{qid}_{ts}.wav")
                    try:
                        subprocess.run(["afconvert", aiff_path, wav_path, "-d", "LEI16@16000"], check=True)
                        if os.path.exists(wav_path) and os.path.getsize(wav_path) > 0:
                            return wav_path
                    except Exception:
                        pass
                # Otherwise, return the AIFF and hope the browser supports it
                if os.path.exists(aiff_path) and os.path.getsize(aiff_path) > 0:
                    return aiff_path
            elif sys.platform.startswith("linux") and shutil.which("espeak"):
                wav_path = os.path.join(tmpdir, f"mathbuddy_q{qid}_{ts}.wav")
                subprocess.run(["espeak", "-w", wav_path, text], check=True)
                if os.path.exists(wav_path) and os.path.getsize(wav_path) > 0:
                    return wav_path
        except Exception as ef:
            st.session_state["tts_error"] = f"TTS fallback failed: {ef}"
        st.session_state["tts_error"] = st.session_state.get("tts_error") or "TTS is not available on this system."
        return None


# --------------------------------------------
# Helpers: Quiz Logic
# --------------------------------------------
def get_question_by_id(qid: int):
    for q in QUESTIONS:
        if q["id"] == qid:
            return q
    return None


def get_next_question():
    """
    Select the next question based on:
    - current difficulty
    - selected theme (if not 'All')
    - not asked yet

    Falls back progressively to relax constraints, then any unasked.
    """
    asked_ids = set(st.session_state["questions_asked"])
    difficulty = st.session_state["current_difficulty"]
    user_theme = st.session_state["user_theme"]

    def matches(q, dif=None, th=None):
        dif_ok = (dif is None) or (q["difficulty"] == dif)
        th_ok = (th is None) or (q["theme"].lower() == th.lower())
        return dif_ok and th_ok and (q["id"] not in asked_ids)

    # Preferred: difficulty + theme
    if user_theme != "All":
        candidates = [q for q in QUESTIONS if matches(q, difficulty, user_theme)]
        if candidates:
            return random.choice(candidates)

    # Next: difficulty only
    candidates = [q for q in QUESTIONS if matches(q, difficulty, None)]
    if candidates:
        return random.choice(candidates)

    # Next: theme only (if not All)
    if user_theme != "All":
        candidates = [q for q in QUESTIONS if matches(q, None, user_theme)]
        if candidates:
            return random.choice(candidates)

    # Finally: any unasked
    candidates = [q for q in QUESTIONS if q["id"] not in asked_ids]
    if candidates:
        return random.choice(candidates)

    return None


def update_difficulty(is_correct: bool):
    """Adjust the current difficulty based on streaks of correct/incorrect answers."""
    if is_correct:
        st.session_state["streak_correct"] += 1
        st.session_state["streak_incorrect"] = 0
    else:
        st.session_state["streak_incorrect"] += 1
        st.session_state["streak_correct"] = 0

    level = st.session_state["current_difficulty"]
    if st.session_state["streak_correct"] >= 2:
        if level == "easy":
            st.session_state["current_difficulty"] = "medium"
        elif level == "medium":
            st.session_state["current_difficulty"] = "hard"
        st.session_state["streak_correct"] = 0
    elif st.session_state["streak_incorrect"] >= 2:
        if level == "hard":
            st.session_state["current_difficulty"] = "medium"
        elif level == "medium":
            st.session_state["current_difficulty"] = "easy"
        st.session_state["streak_incorrect"] = 0


def start_quiz(keep_theme=True):
    """Initialize a fresh quiz session."""
    st.session_state["quiz_started"] = True
    st.session_state["quiz_finished"] = False
    st.session_state["score"] = 0
    st.session_state["streak_correct"] = 0
    st.session_state["streak_incorrect"] = 0
    st.session_state["current_difficulty"] = "easy"
    st.session_state["questions_asked"] = []
    st.session_state["answers"] = []
    # selection state resets naturally because each question uses a unique key
    st.session_state["tts_error"] = ""

    if not keep_theme:
        st.session_state["user_theme"] = "All"

    q = get_next_question()
    st.session_state["current_question_id"] = q["id"] if q else None


def finish_quiz():
    st.session_state["quiz_started"] = False
    st.session_state["quiz_finished"] = True


# --------------------------------------------
# UI Components
# --------------------------------------------
def difficulty_chip(diff: str) -> str:
    d = diff.lower()
    label = "Easy" if d == "easy" else "Medium" if d == "medium" else "Hard"
    return f'<span class="chip {d}">{label}</span>'


def theme_chip(theme: str) -> str:
    return f'<span class="chip">{theme.title()}</span>'


def show_onboarding():
    st.markdown("### 🤖 Hello there, math explorer!")
    st.write("Welcome to MathBuddy 5.0 — your friendly Grade 5 math quiz buddy. Let's get to know you first!")

    col1, col2 = st.columns([2, 1])
    with col1:
        name = st.text_input("Your name", value=st.session_state["user_name"], placeholder="Type your name...")
        st.session_state["user_name"] = name.strip()

        klass = st.selectbox("Your class", CLASSES, index=CLASSES.index(st.session_state["user_class"]))
        st.session_state["user_class"] = klass

        subj = st.text_input("Subject (for now fixed)", value=st.session_state["user_subject"])
        st.session_state["user_subject"] = subj

        theme = st.selectbox("Choose a topic/theme", ALL_THEMES, index=ALL_THEMES.index(st.session_state["user_theme"]))
        st.session_state["user_theme"] = theme

    with col2:
        st.markdown("<div class='math-card'>"
                    "<b>Tip:</b> You can pick a topic like Fractions or Geometry, "
                    "or keep it as 'All' to mix it up!"
                    "</div>", unsafe_allow_html=True)

    st.write("Ready to begin?")
    colA, colB = st.columns([1, 1])
    with colA:
        start = st.button("🚀 Start Quiz")
    with colB:
        later = st.button("⏸️ Not now")

    if start:
        if st.session_state["user_name"]:
            start_quiz(keep_theme=True)
        else:
            st.warning("Please enter your name to start.")
    elif later:
        st.info("No worries! Click Start whenever you're ready.")


def _rerun():
    """Compatibility wrapper for rerun across Streamlit versions."""
    if hasattr(st, "rerun"):
        st.rerun()
    else:
        st.experimental_rerun()


def show_quiz():
    # Load current question; if missing, pick one
    if st.session_state["current_question_id"] is None:
        q = get_next_question()
        st.session_state["current_question_id"] = q["id"] if q else None

    q = get_question_by_id(st.session_state["current_question_id"])
    if not q:
        finish_quiz()
        return

    total = st.session_state["quiz_length"]
    asked_count = len(st.session_state["questions_asked"])
    current_number = asked_count + 1

    st.markdown(f"#### 📘 Question {current_number} of {total}")
    st.progress(min(current_number - 1, total) / total)

    # Badges row
    chips = difficulty_chip(q["difficulty"]) + " " + theme_chip(q["theme"])
    st.markdown(chips, unsafe_allow_html=True)

    # Card with question
    st.markdown("<div class='math-card'>", unsafe_allow_html=True)
    st.write(f"🧠 {q['question_text']}")

    col1, col2 = st.columns([3, 1])
    with col1:
        select_key = f"selected_option_{q['id']}"
        selected = st.radio(
            "Choose your answer:",
            q["options"],
            index=None,
            key=select_key,
            horizontal=False,
        )
        next_disabled = (selected is None)
        if st.button("Next ➡️", disabled=next_disabled):
            user_answer = selected
            is_correct = (user_answer == q["correct_option"]) if user_answer else False
            if is_correct:
                st.session_state["score"] += 1

            # Store answer record
            st.session_state["answers"].append({
                "question_id": q["id"],
                "user_answer": user_answer,
                "is_correct": is_correct,
                "difficulty": q["difficulty"],
                "theme": q["theme"]
            })

            # Update asked list
            st.session_state["questions_asked"].append(q["id"])

            # Simple feedback
            if is_correct:
                st.success("✅ Correct! " + q["explanation"])
            else:
                st.error(f"❌ Oops! The correct answer is: {q['correct_option']}.")
                st.info("Explanation: " + q["explanation"])

            # Update difficulty adaptively
            update_difficulty(is_correct)

            # Move to next or finish
            if len(st.session_state["questions_asked"]) >= st.session_state["quiz_length"]:
                finish_quiz()
                _rerun()
            else:
                next_q = get_next_question()
                st.session_state["current_question_id"] = next_q["id"] if next_q else None
                _rerun()

    with col2:
        if st.button("🔊 Hear the question"):
            audio_path = generate_tts_audio(q["question_text"], q["id"])
            if audio_path and os.path.exists(audio_path):
                try:
                    ext = os.path.splitext(audio_path)[1].lower()
                    fmt = "audio/wav" if ext == ".wav" else "audio/aiff" if ext in (".aiff", ".aif") else None
                    with open(audio_path, "rb") as f:
                        st.audio(f.read(), format=fmt)
                except Exception as pe:
                    st.warning(f"Could not play audio: {pe}")
            else:
                err = st.session_state.get("tts_error") or "Text-to-speech is not available on this system."
                st.warning(err)

    st.markdown("</div>", unsafe_allow_html=True)


# --------------------------------------------
# Chatbot (optional, with safe fallback)
# --------------------------------------------
def ensure_chat_state():
    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []
    if "chat_model_loaded" not in st.session_state:
        st.session_state["chat_model_loaded"] = False
    if "chat_pipeline" not in st.session_state:
        st.session_state["chat_pipeline"] = None


def try_load_open_source_model():
    """Try to load a small open-source text generation model (FLAN-T5 small)."""
    if st.session_state.get("chat_model_loaded"):
        return st.session_state.get("chat_pipeline")
    try:
        from transformers import pipeline
        # text2text-generation for instruction following
        pipe = pipeline("text2text-generation", model="google/flan-t5-small")
        st.session_state["chat_pipeline"] = pipe
        st.session_state["chat_model_loaded"] = True
        return pipe
    except Exception:
        st.session_state["chat_pipeline"] = None
        st.session_state["chat_model_loaded"] = False
        return None


def chatbot_fallback_response(prompt: str) -> str:
    """A lightweight helper that finds related questions and offers hints/explanations."""
    # Search by simple keyword overlap with question_text/theme
    p = prompt.lower()
    scored = []
    for q in QUESTIONS:
        text = (q["question_text"] + " " + q["theme"]).lower()
        score = sum(1 for w in p.split() if w in text)
        if score:
            scored.append((score, q))
    scored.sort(reverse=True, key=lambda x: x[0])
    if scored:
        best = scored[0][1]
        return (
            f"Here's a tip related to {best['theme']}:\n"
            f"Q: {best['question_text']}\n"
            f"Hint: {best['explanation']}\n"
            "Try to break the problem into smaller steps and check your units."
        )
    return (
        "I'm your MathBuddy! I can help with fractions, decimals, geometry, and more. "
        "Ask me about a topic or a step you're stuck on."
    )


def get_chatbot_response(prompt: str) -> str:
    pipe = try_load_open_source_model()
    if pipe is not None:
        try:
            # Keep responses concise and kid-friendly
            full_prompt = (
                "You are a friendly Grade 5 math helper. Explain simply and step-by-step.\n"
                f"Question: {prompt}\nAnswer:"
            )
            out = pipe(full_prompt, max_new_tokens=128)
            txt = out[0]["generated_text"].strip()
            return txt
        except Exception:
            pass
    # Fallback
    return chatbot_fallback_response(prompt)


def show_chat_tab():
    ensure_chat_state()

    st.markdown("### 💬 MathBuddy Chat")
    st.write("Ask me anything about your math questions. I’ll do my best to help!")

    for msg in st.session_state["chat_history"]:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_msg = st.chat_input("Type your question here…")
    if user_msg:
        st.session_state["chat_history"].append({"role": "user", "content": user_msg})
        with st.chat_message("user"):
            st.write(user_msg)
        with st.chat_message("assistant"):
            with st.spinner("Thinking…"):
                reply = get_chatbot_response(user_msg)
                st.write(reply)
        st.session_state["chat_history"].append({"role": "assistant", "content": reply})


def show_results():
    answers = st.session_state["answers"]
    total = len(answers)
    correct = sum(1 for a in answers if a["is_correct"])
    accuracy = round((correct / total) * 100) if total else 0

    # Badge by performance
    if accuracy >= 90:
        badge = "Math Champ 🏆"
    elif accuracy >= 70:
        badge = "Rising Star 🌟"
    else:
        badge = "Keep Practicing 💪"

    st.markdown(f"### 🎉 Great job, {st.session_state['user_name']}!")
    st.write(f"You answered {correct} out of {total} correctly. That’s {accuracy}%.")
    st.subheader(badge)

    if total > 0:
        df = pd.DataFrame(answers)
        # Difficulty summary
        diff_summary = df.groupby("difficulty")["is_correct"].agg(["count", "sum"]).reset_index()
        diff_summary.rename(columns={"count": "total", "sum": "correct"}, inplace=True)
        diff_summary["accuracy_%"] = (diff_summary["correct"] / diff_summary["total"] * 100).round(1)

        st.markdown("#### 📊 Accuracy by Difficulty")
        chart_df = diff_summary.set_index("difficulty")["accuracy_%"].reindex(["easy", "medium", "hard"]).fillna(0)
        st.bar_chart(chart_df)

        # Accuracy by theme
        st.markdown("#### 🧩 Accuracy by Theme")
        theme_summary = df.groupby("theme")["is_correct"].agg(["count", "sum"]).reset_index()
        theme_summary.rename(columns={"count": "total", "sum": "correct"}, inplace=True)
        theme_summary["accuracy_%"] = (theme_summary["correct"] / theme_summary["total"] * 100).round(1)
        st.dataframe(theme_summary.sort_values("accuracy_%", ascending=False), use_container_width=True)

        # Kid-friendly feedback
        best_diffs = diff_summary.sort_values("accuracy_%", ascending=False)
        best_diff = best_diffs.iloc[0]["difficulty"] if len(best_diffs) > 0 else ""
        worst_diff = best_diffs.iloc[-1]["difficulty"] if len(best_diffs) > 0 else ""

        st.markdown("#### 💬 Feedback")
        if best_diff:
            st.write(f"- You did well with {best_diff.title()} questions! 👍")
        if best_diff and worst_diff and best_diff != worst_diff:
            st.write(f"- A bit more practice with {worst_diff.title()} questions will make you unstoppable! 🚀")

    # Buttons to replay
    st.write("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔁 Play again (same theme)"):
            start_quiz(keep_theme=True)
            _rerun()
    with col2:
        if st.button("🎯 Play again (choose theme)"):
            # Back to onboarding
            st.session_state["quiz_started"] = False
            st.session_state["quiz_finished"] = False
            st.session_state["questions_asked"] = []
            st.session_state["answers"] = []
            st.session_state["score"] = 0
            st.session_state["current_question_id"] = None
            st.session_state["current_difficulty"] = "medium"
            _rerun()


# --------------------------------------------
# Sidebar and Main Routing
# --------------------------------------------
def sidebar_ui():
    colors = st.session_state.get("_theme_colors", {})
    txt = colors.get("text", "#0f172a")
    st.sidebar.markdown(f"<h2 style='margin:0;color:{txt}'>MathBuddy 5.0</h2>", unsafe_allow_html=True)
    # Quick info only (theme toggle moved to top-right)
    if st.session_state["user_name"]:
        st.sidebar.markdown(f"<div style='color:{txt}'>👤 {st.session_state['user_name']}</div>", unsafe_allow_html=True)
    if st.session_state["user_class"]:
        st.sidebar.markdown(f"<div style='color:{txt}'>🏫 {st.session_state['user_class']}</div>", unsafe_allow_html=True)


def theme_toggle_topbar():
    """Show a top-right dark mode toggle and update theme state."""
    # A small top bar area aligned to the right
    col_spacer, col_toggle = st.columns([5, 1])
    with col_toggle:
        dark_on = st.toggle("🌙 Dark mode", value=(st.session_state["theme"] == "dark"))
        st.session_state["theme"] = "dark" if dark_on else "light"


def main():
    init_session_state()
    # Show theme toggle first to capture the user's preference early
    theme_toggle_topbar()
    apply_theme_css(st.session_state["theme"])
    sidebar_ui()

    # Greeting header
    st.markdown("## <span class='title-accent'>MathBuddy 5.0</span> – Your Adaptive Grade 5 Math Quiz Pal 🎒🧮", unsafe_allow_html=True)

    # Two main tabs: Quiz and Chat
    quiz_tab, chat_tab = st.tabs(["🧪 Quiz", "🤖 Chatbot"])

    with quiz_tab:
        if not st.session_state["quiz_started"] and not st.session_state["quiz_finished"]:
            show_onboarding()
        elif st.session_state["quiz_started"]:
            show_quiz()
        else:
            show_results()

    with chat_tab:
        show_chat_tab()


if __name__ == "__main__":
    main()
