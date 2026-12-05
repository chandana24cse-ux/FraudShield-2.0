# 🛡️ Pause & Verify — AI Fraud, Call & QR Scam Shield

Built solo in 3 hours at **PromptWars x Quad Bengaluru** (Hack2Skill x Google for Developers x Quad AI).

## 🚨 The Problem
Scams in India target elderly parents and everyday smartphone users at **The Approach** and **The Hook**—using fake CBI/police "Digital Arrest" calls, malicious UPI QR codes disguised as cashback rewards, and urgent bank KYC SMS links to induce panic before victims can think.

## 💡 The Solution
**Pause & Verify** is a high-contrast, large-font AI safety shield built for non-tech-savvy users under pressure:
- **🎙️ Voice & Digital Arrest Shield:** Transcribes suspicious call recordings using Groq Whisper (`whisper-large-v3-turbo`) and spots police/CBI impersonation and coercion tactics.
- **📱 Hidden QR & UPI Trap Decoder:** Uses OpenCV (`QRCodeDetector`) to extract hidden `upi://pay` strings from QR images and warns users that scanning a QR code *always deducts* money rather than crediting rewards.
- **📲 Family Guardian Circuit Breaker:** Automatically flags high-risk scams (`Risk Score >= 70`) in plain English (with optional Kannada, Hindi, Tamil, and Telugu support) and triggers a family alert before money or OTPs are shared.

## 🛠️ Tech Stack
- **Frontend:** Python, Streamlit (Accessible High-Contrast UI)
- **Computer Vision:** OpenCV & NumPy
- **AI & Speech Engine:** Groq API (`whisper-large-v3-turbo` + Llama 70B structured JSON risk scoring)
