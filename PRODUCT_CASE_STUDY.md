# Product Case Study: Preserving Thanjavur Marathi through Technology

## Overview

**Thanjavur Marathi Translator** is a community-led digital preservation for Thanjavur Marathi, a rare and historically underdocumented dialect spoken in Thanjavur, Tamil Nadu.

The product enables users to translate English into Thanjavur Marathi while gathering and reviewing words, sentences, pronunciation recordings, and cultural context from community speakers. It combines a curated language dictionary, community contributions, and a fine-tuned Indic language model to make the dialect more usable in everyday digital life.

My goal with this product is not simply to build another translation tool. It is to help preserve language that has too little representation in modern software, train systems with authentic community knowledge, and give speakers a practical reason to contribute to its survival.

---

## The Opportunity

Thanjavur Marathi is a distinctive regional form of Marathi shaped by centuries of settlement in Tamil Nadu. Its vocabulary, diction, expressions, grammar, and cultural register differ from standard Marathi in ways that matter to native speakers.

An estimated **about 100,000 people** speak the dialect in India. Despite this community, Thanjavur Marathi has very limited digital infrastructure:

- Few reliable translation resources
- Little machine-readable dialect-specific content
- Minimal access to pronunciation and spoken examples
- Standard Marathi tools that may not represent the dialect authentically
- Few opportunities for native speakers to contribute to or improve digital resources

As the number of younger speakers and digital tools grow, the risk is that a language is understood locally but becomes increasingly difficult to use, learn, or preserve in digital environments.

---

## The Pain Point

People who understand or speak Thanjavur Marathi often have no dependable way to translate, study, or communicate in it on digital platforms. Standard Marathi translators may return generic words or forms that do not match the way Thanjavur Marathi is actually spoken.

The core problem is a language gap created by both technology and participation:

1. **Scarce dialect data**  
   There is no large, standardized digital corpus representing everyday Thanjavur Marathi.

2. **High risk of mistranslation**  
   A literal or standard-Marathi output can change meaning and may fail to preserve dialect authenticity.

3. **Limited preservation tools**  
   Existing resources are spread across informal writing, family knowledge, and a small number of cultural references.

4. **Weak speaker participation**  
   Communities may be willing to help, but they need an accessible product that shows how their knowledge is being used.

The result is a low-resource-language problem: the dialect is too meaningful to ignore, but too sparsely represented to be served effectively by conventional machine translation.

---

## The Product

The Thanjavur Marathi Translator is a web application designed around translation and community knowledge collection.

### English-to-Thanjavur Marathi translation

Users can enter English words or sentences and receive Thanjavur Marathi output in:

- Devanagari script
- Romanized Marathi

The translation experience combines:

- A curated dictionary and linguistic rules
- Community-contributed translations
- An English-to-Marathi AI translation model
- Human review before community translations are approved

The product also distinguishes between different translation sources, including verified community matches and AI-generated output, so users are not given the impression that all answers have the same level of authority.

### Community contribution

The contribution workflow invites speakers to translate English prompts and optionally record their pronunciation. Contributors can mark their confidence in a translation, helping reviewers understand uncertainty and prioritize review.

Contributions are held in a review pipeline rather than being published as immediately verified content.

### Review and quality control

An in-product reviewer workflow allows approved translations to be identified separately from pending or rejected submissions. Approved contributions can strengthen exact-match lookup and may become data for further model training.

This creates a practical cycle:

**English prompt -> community translation -> review -> approved dataset -> model improvement -> new translation support**

### Supporting cultural resources

Beyond direct translation, the product includes family relationship terms, expressions and emotions, traditional recipes, and community information. These features make cultural and linguistic knowledge easier to explore and preserve.

The app also includes a community leaderboard to recognize participation and encourage a consistent contribution practice.

---

## AI and Model Approach

The initial translation system is built around **IndicTrans2**: `ai4bharat/indictrans2-en-indic-dist-200M`.

IndicTrans2 provides a strong multilingual Marathi-capable base, while the product adds a Thanjavur Marathi-specific fine-tuning and data collection approach:

1. Community speakers contribute English-to-Thanjavur Marathi pairs.
2. Translations are cleaned and reviewed.
3. Approved examples are prepared into training datasets.
4. The base IndicTrans2 model is fine-tuned for the dialect.
5. Translation quality is assessed against held-out examples and human judgment.
6. Verified community lookup remains available for known phrases.

The purpose of fine-tuning is to help the model learn dialect vocabulary and expression patterns that a general Marathi model may miss. The product does not treat machine-generated translations as dialect-authentic simply because they are fluent. Community review and measurable evaluation remain essential.

---

## Community Participation

The community is part of the product system, not merely a future user group.

The project uses speakers to:

- Translate words and everyday sentences
- Identify more natural dialect alternatives
- Attach confidence and context to submissions
- Review community submissions
- Provide recorded pronunciation
- Improve cultural resources and examples

Speaker participation helps create a dataset that is both more representative and more accountable. It also ensures that the preservation effort is based on living language use rather than only static source material.

The contribution model is intentionally bounded: prompts are presented in a controlled queue and submissions can be reviewed before being classified as approved.

---

## User Experience

The current product experience is centered on a simple core flow:

1. Sign in.
2. Choose Translate.
3. Enter English text or dictate English using browser voice input.
4. Receive Devanagari and romanized output.
5. Contribute corrections or new translations.
6. Explore culture, family terms, emotions, and recipes.

The interface uses a warm cultural visual language and accessible product sections rather than presenting the model as a linguistics-only tool. It is designed for speakers, learners, families, and contributors to reconnect with the language.

---

## Technology

| Area | Implementation |
|---|---|
| Frontend | React, TypeScript, Vite, Tailwind CSS |
| Authentication | Firebase Authentication |
| Community data | Firebase Firestore |
| Translation API | Python and FastAPI |
| Base model | IndicTrans2 200M English-to-Indic checkpoint |
| Model fine-tuning | Community-curated Thanjavur Marathi datasets and adapter-based training |
| Voice input | Browser Web Speech API |
| Hosting | GitHub Pages frontend and Cloud Run translation API |

The frontend provides dictionary and community lookup, while the backend loads and serves the IndicTrans2 model for AI fallback translation. Firebase also stores contributions, review status, and user participation.

---

## Key Product Decisions

### Preservation through use

The product does not collect language only as an archive. Translation, contribution, review, recipes, expressions, and family terms give people ongoing reasons to use and pass on the dialect.

### Human review is a feature

Community submissions are not automatically treated as official translations. The reviewer workflow preserves provenance and separates unverified suggestions from approved language data.

### AI output is clearly distinguished

Verified lookup and generated model output should not appear identical to users. This communicates uncertainty and makes community correction possible.

### Devanagari and romanization are both supported

Some users may know the script, some may not, and learners may benefit from a familiar romanized form. Supporting both lowers the barrier to learning and participation.

### Community voice is preserved

Speaker recordings are collected alongside text translations, creating a future foundation for pronunciation and spoken-language features.

---

## Challenges

Building a dialect translator requires more than adapting a general-purpose language model.

- Standard Marathi is not always a valid substitute for Thanjavur Marathi.
- Community submissions may contain spelling, dialect, or confidence variations.
- A small dataset can overfit or repeat memorized phrases instead of generalizing.
- Romanized and Devanagari input require careful script handling.
- Human reviewers may need to adjudicate genuinely different regional usages.
- Voice recordings require consent, storage, and privacy considerations.
- Speaker numbers are limited, so participation quality matters as much as quantity.

The product therefore treats data quality, provenance, and honest limitations as product requirements rather than optional reporting details.

---

## Upcoming Project: Voice Feature

A major next phase is to add an end-to-end voice experience.

The longer-term voice feature will aim to move beyond the browser's existing English speech input and allow users to:

- Speak English and receive a Thanjavur Marathi translation as text and audio
- Hear Thanjavur Marathi output in an authentic spoken voice
- Contribute and compare pronunciation samples
- Build a spoken Thanjavur Marathi dataset for future speech recognition
- Practice phrases through listening and repetition

Thanjavur Marathi text-to-speech is the most important spoken-language goal, but it requires enough approved, consented voice data to avoid an inaccurate or generic Marathi voice. The project will begin by strengthening the recorded-pronunciation collection before attempting dialect-specific speech synthesis.

This voice initiative would turn the product from a text preservation tool into a living spoken-language experience.

---

## Future Roadmap

- Expand and improve the fine-tuned IndicTrans2 model
- Increase approved English-to-Thanjavur Marathi training pairs
- Add more bidirectional translation coverage
- Introduce Thanjavur Marathi text-to-speech
- Add Thanjavur Marathi speech recognition
- Develop a pronunciation-learning workflow
- Improve reviewer adjudication and data quality analytics
- Publish a model card and dataset documentation
- Support offline access
- Explore a mobile application
- Preserve additional cultural material, stories, ceremonies, and oral history

---

## Impact

The primary impact of the product is to create a practical digital home for a language that has been underserved in software.

Success would mean:

- A learner can get a useful Thanjavur Marathi translation
- A speaker can recognize dialect-authentic vocabulary
- A family can preserve and share common expressions
- A contributor can see their knowledge become part of a larger resource
- A reviewer can help improve quality and trust
- A future voice model has ethical, consented examples to learn from
- The language has more useful digital representation for the next generation

The most important outcome is not a perfect model. It is a stronger preservation cycle in which technology, language knowledge, and community participation improve one another.

---

## Conclusion

Thanjavur Marathi has a small number of speakers and very little digital preservation compared with widely supported languages. That scarcity creates a difficult product problem, but also a meaningful one.

This project approaches the problem as a combination of translation, fine-tuned AI, community contribution, human review, and cultural storytelling. It begins with English-to-Thanjavur Marathi translation and is designed to grow into a more complete language-preservation platform.

The next major milestone is voice: transforming recorded English and text-based Thanjavur Marathi content into a spoken experience shaped by the people who speak the dialect.