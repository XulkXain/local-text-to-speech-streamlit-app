# User Guide: Local Text-to-Speech Streamlit App

This app lets learners type text in any language, choose a local voice, and hear it spoken aloud using the voices available on their computer.

## What this app does

- Accepts free-form text input
- Supports multilingual text input
- Lets the user select a voice from the installed system voices
- Plays the generated audio directly inside the app

## Requirements

- Python 3.10 or newer
- A computer with at least one speech voice installed

## Install dependencies

On Windows:

```powershell
cd path\to\project
python -m pip install -r requirements.txt
```

On macOS/Linux:

```bash
cd /path/to/project
python3 -m pip install -r requirements.txt
```

## Run the app

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## How to use it

1. Open the app in your browser.
2. Type some text in any language.
3. Choose a voice from the dropdown.
4. Click "Speak".
5. Listen to the audio playback or download it.

## Notes for learners

- The app uses local system voices, so it does not require a paid cloud API.
- The available voice list depends on the operating system and installed speech packages.
- If no voice is available, the app may fall back to the default speech engine.
