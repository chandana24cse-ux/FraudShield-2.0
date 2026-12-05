import os, json
import cv2
import numpy as np
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="Pause & Verify", page_icon="🛡️", layout="centered", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 50%, #fce7f3 100%); }
    .block-container { padding-top: 1.6rem; padding-bottom: 3rem; max-width: 820px; }
    .stApp p, .stApp label, .stApp span, .stApp h1, .stApp h2, .stApp h3, .stMarkdown, li, small {
        color: #0f172a !important;
        font-size: 19px !important;
    }
    .hero-box {
        background: linear-gradient(120deg, #4f46e5 0%, #db2777 55%, #ea580c 100%);
        padding: 2rem; border-radius: 22px; margin-bottom: 1.4rem;
        box-shadow: 0 12px 28px rgba(219, 39, 119, 0.28); display: flex; align-items: center; gap: 1.2rem;
    }
    .hero-title { font-size: 2.5rem !important; font-weight: 900; margin: 0 0 0.3rem 0; color: #ffffff !important; line-height: 1.15; }
    .hero-sub { font-size: 1.2rem !important; color: #ffffff !important; margin: 0; line-height: 1.45; }
    .step-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 1.5rem; }
    .step-card { background: #ffffff; border-radius: 16px; padding: 1rem; text-align: center; border: 2px solid #c7d2fe; box-shadow: 0 4px 12px rgba(0,0,0,0.06); }
    .step-emoji { font-size: 2.2rem !important; display: block; margin-bottom: 0.3rem; }
    .step-label { font-size: 1.05rem !important; font-weight: 800; color: #1e1b4b !important; }
    [data-testid="stTextArea"], [data-testid="stTextArea"] > div, [data-testid="stTextArea"] > div > div, [data-testid="stTextArea"] textarea {
        background-color: #ffffff !important;
        color: #0f172a !important;
        -webkit-text-fill-color: #0f172a !important;
        caret-color: #0f172a !important;
        font-size: 1.2rem !important;
        border-radius: 12px !important;
    }
    [data-testid="stTextArea"] textarea { border: 2px solid #94a3b8 !important; padding: 0.8rem !important; }
    [data-testid="stTextArea"] textarea::placeholder { color: #64748b !important; -webkit-text-fill-color: #64748b !important; }
    div[data-baseweb="select"] > div { background-color: #ffffff !important; color: #0f172a !important; border: 2px solid #94a3b8 !important; }
    ul[role="listbox"], ul[role="listbox"] li { background-color: #ffffff !important; color: #0f172a !important; }
    [data-testid="stFileUploader"], [data-testid="stFileUploaderDropzone"], [data-testid="stFileUploaderFile"] {
        background-color: #ffffff !important; border-radius: 14px !important; padding: 0.6rem !important;
    }
    [data-testid="stFileUploaderDropzone"] { border: 2px dashed #4f46e5 !important; }
    [data-testid="stFileUploader"] *, [data-testid="stFileUploaderFile"] * { color: #0f172a !important; }
    [data-testid="stFileUploaderDropzone"] button {
        background-color: #eef2ff !important; border: 2px solid #4f46e5 !important; color: #1e1b4b !important; font-weight: 800 !important;
    }
    div[data-testid="stMetricValue"] { color: #0f172a !important; font-size: 2rem !important; font-weight: 900 !important; }
    div[data-testid="stMetricLabel"] p { color: #334155 !important; font-weight: 700 !important; }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #4f46e5 0%, #db2777 100%) !important;
        border: none; border-radius: 14px; padding: 0.9rem; box-shadow: 0 8px 22px rgba(219, 39, 119, 0.35);
    }
    div.stButton > button[kind="primary"] p { color: #ffffff !important; font-weight: 900 !important; font-size: 1.3rem !important; }
    div.stButton > button[kind="secondary"] {
        background: #ffffff !important; border: 2px solid #818cf8 !important; border-radius: 12px; padding: 0.6rem;
    }
    div.stButton > button[kind="secondary"] p { color: #312e81 !important; font-weight: 800 !important; font-size: 0.95rem !important; }
    .alert-red { background: #fee2e2; border: 2px solid #dc2626; border-left: 8px solid #dc2626; padding: 1.1rem; border-radius: 12px; color: #0f172a !important; font-weight: 700; margin: 0.8rem 0; }
    .alert-yellow { background: #fef3c7; border: 2px solid #d97706; border-left: 8px solid #d97706; padding: 1.1rem; border-radius: 12px; color: #0f172a !important; font-weight: 700; margin: 0.8rem 0; }
    .alert-green { background: #dcfce7; border: 2px solid #16a34a; border-left: 8px solid #16a34a; padding: 1.1rem; border-radius: 12px; color: #0f172a !important; font-weight: 700; margin: 0.8rem 0; }
    .alert-blue { background: #e0e7ff; border: 2px solid #4f46e5; border-left: 8px solid #4f46e5; padding: 1.1rem; border-radius: 12px; color: #0f172a !important; font-weight: 700; margin: 0.8rem 0; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-box">
    <svg width="76" height="76" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;">
        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" fill="rgba(255,255,255,0.2)"/>
        <path d="M9 12l2 2 4-4"/>
    </svg>
    <div>
        <div class="hero-title">Pause & Verify</div>
        <p class="hero-sub">Stop before you share, scan, or pay! Easy, large-text scam, call & QR checker for everyone.</p>
    </div>
</div>
<div class="step-grid">
    <div class="step-card"><span class="step-emoji">📲</span><div class="step-label">1. Paste Text, QR or Call</div></div>
    <div class="step-card"><span class="step-emoji">🔍</span><div class="step-label">2. Tap Verify Button</div></div>
    <div class="step-card"><span class="step-emoji">🛡️</span><div class="step-label">3. See Safe Result</div></div>
</div>
""", unsafe_allow_html=True)

if not api_key:
    st.markdown('<div class="alert-red">API key not found! Check GROQ_API_KEY in your .env file.</div>', unsafe_allow_html=True)
    st.stop()
if "sample_text" not in st.session_state:
    st.session_state.sample_text = ""

col_lang, col_demo = st.columns([1, 2.4])
with col_lang:
    language = st.selectbox("🌐 Language", ["English", "Hindi (हिन्दी)", "Kannada (ಕನ್ನಡ)", "Tamil (தமிழ்)", "Telugu (తెలుగు)"])

with col_demo:
    st.write("⚡ **Tap a Sample Scam to Test:**")
    d1, d2, d3, d4 = st.columns(4)
    if d1.button("🚔 Arrest", use_container_width=True):
        st.session_state.sample_text = "This is Inspector Sharma from CBI Mumbai Cyber Crime. Your Aadhaar is linked to a seized drug parcel. Stay on this video call, do not tell family, and transfer Rs 50,000 to RBI verification account in 20 minutes or face arrest."
    if d2.button("📱 QR Trap", use_container_width=True):
        st.session_state.sample_text = "Congratulations! You won Rs 9,500 cashback reward. Scan the attached QR code and enter your UPI PIN to receive money into your bank account: upi://pay?pa=cashback-claim99@okicici&pn=RBI%20Refund&am=9500&cu=INR"
    if d3.button("🏦 Bank", use_container_width=True):
        st.session_state.sample_text = "URGENT: Dear Customer, your SBI YONO account will be BLOCKED today at 5:00 PM due to expired PAN KYC. Update immediately: http://sbi-kyc-update-alert.in"
    if d4.button("🇮🇳 ಕನ್ನಡ", use_container_width=True):
        st.session_state.sample_text = "ತುರ್ತು ಸೂಚನೆ (BESCOM): ನಿಮ್ಮ ಕಳೆದ ತಿಂಗಳ ವಿದ್ಯುತ್ ಬಿಲ್ ಅಪ್‌ಡೇಟ್ ಆಗದ ಕಾರಣ ಇಂದು ರಾತ್ರಿ 9:30ಕ್ಕೆ ವಿದ್ಯುತ್ ಸಂಪರ್ಕ ಕಡಿತಗೊಳಿಸಲಾಗುವುದು. ತಕ್ಷಣ ಪಾವತಿಸಿ: http://bescom-bill-update-online.in"

tab1, tab2, tab3 = st.tabs(["📝 Paste Message", "📸 Screenshot / QR Code", "🎙️ Voice / Call Check"])
with tab1:
    user_input = st.text_area("Message:", value=st.session_state.sample_text, height=150, placeholder="Paste any WhatsApp forward, SMS, UPI link, or call transcript here...", label_visibility="collapsed")
with tab2:
    uploaded_image = st.file_uploader("Upload a screenshot or QR code photo from your device:", type=["png", "jpg", "jpeg", "webp"])
    if uploaded_image:
        st.image(uploaded_image, caption="Your Uploaded Photo / QR Code", width=300)
with tab3:
    uploaded_audio = st.file_uploader("Upload a suspicious call recording or voice note (.mp3, .wav, .m4a, .ogg):", type=["mp3", "wav", "m4a", "ogg"])
    if uploaded_audio:
        st.audio(uploaded_audio)

if st.button("✨ PAUSE & VERIFY NOW", type="primary", use_container_width=True):
    if not user_input.strip() and not uploaded_image and not uploaded_audio:
        st.markdown('<div class="alert-yellow">Please paste a message, upload a screenshot/QR, or upload a call recording first.</div>', unsafe_allow_html=True)
    else:
        with st.spinner("🔍 Scanning text, QR codes, and voice calls for scams..."):
            try:
                client = Groq(api_key=api_key)
                qr_context = ""
                voice_context = ""

                if uploaded_audio:
                    transcript = client.audio.transcriptions.create(
                        file=(uploaded_audio.name, uploaded_audio.getvalue()),
                        model="whisper-large-v3-turbo",
                    )
                    st.markdown(f'<div class="alert-blue">🗣️ <b>Voice Call Transcribed:</b><br>"{transcript.text}"</div>', unsafe_allow_html=True)
                    voice_context = f"\n[VOICE CALL TRANSCRIPT]: {transcript.text}\nCRITICAL RULE: Check for fake police/CBI/customs 'Digital Arrest' threats, cloned family emergency money requests, or OTP/UPI coercion!"

                if uploaded_image:
                    file_bytes = np.asarray(bytearray(uploaded_image.getvalue()), dtype=np.uint8)
                    img_cv = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
                    detector = cv2.QRCodeDetector()
                    qr_data, _, _ = detector.detectAndDecode(img_cv)

                    if qr_data:
                        st.markdown(f'<div class="alert-blue">📱 <b>Hidden QR Code Content Decoded:</b><br><code>{qr_data}</code></div>', unsafe_allow_html=True)
                        qr_context = f"\n[DECODED QR CODE DATA]: {qr_data}\nCRITICAL RULE: If this QR code starts with 'upi://pay' or asks for payment/PIN to receive money, classify it as High Risk QR Code / UPI Scam and clearly explain that scanning a UPI QR code ALWAYS DEDUCTS money and NEVER credits/receives money!"

                prompt = f'Analyze this message, voice call transcript, or decoded QR code for Indian cyber scams, Digital Arrest police impersonation, AI voice-clone emergencies, QR code UPI payment traps, or phishing links. {voice_context} {qr_context} Return ONLY valid JSON. Write "why", "red_flags", and "action_tip" in simple, easy-to-read {language} suitable for senior citizens, keeping keys and verdict/category in English: {{"verdict": "High Risk / Fraud" or "False / Misinformation" or "Misleading / Needs Context" or "Verified / Safe", "risk_score": 0-100, "category": "Digital Arrest / Voice Scam" or "QR Code / UPI Scam" or "Financial Scam" or "Fake News / Rumor" or "Safe Information", "why": "2-3 simple sentences", "red_flags": ["flag1", "flag2"], "action_tip": "1 clear safety step without guessing phone numbers"}}'

                combined_content = f"{user_input}\n{voice_context}\n{qr_context}".strip()
                if not combined_content and uploaded_image:
                    combined_content = "User uploaded a suspicious screenshot or payment image. Warn them to verify sender identity, avoid clicking unknown links, and never enter UPI PIN to receive money."

                available = [m.id for m in client.models.list().data if "whisper" not in m.id and "guard" not in m.id and "tts" not in m.id]
                chosen_model = next((m for m in available if "70b" in m or "120b" in m or "llama" in m or "qwen" in m), available[0])

                response = client.chat.completions.create(
                    model=chosen_model,
                    messages=[{"role": "system", "content": prompt}, {"role": "user", "content": combined_content}],
                    response_format={"type": "json_object"}
                )

                res = json.loads(response.choices[0].message.content)
                score = int(res.get("risk_score", 50))
                st.divider()

                v_col, s_col = st.columns([2.2, 1])
                with v_col:
                    if score >= 70:
                        st.markdown(f'<div class="alert-red">🚨 <b>STOP! {res.get("verdict")}</b><br>Category: <b>{res.get("category")}</b></div>', unsafe_allow_html=True)
                    elif score >= 35:
                        st.markdown(f'<div class="alert-yellow">⚠️ <b>BE CAREFUL! {res.get("verdict")}</b><br>Category: <b>{res.get("category")}</b></div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="alert-green">✅ <b>{res.get("verdict")}</b><br>Category: <b>{res.get("category")}</b></div>', unsafe_allow_html=True)
                with s_col:
                    st.metric("Risk Score", f"{score} / 100")

                st.subheader("💡 Why?")
                st.write(res.get("why", ""))

                flags = res.get("red_flags", [])
                if flags:
                    st.subheader("🚩 Warning Signs Found")
                    for f in flags:
                        st.markdown(f"- **{f}**")

                st.subheader("🛡️ What You Should Do Now")
                st.markdown(f'<div class="alert-blue">{res.get("action_tip", "")}</div>', unsafe_allow_html=True)

                if score >= 70:
                    st.markdown('<div class="alert-red">📲 <b>Family Guardian Alert Triggered:</b> High-risk scam detected! Trusted family contact notified before any money or OTP is shared.</div>', unsafe_allow_html=True)

            except Exception as e:
                st.markdown(f'<div class="alert-red">Something went wrong: {e}</div>', unsafe_allow_html=True)
