import streamlit as st
import pickle
import numpy as np
import google.generativeai as genai

# =============================
# GEMINI API CONFIG
# =============================

genai.configure(api_key="AIzaSyBg8nNJfryn6V7yKpjBTls5WmsnW1mSA0M")
model_gemini = genai.GenerativeModel("models/gemini-2.0-flash")

# =============================
# LOAD DATA
# =============================

model = pickle.load(open("model.pkl", "rb"))
all_symptoms = pickle.load(open("symptoms.pkl", "rb"))
disease_description = pickle.load(open("description.pkl", "rb"))
disease_precautions = pickle.load(open("precautions.pkl", "rb"))
symptom_severity = pickle.load(open("severity.pkl", "rb"))

# =============================
# PAGE CONFIG
# =============================

st.set_page_config(page_title="MediScan AI", page_icon="🩺", layout="wide")

# =============================
# CSS — COMPLETE THEME + FIXES
# =============================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

/* ─── ROOT VARS ─── */
:root {
    --bg:       #050d18;
    --surface:  #0c1a2e;
    --surface2: #102035;
    --border:   rgba(56,139,255,0.18);
    --accent:   #3d8eff;
    --accent-lo:rgba(61,142,255,0.12);
    --glow:     rgba(61,142,255,0.30);
    --green:    #22d193;
    --yellow:   #f0b429;
    --red:      #f0544f;
    --text:     #c8d8f0;
    --muted:    #4e6a8a;
    --bright:   #e8f2ff;
    --r:        12px;
    --r-sm:     8px;
}

/* ─── FULL APP BG ─── */
html, body,
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
.main .block-container,
.block-container {
    background-color: var(--bg) !important;
    font-family: 'Sora', sans-serif !important;
    color: var(--text) !important;
}

/* ─── HEADER ─── */
header[data-testid="stHeader"],
[data-testid="stToolbar"] {
    background: var(--bg) !important;
    border-bottom: 1px solid var(--border) !important;
}

/* ─── ALL TEXT ─── */
h1,h2,h3,h4,h5,h6,p,span,div,label,li,a,small,
.stMarkdown,.stMarkdown p,[class*="css"] {
    font-family: 'Sora', sans-serif !important;
    color: var(--text) !important;
}
code,pre { font-family: 'DM Mono', monospace !important; }

/* ═══════════════════════════════════════
   MULTISELECT — FULL VISIBILITY FIX
═══════════════════════════════════════ */
div[data-baseweb="select"],
div[data-baseweb="select"] > div,
div[data-baseweb="select"] > div > div {
    background-color: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--r-sm) !important;
}
div[data-baseweb="select"]:focus-within > div {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-lo) !important;
}
/* typed text inside multiselect */
div[data-baseweb="select"] input {
    color: var(--bright) !important;
    caret-color: var(--accent) !important;
    background: transparent !important;
    font-family: 'Sora', sans-serif !important;
}
/* placeholder */
div[data-baseweb="select"] [data-placeholder],
div[data-baseweb="select"] [placeholder] {
    color: var(--muted) !important;
}
/* selected pill tags */
[data-baseweb="tag"] {
    background-color: var(--accent-lo) !important;
    border: 1px solid rgba(61,142,255,0.35) !important;
    border-radius: 6px !important;
}
[data-baseweb="tag"] span {
    color: var(--accent) !important;
    font-size: 0.78rem !important;
    font-weight: 500 !important;
}
[data-baseweb="tag"] button,
[data-baseweb="tag"] button span {
    color: var(--accent) !important;
}
/* dropdown popover */
[data-baseweb="popover"],
[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #0f1e32 !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--r-sm) !important;
}
/* dropdown list items */
li[role="option"],
[role="option"] {
    background-color: #0f1e32 !important;
    color: var(--bright) !important;
    font-size: 0.87rem !important;
    font-family: 'Sora', sans-serif !important;
}
li[role="option"]:hover,
[role="option"]:hover,
[aria-selected="true"] {
    background-color: var(--accent-lo) !important;
    color: var(--accent) !important;
}
/* widget label */
label[data-testid="stWidgetLabel"] p,
label[data-testid="stWidgetLabel"] {
    color: var(--bright) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
}

/* ─── BUTTON ─── */
.stButton > button {
    background: linear-gradient(135deg,#1958cc 0%,#3d8eff 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: var(--r-sm) !important;
    padding: 0.65rem 1.5rem !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.03em !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 18px var(--glow) !important;
    width: 100% !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px var(--glow) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ─── CHAT INPUT ─── */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] textarea {
    background-color: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--r-sm) !important;
    color: var(--bright) !important;
    font-family: 'Sora', sans-serif !important;
}
[data-testid="stChatInput"] > div:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-lo) !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: var(--muted) !important;
}

/* ─── CHAT MESSAGES ─── */
[data-testid="stChatMessage"] {
    background-color: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--r) !important;
    padding: 0.9rem 1.1rem !important;
    margin-bottom: 0.5rem !important;
}
[data-testid="stChatMessageContent"] p,
[data-testid="stChatMessageContent"] {
    color: var(--text) !important;
}

/* ─── PROGRESS / SPINNER ─── */
.stProgress > div > div { background-color: var(--surface2) !important; border-radius:4px !important; }
.stProgress > div > div > div { background: linear-gradient(90deg,#1958cc,#3d8eff,#22d193) !important; border-radius:4px !important; }
.stSpinner > div { border-top-color: var(--accent) !important; }

/* ─── DIVIDER ─── */
hr { border-color: var(--border) !important; margin: 1.2rem 0 !important; }

/* ─── SCROLLBAR ─── */
::-webkit-scrollbar { width:5px; }
::-webkit-scrollbar-track { background:var(--bg); }
::-webkit-scrollbar-thumb { background:var(--surface2); border-radius:3px; }

/* ════════════════════════════
   CUSTOM UI COMPONENTS
════════════════════════════ */
.hero {
    background: linear-gradient(135deg,#070e1c 0%,#0c1a2e 60%,#0a1628 100%);
    border: 1px solid var(--border); border-radius: 18px;
    padding: 2rem 2rem; margin-bottom: 1.6rem;
    position: relative; overflow: hidden;
}
.hero::before {
    content:''; position:absolute; top:-80px; right:-60px;
    width:260px; height:260px;
    background: radial-gradient(circle,rgba(61,142,255,0.12) 0%,transparent 70%);
    border-radius:50%; pointer-events:none;
}
.hero-title {
    font-size:1.9rem; font-weight:700;
    background: linear-gradient(130deg,#e8f2ff 0%,#3d8eff 100%);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;
    margin:0.25rem 0;
}
.hero-sub { color:var(--muted); font-size:0.88rem; margin:0; }
.pill {
    display:inline-flex; align-items:center; gap:5px;
    background:var(--accent-lo); border:1px solid var(--border);
    border-radius:20px; padding:3px 11px;
    font-size:0.73rem; color:var(--accent); font-weight:500;
    margin-right:6px; margin-top:8px;
}
.mlbl {
    font-size:0.67rem; font-weight:700; letter-spacing:0.12em;
    text-transform:uppercase; color:var(--muted); margin-bottom:0.45rem;
}
.result-card {
    background:linear-gradient(135deg,#0a1628,#0d1e3a);
    border:1px solid rgba(61,142,255,0.28); border-radius:var(--r);
    padding:1.4rem; margin-bottom:0.9rem;
    position:relative; overflow:hidden;
}
.result-card::before {
    content:''; position:absolute; top:0; left:0; right:0; height:2px;
    background:linear-gradient(90deg,#1958cc,#3d8eff,#22d193);
}
.result-disease { font-size:1.45rem; font-weight:700; color:var(--bright); margin:0.2rem 0 0; }
.result-lbl { font-size:0.68rem; text-transform:uppercase; letter-spacing:0.1em; color:var(--accent); font-weight:600; }

.prob-row {
    background:var(--surface2); border:1px solid var(--border);
    border-radius:var(--r-sm); padding:0.7rem 1rem;
    margin-bottom:0.4rem; transition:border-color 0.2s;
}
.prob-row:hover { border-color:rgba(61,142,255,0.35); }
.prob-bar { height:4px; background:var(--surface); border-radius:2px; margin-top:6px; overflow:hidden; }
.prob-fill { height:100%; border-radius:2px; background:linear-gradient(90deg,#1958cc,#3d8eff); }

.desc-box {
    background:var(--surface2); border:1px solid var(--border);
    border-radius:var(--r-sm); padding:1rem 1.1rem;
    font-size:0.86rem; line-height:1.7; color:var(--text);
}
.prec-item {
    display:flex; align-items:flex-start; gap:10px;
    background:var(--surface2); border:1px solid var(--border);
    border-left:3px solid var(--green);
    border-radius:var(--r-sm); padding:0.65rem 1rem;
    margin-bottom:0.4rem; font-size:0.86rem; color:var(--text);
}
.prec-check { color:var(--green); flex-shrink:0; margin-top:1px; }
.sev-box {
    background:var(--surface2); border:1px solid var(--border);
    border-radius:var(--r); padding:1.2rem;
}
.sev-num { font-family:'DM Mono',monospace; font-size:2.4rem; font-weight:500; line-height:1; }
.sev-track { height:8px; background:var(--surface); border-radius:4px; margin:0.85rem 0 0.45rem; overflow:hidden; }
.sev-fill  { height:100%; border-radius:4px; }

.chat-hdr {
    display:flex; align-items:center; gap:12px;
    background:var(--surface2); border:1px solid var(--border);
    border-radius:var(--r); padding:0.9rem 1.1rem; margin-bottom:0.9rem;
}
.chat-dot {
    width:10px; height:10px; border-radius:50%;
    background:var(--green); box-shadow:0 0 8px var(--green);
    animation:pulse 2s infinite; flex-shrink:0;
}
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.35} }
.chat-title { font-weight:600; font-size:0.93rem; color:var(--bright); }
.chat-sub   { font-size:0.73rem; color:var(--muted); margin-top:1px; }

.disclaimer {
    background:rgba(240,180,41,0.06); border:1px solid rgba(240,180,41,0.22);
    border-radius:var(--r-sm); padding:0.65rem 1rem;
    font-size:0.76rem; color:var(--yellow);
    margin-top:1rem; display:flex; align-items:center; gap:8px;
}

/* stacked columns equal height fix */
[data-testid="stHorizontalBlock"] > div { display:flex; flex-direction:column; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════
# HERO
# ══════════════════════════════════════════
st.markdown("""
<div class="hero">
    <p class="mlbl">🩺 Clinical AI · v2.0</p>
    <p class="hero-title">MediScan AI</p>
    <p class="hero-sub">Intelligent symptom analysis powered by machine learning &amp; generative AI</p>
    <div style="margin-top:0.3rem">
        <span class="pill">⚡ Instant Analysis</span>
        <span class="pill">🤖 AI Chat</span>
        <span class="pill">🔒 Not a Medical Diagnosis</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════
# MAIN TWO-COLUMN LAYOUT
# ══════════════════════════════════════════
left_col, right_col = st.columns([1.15, 1], gap="large")

# ─────────────────────────────────────────
# LEFT — Symptom Input + Results
# ─────────────────────────────────────────
with left_col:

    st.markdown('<p class="mlbl">Step 1 — Select your symptoms</p>', unsafe_allow_html=True)

    selected_symptoms = st.multiselect(
        "Search and select all symptoms you are experiencing:",
        all_symptoms,
        placeholder="e.g. headache, fever, fatigue…"
    )

    c1, c2 = st.columns([1, 1])
    with c1:
        analyze = st.button("⟶  Analyze Symptoms", use_container_width=True)
    with c2:
        st.markdown(
            f"<p style='color:var(--muted);font-size:0.8rem;margin-top:0.72rem;'>"
            f"{len(selected_symptoms)} symptom{'s' if len(selected_symptoms)!=1 else ''} selected</p>",
            unsafe_allow_html=True
        )

    if analyze:
        st.session_state.chat_history = []
        st.session_state.prediction   = None

        if len(selected_symptoms) == 0:
            st.warning("Please select at least one symptom.")
        else:
            vec        = [1 if s in selected_symptoms else 0 for s in all_symptoms]
            prediction = model.predict([vec])[0]
            probs      = model.predict_proba([vec])[0]
            top3_idx   = probs.argsort()[-3:][::-1]

            st.session_state.prediction = prediction

            st.markdown("<hr>", unsafe_allow_html=True)
            st.markdown('<p class="mlbl">Step 2 — Results</p>', unsafe_allow_html=True)

            # Primary result card
            st.markdown(f"""
            <div class="result-card">
                <p class="result-lbl">Most Likely Condition</p>
                <p class="result-disease">{prediction}</p>
                <p style="color:var(--muted);font-size:0.78rem;margin:0.35rem 0 0">
                    Based on {len(selected_symptoms)} reported symptom{'s' if len(selected_symptoms)!=1 else ''}
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Top 3
            st.markdown('<p class="mlbl" style="margin-top:0.9rem">Differential Diagnosis</p>', unsafe_allow_html=True)
            for i, idx in enumerate(top3_idx):
                pct   = round(probs[idx] * 100, 1)
                label = model.classes_[idx]
                medal = ['🥇','🥈','🥉'][i]
                st.markdown(f"""
                <div class="prob-row">
                    <div style="display:flex;justify-content:space-between;align-items:center">
                        <span style="font-size:0.87rem;font-weight:500;color:var(--bright)">{medal} {label}</span>
                        <span style="font-family:'DM Mono',monospace;font-size:0.83rem;color:var(--accent)">{pct}%</span>
                    </div>
                    <div class="prob-bar"><div class="prob-fill" style="width:{int(pct)}%"></div></div>
                </div>
                """, unsafe_allow_html=True)

            # Description
            st.markdown('<p class="mlbl" style="margin-top:0.9rem">About This Condition</p>', unsafe_allow_html=True)
            desc = disease_description.get(prediction, "No description available.")
            st.markdown(f'<div class="desc-box">{desc}</div>', unsafe_allow_html=True)

            # Precautions
            st.markdown('<p class="mlbl" style="margin-top:0.9rem">Recommended Precautions</p>', unsafe_allow_html=True)
            for p in disease_precautions.get(prediction, []):
                if p:
                    st.markdown(f"""
                    <div class="prec-item">
                        <span class="prec-check">✓</span><span>{p}</span>
                    </div>
                    """, unsafe_allow_html=True)

            # Severity
            sev = sum(int(symptom_severity.get(s, 0)) for s in selected_symptoms)
            pct_sev = min(sev / 25, 1.0)

            if sev > 15:
                sc, st_txt, msg = "var(--red)",    "High Risk",     "Please consult a doctor immediately."
            elif sev > 8:
                sc, st_txt, msg = "var(--yellow)", "Moderate Risk", "Monitor closely and seek advice."
            else:
                sc, st_txt, msg = "var(--green)",  "Low Risk",      "Stay hydrated and rest well."

            st.markdown('<p class="mlbl" style="margin-top:0.9rem">Severity Score</p>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="sev-box">
                <p class="sev-num" style="color:{sc}">{sev}</p>
                <p style="font-size:0.73rem;color:var(--muted);margin:2px 0 0">Score out of 25</p>
                <div class="sev-track">
                    <div class="sev-fill" style="width:{int(pct_sev*100)}%;background:{sc}"></div>
                </div>
                <p style="font-weight:600;color:{sc};font-size:0.86rem;margin:0">{st_txt}</p>
                <p style="color:var(--muted);font-size:0.76rem;margin:3px 0 0">{msg}</p>
            </div>
            <div class="disclaimer">
                ⚠ &nbsp;For informational use only. Always consult a qualified healthcare professional.
            </div>
            """, unsafe_allow_html=True)

# ─────────────────────────────────────────
# RIGHT — AI Chatbot (always visible)
# ─────────────────────────────────────────
with right_col:

    st.markdown('<p class="mlbl">Step 3 — AI Health Assistant</p>', unsafe_allow_html=True)

    st.markdown("""
    <div class="chat-hdr">
        <div class="chat-dot"></div>
        <div>
            <p class="chat-title">MediScan Chat</p>
            <p class="chat-sub">Ask follow-up questions about your symptoms or results</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Init state
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "prediction" not in st.session_state:
        st.session_state.prediction = None

    # Scrollable message area
    chat_box = st.container(height=480)
    with chat_box:
        if not st.session_state.chat_history:
            st.markdown("""
            <div style="text-align:center;padding:3.5rem 1rem;color:var(--muted)">
                <p style="font-size:2rem;margin-bottom:0.6rem">💬</p>
                <p style="font-size:0.84rem;line-height:1.6">
                    Run an analysis on the left,<br>then ask me anything about your condition.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            for chat in st.session_state.chat_history:
                with st.chat_message(chat["role"]):
                    st.markdown(chat["content"])

    # Chat input
    user_input = st.chat_input("Ask about symptoms, treatments, or your results…")

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        pred_ctx = (
            f"The patient's predicted condition is: {st.session_state.prediction}. "
            if st.session_state.prediction else ""
        )
        conversation = "\n".join(
            f"{'User' if c['role']=='user' else 'Assistant'}: {c['content']}"
            for c in st.session_state.chat_history
        )

        prompt = f"""You are MediScan AI, a professional and empathetic medical assistant.

{pred_ctx}

Guidelines:
- Give clear, safe, and easy-to-understand advice.
- Never prescribe specific medications or dosages.
- Always recommend consulting a licensed doctor for serious concerns.
- Be concise yet thorough; warm and professional in tone.

{conversation}
Assistant:"""

        with chat_box:
            with st.chat_message("user"):
                st.markdown(user_input)
            with st.chat_message("assistant"):
                with st.spinner("Thinking…"):
                    try:
                        response = model_gemini.generate_content(prompt)
                        ai_reply = response.text
                    except Exception as e:
                        ai_reply = f"⚠ Error: {str(e)}"
                    st.markdown(ai_reply)

        st.session_state.chat_history.append({"role": "assistant", "content": ai_reply})
        st.rerun()
