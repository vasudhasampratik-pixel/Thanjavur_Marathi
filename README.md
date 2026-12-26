# Thanjavur Marathi

An interactive web app for preserving and learning **Thanjavur Marathi**, a distinct Marathi dialect spoken in Thanjavur, Tamil Nadu.

The app helps people translate English into Thanjavur Marathi, listen to and contribute spoken translations, explore family relationships, and discover traditional recipes and wedding customs.

## What it offers

- English-to-Thanjavur Marathi translation in Devanagari and romanized text
- Browser speech input and community recordings
- Community-submitted, reviewed translations
- Family relationship and kinship explorer
- Emotion and expression vocabulary
- Traditional Thanjavur Marathi cookbook
- Interactive wedding ritual guide
- Contributor and reviewer workflows

## AI and translation

- **IndicTrans2** provides neural English-to-Marathi translation through a FastAPI backend hosted on Google Cloud Run.
- **AI4Bharat IndicTrans toolkit** handles preprocessing and postprocessing for the `eng_Latn` to `mar_Deva` model pipeline.
- **A dialect glossary** corrects standard Marathi model output with Thanjavur Marathi terms when relevant.
- **Verified community translations** are checked before neural translation, giving contributors and reviewers a direct role in improving results.
- The app also uses browser speech recognition for voice input.

Translation requests are authenticated with Firebase and use a daily usage quota.

## Technology

| Area | Technology |
|---|---|
| Frontend | React 18, TypeScript, Vite, Tailwind CSS |
| Backend | Python, FastAPI |
| AI model | IndicTrans2 200M, PyTorch, Hugging Face Transformers |
| Authentication and data | Firebase Authentication and Cloud Firestore |
| Speech | Web Speech API and MediaRecorder |
| Deployment | GitHub Pages and Google Cloud Run |

## Local development

```bash
npm install
cp .env.example .env.local
npm run dev
```

Fill in the Firebase values in `.env.local`. Set `VITE_TRANSLATION_API_URL` to the FastAPI service URL to enable neural translation.

To run the backend:

```bash
python -m pip install -r backend/requirements.txt
python -m pytest backend/tests -q
uvicorn backend.app.main:app --reload
```

## Project purpose

Thanjavur Marathi is a lesser-known dialect with distinctive words, expressions, kinship terms, and traditions. This project combines community knowledge, cultural documentation, and AI-assisted translation to make the language more accessible and support its preservation.

## Credits

Language and cultural material is sourced with gratitude from community writers and documented collections, including the Tanjore Marathis and Tanjore Marathi Recipes resources.
