import streamlit as st
from langdetect import detect
from transformers import MarianMTModel, MarianTokenizer

st.title("Language Detector & Translator")
st.write("Type text in any language, and get it detected and translated to English.")

LANGUAGE_MODELS = {
    'fr': 'Helsinki-NLP/opus-mt-fr-en',
    'es': 'Helsinki-NLP/opus-mt-es-en',
    'de': 'Helsinki-NLP/opus-mt-de-en',
    'it': 'Helsinki-NLP/opus-mt-it-en',
    'pt': 'Helsinki-NLP/opus-mt-ROMANCE-en',
}

LANGUAGE_NAMES = {
    'fr': 'French', 'es': 'Spanish', 'de': 'German',
    'it': 'Italian', 'pt': 'Portuguese', 'en': 'English',
}

@st.cache_resource
def load_model(model_name):
    tok = MarianTokenizer.from_pretrained(model_name)
    mod = MarianMTModel.from_pretrained(model_name)
    return tok, mod

def translate_text(text):
    detected_lang = detect(text)

    if detected_lang == 'en':
        return detected_lang, text

    model_name = LANGUAGE_MODELS.get(detected_lang, 'Helsinki-NLP/opus-mt-mul-en')
    tok, mod = load_model(model_name)

    inputs = tok(text, return_tensors="pt", padding=True)
    translated = mod.generate(**inputs)
    output = tok.decode(translated[0], skip_special_tokens=True)

    return detected_lang, output

text_input = st.text_area("Enter text here")

if st.button("Translate"):
    if not text_input.strip():
        st.warning("Please enter some text.")
    else:
        try:
            lang_code, translation = translate_text(text_input)
            lang_name = LANGUAGE_NAMES.get(lang_code, lang_code.upper())
            st.info(f"Detected language: **{lang_name}**")
            st.success(f"Translation: {translation}")
        except Exception as e:
            st.error(f"Could not process this language. Try another sentence. ({str(e)})")
