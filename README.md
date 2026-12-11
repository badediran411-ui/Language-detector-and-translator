 Language Detector & Translator

A Streamlit app that detects the language of any text input and translates it into English, built using pretrained Hugging Face translation models.

Supported Languages

- French
- Spanish
- German
- Italian
- Portuguese
- English (passthrough, no translation needed)
- Other languages fall back to a multilingual translation model

How It Works

1. User enters text in any supported language
2. langdetect identifies the language
3. The matching pretrained MarianMT translation model (Helsinki-NLP) translates the text to English
4. Both the detected language and translation are displayed

Tech Stack

- Streamlit (interface)
- langdetect (language identification)
- Hugging Face Transformers + MarianMT (translation models)
- PyTorch (model backend)

Requirements

- streamlit
- langdetect
- transformers
- torch
- sentencepiece

Usage

Run: streamlit run app.py

Enter text in the input box and click "Translate" to see the detected language and English translation.

Known Limitations

- Language detection accuracy decreases with very short text (1-2 words); longer sentences give more reliable results
- Currently optimized for French, Spanish, German, Italian, and Portuguese; other languages use a general multilingual fallback model with potentially lower translation quality
