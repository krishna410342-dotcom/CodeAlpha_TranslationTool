import streamlit as st
from deep_translator import MyMemoryTranslator
from gtts import gTTS
import io

st.set_page_config(page_title="CodeAlpha Translator", page_icon="🌐")
st.title("CodeAlpha - Language Translation Tool")
st.write("Type text below, select languages, and click Translate.")

# MyMemory needs full codes like en-GB, ta-IN
languages = {
    "English": "en-GB", "Tamil": "ta-IN", "Hindi": "hi-IN",
    "Telugu": "te-IN", "Malayalam": "ml-IN", "Kannada": "kn-IN",
    "French": "fr-FR", "Spanish": "es-ES", "German": "de-DE",
    "Japanese": "ja-JP", "Korean": "ko-KR", "Chinese": "zh-CN",
    "Arabic": "ar-SA", "Russian": "ru-RU"
}

# gTTS needs short codes like en, ta
tts_map = {
    "en-GB": "en", "ta-IN": "ta", "hi-IN": "hi",
    "te-IN": "te", "ml-IN": "ml", "kn-IN": "kn",
    "fr-FR": "fr", "es-ES": "es", "de-DE": "de",
    "ja-JP": "ja", "ko-KR": "ko", "zh-CN": "zh-CN",
    "ar-SA": "ar", "ru-RU": "ru"
}

col1, col2 = st.columns(2)
with col1:
    from_lang = st.selectbox("From Language", list(languages.keys()), index=0)
with col2:
    to_lang = st.selectbox("To Language", list(languages.keys()), index=1)

input_text = st.text_area("Enter text to translate:", height=120)

if st.button("Translate"):
    if input_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        try:
            translated = MyMemoryTranslator(
                source=languages[from_lang],
                target=languages[to_lang]
            ).translate(input_text)
            st.subheader("Translated Text:")
            st.success(translated)
            st.code(translated)
            st.subheader("Listen:")
            tts_lang = tts_map[languages[to_lang]]
            tts = gTTS(text=translated, lang=tts_lang)
            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)
            st.audio(audio_buffer.getvalue(), format="audio/mp3")
        except Exception as e:
            st.error(f"Error: {e}")

st.markdown("---")
st.caption("Built for CodeAlpha AI Internship - Task 1")