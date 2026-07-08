# 🌍 Language Translation Tool

A simple, browser-based text translator built with **Streamlit**. Enter text, pick a source and target language, and get an instant translation you can copy, download, or listen to as spoken audio.

## Features

- **Translate between 100+ languages** using Google Translate (via `deep-translator`)
- **Text-to-speech playback** of the translated text (via `gTTS`)
- **Download translations** as a `.txt` file
- Clean, minimal single-page interface — no setup beyond installing dependencies

## How it works

1. You type or paste text into the input box.
2. You choose a source language and a target language from dropdowns (auto-populated from Google Translate's supported language list).
3. Clicking **Translate** sends the text to Google Translate through the `deep-translator` library and displays the result.
4. The translated text is also converted to speech with `gTTS` (Google Text-to-Speech) and played back as an audio clip directly in the browser.
5. A download button lets you save the translated text to your computer.

## Tech stack

| Component | Library |
|---|---|
| Web interface | [Streamlit](https://streamlit.io/) |
| Translation | [deep-translator](https://github.com/nidhaloff/deep-translator) (Google Translate backend) |
| Text-to-speech | [gTTS](https://github.com/pndurang/gTTS) (Google Text-to-Speech) |

## Requirements

- Python 3.8+
- An internet connection (both translation and text-to-speech call out to Google's services — this tool does not work fully offline)

## Installation

```bash
# 1. Clone or download this project, then move into its folder
cd language-translator

# 2. (Recommended) create a virtual environment
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Running the app

```bash
streamlit run app.py
```

Streamlit will print a local URL (typically `http://localhost:8501`) — open it in your browser to use the app.

## Usage

1. Enter the text you want translated in the text box.
2. Select the **source language** (the language your text is written in).
3. Select the **target language** (the language you want it translated into).
4. Click **Translate**.
5. View the translated text, click **⬇ Download Translation** to save it as a `.txt` file, or press play on the audio player to hear it spoken aloud.

## Project structure

```
language-translator/
├── app.py              # Streamlit application (UI + translation + text-to-speech logic)
├── requirements.txt     # Python dependencies
└── README.md
```

## Notes and limitations

- **Requires internet access.** Both `deep-translator` (Google Translate) and `gTTS` (Google Text-to-Speech) call external Google services — the app will show a translation error if there's no network connection.
- **Long text and rate limits.** Very long input, or heavy repeated use, may occasionally hit Google's unofficial rate limits, since `deep-translator`'s Google backend is not an official paid API. If you see repeated failures, wait a bit before retrying.
- **Generated audio file.** Each translation overwrites a local `voice.mp3` file in the project folder before playing it back — this is temporary working data, not something you need to manage manually.
- The `pyperclip` package is listed in `requirements.txt` but isn't currently used in `app.py`; it can be removed unless you plan to add a "copy to clipboard" feature.

## Possible future improvements

- Add a "🔊 auto-detect source language" option instead of requiring manual selection
- Add a copy-to-clipboard button (using the already-listed `pyperclip`)
- Support translating uploaded documents (`.txt`, `.docx`, `.pdf`) instead of just pasted text
- Cache recent translations to reduce repeated calls for the same text
- Add adjustable text-to-speech speed/voice options
