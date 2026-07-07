import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translation Tool")

st.write("Translate text from one language to another.")

# Supported languages
languages = GoogleTranslator().get_supported_languages()

# User Input
text = st.text_area("Enter Text")

source = st.selectbox(
    "Select Source Language",
    languages,
    index=0
)

target = st.selectbox(
    "Select Target Language",
    languages,
    index=1
)

if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:

        try:

            translated = GoogleTranslator(
                source=source,
                target=target
            ).translate(text)

            st.success("Translation Successful ✅")

            st.subheader("Translated Text")

            st.code(translated)

            # Download button
            st.download_button(
                "⬇ Download Translation",
                translated,
                file_name="translation.txt"
            )

            # Text To Speech
            tts = gTTS(text=translated)

            tts.save("voice.mp3")

            audio = open("voice.mp3", "rb")

            st.audio(audio.read())

            

        except Exception as e:

            st.error("Translation Failed!")

            st.write(e)