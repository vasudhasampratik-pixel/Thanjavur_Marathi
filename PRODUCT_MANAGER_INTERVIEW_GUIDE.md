# Thanjavur Marathi Translator: Product Manager Interview Guide

## 1. How to use this guide

- **Built today:** browser app, sign-in, English speech input, dictionary and grammar-based translation, community submissions, pronunciation recording, approval/rejection workflow, leaderboard, family terms, expressions, recipes, and an IndicTrans2-backed API fallback.
- **Prototype/not yet proven:** Thanjavur Marathi accuracy, bidirectional translation, fine-tuning impact, TTS, STT, large-scale quality, and long-term retention.
- **Do not claim:** a fully accurate dialect model, a validated 100,000-speaker market, or a released voice product.

A safe opening is:

> "The product helps English speakers translate and learn Thanjavur Marathi while creating a reviewed community corpus. It starts with practical translation, but the larger mission is to preserve dialect knowledge and give speakers a meaningful role in improving it."

---

## 2. One-minute product pitch

Thanjavur Marathi is a distinct regional dialect with roughly limited but meaningful digital presence. Existing generic Marathi tools do not reliably represent its vocabulary, grammar, script, pronunciation, or cultural context.

The app addresses that gap through a hybrid system:

1. A curated dictionary and grammar engine provides deterministic assistance.
2. Reviewed community contributions provide exact verified matches.
3. An IndicTrans2 model provides an English-to-Thanjavur-Marathi fallback for unseen text.
4. Contributors add translations and optional voice recordings.
5. Reviewers approve or reject submissions.
6. Approved content becomes trusted lookup data and can feed future training.

The north-star outcome is **more speakers and learners can use Thanjavur Marathi confidently, and the community's knowledge is preserved with provenance**.

---

## 3. Demo flow

1. **Sign in.** Establish that community actions are authenticated.
2. **Translate a known word or phrase.** Explain that the app first uses local dictionary/grammar and crowdsourced approved lookup.
3. **Translate an unseen sentence.** Show the IndicTrans2 API fallback and clearly identify it as AI-generated and unverified.
4. **Submit a contribution.** Show language input, confidence, consent, optional recording, and the three-submission-per-prompt cap.
5. **Open the reviewer view.** Show pending, approved, and rejected records and rejection comments.
6. **Show the leaderboard.** Demonstrate participation recognition and gamification.
7. **Explore cultural features.** Demonstrate family relationships, emotions, and recipes as retention and cultural context.
8. **Close with next steps.** Explain that the next milestone is stronger review, evaluation, bidirectional support, and then voice.

---

## 4. Product definition

### Core users

| User segment | Need | Current value | Primary risk |
|---|---|---|---|
| Native speakers | Preserve and share dialect knowledge | Contribute, review, correct, record | Poorly designed review burden |
| Families | Communicate or reconnect across generations | Simple words, phrases, family terms | Low habitual need |
| Language learners | Understand and practice expressions | Bilingual result, romanization, culture | Learners may trust uncertain AI |
| Community elders and experts | Establish linguistic authority | Review and adjudicate | They have limited time |
| Diaspora learners | Discover a heritage language | Digital access and cultural context | Weak organic community network |
| Researchers and educators | Study low-resource-language resources | Structured corpus and examples | Missing governance and documentation |

### Jobs to be done

- "Help me say this English phrase in Thanjavur Marathi."
- "Tell me whether this translation is authentic or just machine-generated."
- "Help me find the correct family relationship term."
- "Let me contribute a translation from my own language knowledge."
- "Help me learn from a native speaker's pronunciation."
- "Help my family preserve words before they disappear."

### Out of scope today

- Medical, legal, or other safety-critical translation
- Long-document translation
- Real-time voice translation
- Reliable Thanjavur Marathi speech recognition
- Production Thanjavur Marathi TTS
- Fully bidirectional, production-grade translation
- Autonomous training on unreviewed contributions
- Large-scale reviewer administration

---

## 5. Product vision, mission, and strategy

### Vision

A trusted digital home where Thanjavur Marathi can be used, learned, corrected, and passed to future generations.

### Mission

Make useful dialect translation available while building community-owned, reviewed, and attributable language data.

### Strategy

1. **Win trust before scale.** Make provenance and review visible.
2. **Use a hybrid system.** Serve known phrases accurately and generalize only when necessary.
3. **Build a data flywheel.** Translation creates contributions; review creates approved data; approved data improves lookup and future models.
4. **Start as a low-resource-language community tool.** Grow through repeated utility, not a single "perfect AI" release.
5. **Preserve culture in context.** Pair language with family terms, emotions, cooking, and ceremonies.

### Why this strategy is defensible

- Community data is harder for a generic model to replace with confidence.
- Exact approved lookup has very low latency and known provenance.
- Cultural and review context creates lock-in around a trusted community corpus.
- Fine-tuning must be evaluated against a fixed benchmark instead of being assumed valuable.

---

## 6. Prioritization and roadmap

### Priority framework

Rank initiatives by:

- Dialect authenticity and meaning
- Trust and safety
- Data quality
- User and reviewer value
- Latency and cost
- Learning value
- Implementation effort

Use an RICE-style formula:

`Priority score = (user reach × impact × confidence) / effort`

For this product, safety/trust is a release gate and cannot be traded for RICE score.

### Current state: Foundation

- Signed-in React experience
- Dictionary, grammar, and exact/community lookup
- English speech input
- Community submission and review
- IndicTrans2 API fallback
- Daily 20-request quota
- Cultural resources

### Next 90 days

| Horizon | Goal | Key work | Exit criteria |
|---|---|---|---|
| 0-30 days | Establish trust | Approval-only lookup, structured feedback, audit corpus, baseline eval set | 300 reviewed pairs; no unreviewed text marked authoritative |
| 31-60 days | Improve quality | Base-model benchmark, LoRA experiment, routing, observability | Model comparison on fixed benchmark; p95 latency measured |
| 61-90 days | Productize | Reviewer analytics, better corrections, English TTS experiment, release report | Human + automated eval, regression suite, cost report |

### 6-12 month roadmap

1. Higher-confidence lookup and multi-reviewer adjudication
2. Marathi-to-English translation
3. Improved romanization and script handling
4. Offline/PWA support
5. Mobile wrapper
6. Dialect pronunciation library
7. Thanjavur Marathi TTS only after sufficient consented voice data
8. Thanjavur Marathi ASR only after enough approved recordings
9. Public dataset/model cards with governance

---

## 7. Target market and segmentation

### Beachhead segment

Start with **families and motivated community members who already want to preserve Thanjavur Marathi**, especially students or young adults with one or more native-speaker relatives.

Why:

- Clear immediate contribution motivation
- Existing social and language network
- Easier to recruit native-speaker reviewers
- Cultural features provide a natural entry point

### Early markets

- Thanjavur / Tamil Nadu diaspora
- Heritage-language learners
- Cultural and family-history researchers
- Community schools or workshops

### Product-market-fit indicators

- Users return to translate or contribute
- Contributors do not merely submit once
- Approved translation coverage grows
- Reviewer turnaround remains manageable
- Learners find outputs useful, and corrections improve

Do not claim 100,000 active users until measured.

---

## 8. Funnel and growth

### Acquisition

- Community schools, clubs, and cultural organizations
- Diaspora community pages
- Family invitations and shareable phrases
- Language and cultural educators
- Organic search around Thanjavur Marathi vocabulary

### Activation

A successful first session:

1. User signs in.
2. Searches for a meaningful phrase.
3. Receives a clear, script-correct result.
4. Understands whether the result is verified or AI-generated.
5. Saves, copies, hears, or contributes a correction.

Primary activation metric:

`percentage of new users completing 2 successful translations or 1 contribution in first session`

### Retention

- A meaningful "word of the day"
- Saved phrases
- Pronunciation practice
- New prompts for contributors
- Weekly approval and contribution updates
- Cultural content and family vocabulary

### Referral

- Invite a family member to translate a phrase
- Contributor and leaderboard recognition
- Share a culturally relevant translation or recipe

### Revenue, if later

Potential models:

- Institutional or educational licensing
- Grants and cultural preservation funding
- Premium offline/mobile features
- Sponsored community datasets with explicit governance

The current product should not imply monetization until willing buyers and data rights are established.

---

## 9. Metrics and North-Star

### North-Star Metric

**Weekly trusted language interactions**, measured as approved-lookup translations, successful AI translations with positive feedback, or reviewed corrections.

This is better than raw signups because it combines usefulness, trust, and review.

### Category metrics

| Category | Metric |
|---|---|
| Acquisition | New signups, acquisition source, activation |
| Engagement | DAU, WAU, MAU, sessions/user, translations/session |
| Contribution | Submissions, prompts attempted, three-submission cap hit, unique contributors |
| Quality | Approved ratio, corrections, wrong-dialect feedback, critical errors |
| Review | Pending backlog, median turnaround, approval/rejection rate, adjudications |
| AI | Fallback rate, lookup coverage, p50/p95 latency, error rate |
| Growth | Day 7/30 retention, contributor retention, referral rate |
| Data | Reviewed pairs, duplicate rate, splits, data leakage, coverage |
| Cost | Cloud Run cost/request, storage, model serving, 1k character cost |

### DAU / MAU

- **DAU:** distinct authenticated Firebase users completing at least one meaningful action per UTC day.
- **MAU:** distinct authenticated users with a meaningful action in 30 days.
- Define "meaningful action" consistently: translate, contribute, review, save/share, or play a recording.
- Avoid counting account creation or page load as activity.
- Target for early stage: `DAU/MAU 20-30%` is plausible only if sample size, retention, and community cadence support it. It is an ambition, not a promise.
- Report new DAU, returning DAU, contributor DAU, and learner DAU separately.

### Product targets

As an MVP target:

- Meaning preservation on simple reviewed sentences: 85% or higher
- Critical semantic errors: below 5%
- p95 text translation latency: below 3 seconds, excluding cold starts
- 100% of output has provenance
- No unreviewed crowd record marked verified
- Reviewed held-out test set; no train/test data leakage

These are proposed release targets, not measured achievements in the repository today.

---

## 10. Funnel metrics and sample goals

For a pilot cohort:

| Stage | Definition | Suggested target |
|---|---|---|
| Visit | Authenticated session | 100 |
| Activated | 2 translations or 1 contribution | 45% |
| Engaged | 3 actions in 7 days | 25% |
| Contributor | 1 accepted or pending submission | 10% |
| Reviewer | 10 reviewed records/month | 3-5 native speakers |
| Retained | Week-4 return | 20% |

Treat these as hypothesis targets. Run 6-12 user sessions and a 30-60 day pilot before committing.

---

## 11. Architecture and AI concepts

### Current routing

```text
Input
→ normalize and validate
→ load/select crowdsourced records
→ exact approved or community lookup
→ exact match: return verified/community outcome
→ no match: Firebase-authenticated IndicTrans2 API
→ model output labeled AI-generated
→ return model version and quota usage
```

### Routing policy

1. Validate text and script.
2. Normalize input.
3. Search only approved records for authoritative lookup.
4. Use community-suggestion records only with clear warning.
5. Call AI only for no-match input.
6. Validate output.
7. Attach provenance and model version.
8. Allow feedback and correction.

### Model routing decision

| Scenario | Route |
|---|---|
| Exact approved phrase | Deterministic approved lookup |
| Exact pending community phrase | Do not mark verified; show suggestion/warning |
| Unseen sentence | Base IndicTrans2 or fine-tuned adapter |
| Unsupported/unsafe text | Validation error |
| Model unavailable | Graceful fallback/message, do not return fabricated text |
| English-to-Marathi output | AI API |
| Marathi-to-English | Future bidirectional model route |

Model routing should later include confidence/risk bands, domain routing, cache routing, and fallback model selection. Do not expose an uncalibrated percentage to users.

### Latency

Current design:

- Local/lookup translation: normally milliseconds
- API fallback: network plus model inference
- API timeout: 30 seconds
- Cold start: model download/loading can be slow
- Cloud Run suggested settings: CPU 2, memory 4 GiB, concurrency 1, max 2 instances

Measures:

- p50/p95/p99 end-to-end latency
- lookup latency
- model inference latency
- cold-start latency
- network time
- token count
- timeout and error rate

The product should show a loading state and never block silently.

### Accuracy

Measure:

- Meaning preservation
- Fluency
- Dialect authenticity
- Terminology
- Completeness
- Critical errors: tense, negation, number, person, entity, invented or dropped content

Use automated chrF/chrF++ and BLEU for regression, but do not use them alone. Human review is required for dialect authenticity.

### Fine-tuning

Candidate: LoRA/PEFT adapter on reviewed pairs using the IndicTrans2 base model.

Fine-tune only if it:

- improves held-out human quality
- does not increase critical errors
- remains stable
- does not materially reduce latency
- is reproducible across a fixed dataset version

Keep the base model if the fine-tuned model does not outperform it.

### Model routing evolution

Future routing could be:

1. Cache exact match
2. Approved lookup
3. Small or local model
4. Fine-tuned adapter
5. Larger hosted model
6. Human-in-the-loop for low confidence or high-risk ambiguity

The actual routing decision must use measured quality, cost, and latency, not intuition.

---

## 12. Credits, consumption, quota, and cost

### Credits

The current implementation has one daily unit per AI translation request. It does not distinguish by input length. Exact lookup matches do not consume the API quota.

- Default limit: 20 requests per user per UTC day
- Maximum input: 500 characters
- Quota reserved before model inference
- Failed inference still consumes a unit
- Remaining quota is returned in the API response

Rationale: prevent retries and abuse from bypassing limits.

### Future credit model

Possible options:

| Model | Advantages | Disadvantages |
|---|---|---|
| Per request | Simple, enforceable | Penalizes short/long text inconsistently |
| Character-based | Fairer | Complex and may surprise users |
| Hybrid | Daily free tier plus character cost | Most difficult to explain |

A useful version:

- 20 free exact AI requests/day
- 1 credit per 100 characters or part
- 4 credits per API call minimum
- lookup and cultural browsing remain free
- paid/institutional plans only after validation

Do not launch a paid system until the value and quality are established.

### Cost components

- Cloud Run CPU and memory
- Cold-start and idle behavior
- Model download and startup
- Firebase reads/writes
- Firestore storage
- Authentication
- Object or blob storage for recordings
- CI/CD and monitoring
- Human review
- Future TTS/ASR provider costs

### Formula

`Cost per translated request = compute cost + API/network cost + storage amortization + observability overhead`

Track:

- Requests and characters
- AI fallback percentage
- Cost per 1,000 characters
- Cost per successful translation
- Cost per retained active user
- Cost by model version

### Cost control

- Cache exact lookup
- Use local approved lookup first
- Keep one-request concurrency initially
- Cap input length
- Add max-output validation
- Cap Cloud Run instances
- Batch only where it does not worsen latency
- Use CPU in MVP and GPU only for training
- Measure before choosing a paid hosted model

---

## 13. Product backlog

### P0: Trust and correctness

- Approve-only lookup policy
- Remove unreviewed data from authoritative output
- Add structured correction feedback
- Audit all data transformations
- Create held-out reviewed evaluation set
- Externalize all model and routing configuration
- Add error and latency logging

### P1: Core quality

- English-to-Thanjavur Marathi model fallback
- Marathi-to-English support
- Romanized/Devanagari script detection
- Output validation
- Fixed prompt and review queue
- Reviewer disagreement/adjudication
- Reviewer analytics

### P1: Growth

- Saved phrases
- Referral/link sharing
- Community content reminders
- Improved leaderboard privacy controls
- Contribution streaks
- New learner onboarding

### P2: Voice

- Text-to-speech after data sufficiency
- Thanjavur Marathi pronunciation playback
- Bidirectional speech
- Voice-based review/annotation

### P2: Platform

- PWA/offline dictionary
- Mobile app
- Accessibility improvements
- Public model and dataset cards
- Export and governance workflow

### P3: Expansion

- Stories and oral history
- Ceremonies and rituals
- Additional cultural domains
- Institutional accounts
- Native Mobile SDK integration

---

## 14. Timeline and staffing

### Sample four-week prototype plan

| Week | Work | Owner |
|---|---|---|
| 1 | Corpus audit, 300-pair eval set, baseline metrics | PM, data lead, native reviewers |
| 2 | API integration, routing, provenance, monitoring | Backend/full-stack engineer |
| 3 | LoRA experiment, human eval, failure analysis | ML engineer, linguist, PM |
| 4 | Review workflow, dashboard, demo, release decision | Full-stack engineer, PM, reviewers |

### Team for next 90 days

- 1 product manager
- 1-2 full-stack engineers
- 1 ML engineer or strong MLOps contributor
- 1-2 Thanjavur Marathi native reviewers
- 0.5-1 product designer/researcher
- Domain/linguistics advisor

This can be a part-time research team; it does not require a permanent large team.

### Build estimates

| Initiative | Estimated effort |
|---|---|
| Production routing and provenance | 2-3 engineer weeks |
| Reviewed eval set and audit | 2-4 linguist/reviewer weeks |
| LoRA experiment | 2-3 ML weeks |
| Feedback and review quality | 2 engineer weeks |
| Observability dashboard | 1-2 engineer weeks |
| PWA/offline mode | 3-5 engineer weeks |
| TTS | Not committed until consented recordings and model approach exist |

These are planning ranges, not release commitments.

---

## 15. User research

### Research questions

- Which phrase types need translation most?
- Do users distinguish dialect and standard Marathi?
- What scripts do they read and write?
- What happens when the model is wrong?
- Who should be authorized to review?
- What motivates contribution?
- Is recording natural or intrusive?
- How do families want to share language?

### Study plan

**Phase 1: 8-12 qualitative interviews**

- Native speakers
- Learners
- Diaspora users
- Family elders

Capture:

- Device and browser
- Language proficiency
- Current tools
- Trust in translation
- Privacy expectations
- Willingness to record
- Review motivation

**Phase 2: 20-30 usability sessions**

Tasks:

- Translate a phrase
- Identify AI vs verified output
- Submit a contribution
- Reject or approve a questionable item
- Record pronunciation
- Find a family or food term

Measure:

- Task success
- Time on task
- Error recovery
- Comprehension of provenance
- Confidence in result
- Review burden

**Phase 3: 30-60 day pilot**

Compare:

- Activated vs control onboarding
- Reminder vs no reminder
- Prompt category variations
- Approved lookup vs AI fallback
- Learner and contributor cohorts

### Research artifacts

- Interview notes
- Consent records
- Top personas/jobs
- Failure-mode catalogue
- Script and dialect preference map
- Review guidelines
- Voice consent and governance policy

---

## 16. Experiment design

### Example experiments

| Experiment | Hypothesis | Primary metric | Guardrail |
|---|---|---|---|
| Provenance labels | Clear labels increase trust and reduce blind acceptance | Correction/feedback rate | Translation task success |
| Personalized prompts | Relevant prompts improve contributions | Submissions/user | Rejected submission rate |
| Contributor reminder | Weekly reminder increases contribution | Week-4 contribution retention | Recording consent/opt-outs |
| Model adapter | LoRA improves dialect quality | Human meaning/dialect score | Critical error rate |
| English TTS | Output audio improves learning | Phrase replay/use | English-only technical quality |

For model experiments, use paired, blinded human evaluation where feasible.

---

## 17. Data strategy and governance

### Data principles

- Raw data is never overwritten
- Rejected and pending records remain auditable
- Every transformation is logged
- Train, validation, and test sets are separate
- Reversed pairs stay in the same split
- PII is excluded from external model prompts
- Voice data requires explicit consent
- Audio should not be stored in Firestore at scale

### Canonical fields

- source text
- target text
- source/target language
- source/target script
- dialect
- domain
- review status
- reviewer
- source type
- quality score
- split
- dataset and model versions
- timestamps

### Lookup source hierarchy

1. Approved, reviewed phrase
2. Human-corrected content
3. Community suggestion with warning
4. AI-generated response

AI output must never become authoritative without review.

---

## 18. Accessibility and privacy

### Accessibility

- Keyboard support
- Screen-reader labels
- Visible loading/error states
- Contrast
- Non-color-only status signals
- Mobile-responsive layout
- Script-readable typography
- Recording alternatives for users who cannot record

### Privacy

- Sign-in with Firebase
- Explicit recording consent
- Explain how submissions are used
- Minimize PII
- No private audio or personal text in public datasets
- Retention and deletion policy
- Reviewer authorization
- Storage of audio in Cloud Storage instead of Firestore documents at scale

### Security

- Firebase ID-token verification
- Backend quota enforcement
- CORS origin allowlist
- Firestore security rules
- Backend-write-only translation usage records
- No secrets or model weights in frontend
- Input and output length limits
- Abuse monitoring

---

## 19. Risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Generic Marathi is returned | High | High | Dialect review, glossary checks, provenance |
| Too little data | High | High | Position as prototype; recruit reviewers and be language-governed |
| Fine-tuning overfits | Medium | High | Fixed eval set, early stopping, base fallback |
| Reviewers disagree | Medium | High | Adjudication and explicit style guide |
| Crowd data is noisy | High | High | Review statuses and audit pipeline |
| Cold starts are slow | Medium | Medium | Warm instances, caching, clear loading |
| Costs grow with use | Medium | Medium | Quota, cache, max input, instance caps |
| Audio consent/PII | Medium | High | Consent, retention policy, sensitive-data review |
| Low contributor supply | High | Medium | Strong beachhead community and scholar partnerships |
| Leaderboard is perceived as extractive | Medium | Medium | Recognize consented contributions and protect privacy |
| Model confidence is mistaken for accuracy | High | High | Never show uncalibrated confidence; label AI |

---

## 20. Competitive and alternative analysis

### Alternatives

- Google Translate / generic Marathi tools
- Standard Marathi dictionaries
- Family, elders, and community speakers
- Blog or static language resources
- Paid language tutors
- Academic corpora

### Differentiation

- Thanjavur Marathi-specific content
- Human-reviewed provenance
- Community contribution
- Devanagari and romanized results
- Cultural context
- Recordings and future spoken learning
- Transparent failure modes

### Defensibility

Defensibility comes from reviewed community data, contributor trust, reviewer relationships, cultural authority, and data governance—not only from using a model.

---

## 21. Release criteria

Launch a broader pilot only if:

- Existing app behavior is preserved
- AI and verified lookup are visibly distinct
- Unreviewed data cannot become authoritative
- Authentication and quota work
- Input and output limits are enforced
- Model and dataset versions are logged
- Human and automated evaluation run
- Critical error categories are measured
- P50/p95 latency is measured
- No secrets or private audio are exposed
- Reviewer ownership and turnaround are established
- A rollback plan exists

---

## 22. Interview questions and strong answers

### "What problem are you solving?"

> Thanjavur Marathi is underrepresented in digital tools. Generic translation can change meaning or use standard Marathi instead of the community's dialect. We are providing practical lookup and AI assistance while building reviewed, attributable community knowledge.

### "Who is the customer?"

> The beachhead is native speakers, heritage learners, and families who want to communicate or preserve language. Native speakers are not only users; they are product contributors and reviewers.

### "What is the MVP?"

> Signed-in translation, exact community lookup, approved review status, IndicTrans2 fallback, English speech input, contribution, and pronunciation recording.

### "What is the data loop?"

> User prompt → submission → pending review → approve/reject/adjudicate → approved lookup/training pair → model or retrieval improvement → translated output → feedback.

### "How do you prevent poor data?"

> Human review, status-based routing, fixed evaluation sets, deduplication, split prevention, PII checks, provenance, and feedback. Unreviewed submissions are never returned as authoritative.

### "Why use AI?"

> Exact lookup covers known phrases but cannot handle unseen language. AI adds generalization, while exact lookup preserves high-quality known answers and provenance.

### "How will you measure quality?"

> Meaning, fluency, dialect authenticity, terminology, and completeness, plus critical semantic error flags. Automated metrics support comparison; native-speaker evaluation determines dialect quality.

### "What would make you keep or drop the fine-tuned model?"

> Keep it only if it improves the fixed human evaluation without increasing critical errors or unacceptable latency. Otherwise keep the base model and document the experiment.

### "How does the model route?"

> Approved exact lookup first, pending or community suggestions separately, AI fallback only on no match, and validation before response.

### "How do you handle latency?"

> Load the model once, keep exact lookup fast, use a 30-second client timeout, track p50/p95/p99 and cold starts, and scale Cloud Run conservatively.

### "How do you handle cost?"

> Use lookup before inference, limit input, enforce 20 daily requests, cap Cloud Run instances, cache responses, and track cost per request and 1,000 characters.

### "How would you monetize?"

> Not in the MVP. First prove contribution and learning value, then consider institutional licenses, grants, offline/mobile features, or affordable premium plans.

### "What is your biggest risk?"

> Too little reviewed dialect data. The mitigation is a beachhead community, clear evaluation, and human review before productizing the fine-tuned model.

### "What is not in scope?"

> Real-time translation, Thanjavur Marathi ASR/TTS, medical/legal use, long documents, and fully autonomous data approval.

### "How would you scale?"

> Separate model serving, object storage for recordings, aggregation tables for leaderboard/reviewer analytics, queue-based review and fine-tuning, observability, and regional traffic measurement.

### "How would you localize?"

> Preserve Devanagari and romanized script, build user-selectable scripts, localize UI copy, and never transliterate silently.

### "How do you prevent bias?"

> Recruit diverse speakers and domains, measure demographic and regional representation where ethically allowed, avoid a single source of authority, and document disagreements.

### "How do you define success for 90 days?"

> Measured activation and retention, 300 reviewed benchmark pairs, reliable provenance, a completed base-versus-fine-tuned evaluation, stable p95 latency, and a documented keep/drop model decision.

### "What would you build next?"

> First improve data quality and review. Then add better bidirectional support and a pronunciation library. Add TTS only after enough consented, reviewed voice data exists.

### "What would make you pivot?"

> If users need pronunciation and spoken learning but never translate text, pivot toward voice and culture. If generic lookup is enough and AI feedback remains poor, make the corpus and review product stronger instead of optimizing the model.

### "How do you handle conflicting translations?"

> Keep source and context, route to adjudication, document the difference, and avoid silently choosing or merging. Multiple valid dialect forms can remain alternatives.

### "How do you measure DAU/MAU?"

> One distinct authenticated user with at least one meaningful action in a UTC day or 30-day window. Separate learners, contributors, reviewers, and model/API consumers.

### "How do you handle a cold start?"

> Show a loading state, keep health endpoints available, warm at least one instance if justified by traffic, report cold-start latency separately, and offer an honest retry instead of stale or fabricated output.

### "What is your model evaluation split?"

> Reviewed pairs split into train, validation, and test with deduplication and reversal groups held together. The test set is never used for training or tuning.

### "What is a prompt?"

> A controlled English word or sentence shown to contributors, with submission limits and category metadata. It structures the data collection process.

### "What is model routing?"

> Choosing the appropriate service based on input and availability. In this product it means approved exact lookup for known content and model inference for unseen English text.

### "What is model routing's downside?"

> Complexity, inconsistent output, and more failure modes. The benefits are lower cost and better trust for common phrases.

### "What is a credit?"

> A unit charged for an AI operation. The current product reserves one credit per user per API request. Exact dictionary and community lookup do not consume it.

### "What is human-in-the-loop?"

> A workflow where reviewers decide whether community or AI data is accurate before it becomes trusted data or training material.

### "What is an evaluation set?"

> A fixed, reviewed collection that tests meaning, script, dialect, and edge cases across model versions. It must be excluded from training and parameter selection.

### "What is drift?"

> Declining quality over time due to data, model, language use, or environment changes. Monitor feedback, lookup coverage, critical errors, latency, and model/dataset versions.

### "What are failure modes?"

> Standard-Marathi output, wrong dialect, wrong tense, negation failure, entity or number loss, invented text, mixed scripts, and untranslated output. Each should have a reproducible test.

### "How do you make a prioritization decision?"

> Gate by trust and safety, rank impact/confidence/effort, and choose work that improves a measured north-star without degrading quality or cost.

### "What trade-off would you make?"

> In the MVP, I would accept limited generalization to preserve accuracy and trust. I would improve high-frequency known phrases and spend data collection on the most important dialect terms.

### "What is your go-to-market?"

> Community-first pilots with diaspora and family groups, native-speaker reviewer partnerships, and a small set of cultural institutions or educators.

### "How would you get the first 100 users?"

> Recruit among known Thanjavur Marathi communities, offer 10-20 high-value phrases, ask for small targeted contributions, establish a reviewer group, and track activation and retention.

### "How would you get the first 1,000?"

> Improve activation, add invitations and shareable phrase experiences, recruit community partners, and expand content only after quality and review can scale.

### "What would your pricing be?"

> Keep core translation and preservation free in a launch pilot. Explore sponsorship, institutional licenses, or premium offline/mobile tools only after measuring willingness and cost.

### "How do you protect cultural authority?"

> Give native speakers and reviewers provenance and authority, document sources and disagreements, avoid claims of one correct dialect, and publish governance.

### "What would you instrument?"

> Requests, lookup/AI routing, user journey, feedback, review turnaround, model/dataset versions, latency, errors, quota, data quality, and retention.

### "What is your 5-minute demo?"

> Sign in → known translation → AI fallback → correction/submission → review approval → leaderboard/culture → honest limitations → 90-day plan.

---

## 23. Demo caveats and phrases to avoid

Avoid saying:

- "It translates perfectly."
- "The AI learned the dialect."
- "The model is 95% accurate."
- "Our community data is verified" unless the record is approved.
- "We have 100,000 active users."
- "The fine-tuned model is better" until evaluated.
- "TTS is built" if only English browser speech input exists.
- "Everything is production-ready."

Use calibrated phrases:

- "This known phrase has an approved match."
- "This is a base-model response and should be considered unverified."
- "We are measuring the model against a fixed human-reviewed set."
- "Thanjavur Marathi voice support is a future milestone blocked by consented data."
- "The prototype establishes a data, review, and evaluation loop."

---

## 24. Final 30-second conclusion

> "This product starts with a real language need and a clear MVP: give users fast translation while making it obvious when a result is known and reviewed versus machine-generated. The differentiator is not just the model. It is the community review, provenance, cultural context, and data flywheel. We would measure activation, trusted interactions, dialect quality, reviewer throughput, latency, and cost before scaling voice or larger platform features."
