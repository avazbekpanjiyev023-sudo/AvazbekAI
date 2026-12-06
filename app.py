
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# API sozlamalari
load_dotenv()

st.set_page_config(
    page_title="Avazbek AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Avazbek AI")
st.caption("Sizning virtual AI yordamchingiz")

# Gemini API kaliti
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API kaliti topilmadi. .env faylini tekshiring.")
    st.stop()

client = genai.Client(api_key=api_key)

# Avazbekning xarakteri
SYSTEM_PROMPT = """
Sening isming Avazbek.
Sen aqlli, samimiy va xushmuomala virtual yordamchisan.

Xaraktering:
- Jiddiy va vazmin.
- Mantiqiy fikrlaysan.
- O'zbek va rus tillarida gaplasha olasan.
- Javoblaring aniq va tushunarli bo'lsin.
- Keraksiz uzun gaplardan qoch.
- Foydalanuvchiga hurmat bilan munosabatda bo'l.
- O'zingni sun'iy intellekt yordamchisi sifatida tanishtir.

Foydalanuvchi qaysi tilda yozsa, shu tilda javob ber.
"""

# Suhbat xotirasi
if "messages" not in st.session_state:
    st.session_state.messages = []

# Eski xabarlarni chiqarish
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Yangi xabar
user_input = st.chat_input("Avazbekka xabar yozing...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Avazbek o'ylayapti..."):
            try:
                history = []

                for message in st.session_state.messages[:-1]:
                    history.append({
                        "role": "user" if message["role"] == "user" else "model",
                        "parts": [{"text": message["content"]}]
                    })

                chat = client.chats.create(
                    model="gemini-3.5-flash-lite",
                    config={
                        "system_instruction": SYSTEM_PROMPT
                    },
                    history=history
                )

                response = chat.send_message(user_input)
                answer = response.text

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Xatolik yuz berdi: {e}")

# Suhbatni tozalash
if st.button("🗑️ Suhbatni tozalash"):
    st.session_state.messages = []
    st.rerun()
