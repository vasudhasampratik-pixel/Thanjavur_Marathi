# IndicXlit Romanization Implementation

## Goal

Add Marathi Romanized text beneath or beside the existing Devanagari translation.

IndicXlit should provide Romanized text only. It should not translate text or replace the IndicTrans2 translation pipeline.

Recommended pipeline:

```text
English prompt
    -> IndicTrans2
    -> Marathi Devanagari
    -> glossary correction
    -> IndicXlit Romanization
    -> Devanagari and Romanized response
```

Example:

```text
Devanagari: मिरसिंघा खूप तिखट होती.
Romanized:  mirsingha khoop tikhhat hoti.
```

## Why IndicXlit

IndicTrans2 performs translation. It does not provide direct Romanized output from the `mar_Deva` target configuration.

The AI4Bharat [IndicXlit](https://github.com/AI4Bharat/IndicXlit) model supports:

- Marathi transliteration
- Devanagari-to-Roman conversion
- Roman-to-Devanagari conversion
- A separate implementation from IndicTrans2
- A public Python package

Official references:

- [IndicXlit repository](https://github.com/AI4Bharat/IndicXlit)
- [IndicXlit PyPI package](https://pypi.org/project/ai4bharat-transliteration/)
- [IndicXlit native-to-Roman demo](https://xlit.ai4bharat.org/converter)

IndicXlit is designed primarily for words. Romanizing a full sentence is less reliable, so word-level transliteration and glossary precedence should be used.

## 1. Choose the integration location

Keep IndicXlit in the Python backend instead of the browser.

This avoids:

- Downloading a machine-learning model in the frontend
- Exposing unnecessary runtime dependencies to the browser
- Changing the existing frontend API contract unnecessarily
- Running separate CORS and package configurations in the React app

IndicXlit can be included in the existing translation container or deployed as a separate service.

For the first implementation, include it in the existing backend.

## 2. Add the Python dependency

Add the package to `backend/requirements.txt`:

```text
ai4bharat-transliteration==1.1.3
```

IndicXlit may install additional dependencies including Fairseq. Test compatibility with Python 3.11 before changing the production image.

## 3. Create a Romanization module

Create `backend/app/romanizer.py`:

```python
from ai4bharat.transliteration import XlitEngine


class MarathiRomanizer:
    def __init__(self) -> None:
        self.engine = XlitEngine(
            "mr",
            beam_width=4,
            rescore=False,
        )
        self.engine.src_script_type = "indic"

    def romanize(self, text: str) -> str:
        return self.engine.translit_sentence(text, lang_code="mr")
```

Because IndicXlit is designed primarily for words, split the text into words and transliterate each word:

```python
words = text.split()
romanized_words = [
    self.engine.translit_word(word, lang_code="mr", topk=1)
    for word in words
]
```

Punctuation and compound words may require cleanup.

## 4. Prefer glossary Romanized values

Before calling IndicXlit for a word, search `backend/glossary.json`.

Example:

```json
{
  "english": "necklace",
  "tm_romanized": "maall",
  "tm_devanagari": "माळ"
}
```

Use this priority:

1. Match an exact Devanagari glossary word.
2. Use `tm_romanized`.
3. Otherwise use IndicXlit.
4. If romanization fails, preserve the Devanagari word.

This is important because IndicXlit may choose standard Marathi spelling instead of a Thanjavur Marathi word.

## 5. Update the translation response

Modify `backend/app/main.py` to preserve the existing Devanagari translation and add Romanized text:

```python
translation = translation_model.translate(text)
glossary_result = app.state.glossary.apply(text, translation)
romanized = app.state.romanizer.romanize(glossary_result.translation)

return {
    "translation": glossary_result.translation,
    "romanizedText": romanized,
    "modelVersion": "indic_tdm" if glossary_result.applied else config.model_version,
    "modelTag": "indic_tdm" if glossary_result.applied else config.model_version,
}
```

Do not replace `translation`.

Keep the response fields separate:

- `translation`: final Devanagari text
- `romanizedText`: IndicXlit or glossary-generated Romanized text
- `modelTag`: existing glossary/model provenance
- `usage`: existing daily quota information

## 6. Update the frontend API contract

Add `romanizedText` to `TranslationApiResponse` in `src/hooks/useTranslationOrchestrator.ts`:

```typescript
interface TranslationApiResponse {
  translation: string;
  romanizedText?: string;
  modelVersion: string;
  modelTag?: string;
  usage: TranslationOutcome['quota'];
}
```

Then map the response to the existing `TranslationOutcome` shape:

```typescript
romanisedText: payload.romanizedText || '',
devanagariText: payload.translation,
```

The frontend type already calls this field `romanisedText` in British spelling, while the backend can use `romanizedText`.

## 7. Display Romanized text in the UI

Modify `src/components/TranslatorBox.tsx`:

```tsx
<p className="devanagari mt-3 text-5xl font-bold text-saffron-600">
  {outcome.devanagariText || '—'}
</p>

<p className="mt-2 text-xl font-semibold text-peacock-700">
  {outcome.romanisedText || '—'}
</p>
```

Example:

```text
मिरसिंघा खूप तिखट होती.
mirsingha khoop tikhat hoti.
```

For existing exact community and dictionary matches, continue returning their existing Romanized fields if available.

## 8. Add tests

Create tests for:

- Basic Marathi word Romanization
- Marathi sentence Romanization
- Exact glossary Devanagari override
- Exact glossary Romanized output
- Romanization failure fallback
- Empty text
- Punctuation preservation
- Inflected words
- Mixed Devanagari and Latin text

Run the backend tests:

```powershell
cd backend
py -m pytest tests/test_api.py -q
```

## 9. Prototype before production deployment

IndicXlit plus Fairseq can make the Docker image significantly larger and may introduce Python compatibility issues.

Before production deployment:

1. Test IndicXlit locally.
2. Benchmark startup memory.
3. Benchmark one-word and sentence Romanization latency.
4. Add it to the backend.
5. Run API tests.
6. Build a separate Cloud Run revision.
7. Rebuild the GitHub Pages frontend.
8. Verify both Devanagari and Romanized output in the browser.

## Deployment sequence

### Backend

Build the new image:

```powershell
gcloud builds submit backend --tag us-central1-docker.pkg.dev/thanjavur-marathi/cloud-run-source-deploy/thanjavur-indictrans-api:romanizer-v1
```

Deploy a separate revision:

```powershell
gcloud run services update thanjavur-indictrans-api `
  --region us-central1 `
  --image us-central1-docker.pkg.dev/thanjavur-marathi/cloud-run-source-deploy/thanjavur-indictrans-api:romanizer-v1 `
  --memory 4Gi `
  --cpu 2 `
  --concurrency 1 `
  --timeout 300 `
  --min-instances 0 `
  --max-instances 2
```

Verify:

```powershell
curl.exe -k -i "https://thanjavur-indictrans-api-qfyrihgrba-uc.a.run.app/health"
```

### Frontend

Build and deploy the GitHub Pages frontend:

```powershell
$env:PATH='C:\Program Files\nodejs;' + $env:PATH
npm run deploy
```

Verify the deployed browser page and confirm that both:

- Devanagari text appears
- Romanized text appears

## Accuracy and limitations

Romanization is probabilistic and does not guarantee a single spelling.

IndicXlit may:

- Choose a different Romanized spelling for an ambiguous Devanagari word
- Use standard Marathi forms
- Romanize Thanjavur dialect words incorrectly
- Produce inconsistent punctuation or compound-word forms

For that reason:

- The glossary should be the primary spelling authority for verified dialect words.
- IndicXlit should only fill words not found in the glossary.
- Results should remain reviewable and marked as AI-generated.
- This should not be presented as canonical transliteration for every dialect expression.