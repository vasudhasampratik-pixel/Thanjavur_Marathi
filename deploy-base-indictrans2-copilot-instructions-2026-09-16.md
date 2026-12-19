# Copilot Implementation Brief: Deploy Base IndicTrans2

## Context

You are working on the `deploy/base-indictrans2` branch, based on `main`.

The `main` branch currently uses legacy string-concatenation logic for translation. Replace that translation path with a backend API call while preserving the existing UI, Firebase Authentication, crowdsourcing functionality, and GitHub Pages deployment.

The first production model is the direct AI4Bharat IndicTrans2 distilled 200M model for English-to-Marathi translation. Do not use a LoRA adapter or fine-tuned checkpoint in this branch.

## Target architecture

```text
GitHub Pages frontend
        |
        | Firebase ID token + English text
        v
Cloud Run Python API
        |
        | Direct IndicTrans2 inference
        v
AI4Bharat IndicTrans2 distilled 200M

Firebase Authentication: user identity
Firestore: crowdsourced data and daily usage counters
```

## Primary objectives

1. Replace the legacy frontend translation logic with a Cloud Run API call.
2. Create a deployable Python backend that loads the base IndicTrans2 model once at startup.
3. Verify Firebase Authentication ID tokens in the backend.
4. Enforce a limit of 20 translation requests per authenticated user per UTC day.
5. Preserve existing Firebase crowdsourcing behavior.
6. Keep the model layer replaceable so a future Thanjavur Marathi LoRA model can be added without changing the frontend API contract.
7. Keep the application compatible with GitHub Pages static hosting.

## Important constraints

- GitHub Pages must remain frontend-only.
- Do not commit downloaded model weights to the frontend repository.
- Do not commit `.venv`, service-account JSON files, private keys, API keys, tokens, or `.env` files containing secrets.
- Do not use `PeftModel`, LoRA adapters, adapter checkpoints, or fine-tuned model files in this branch.
- Do not trust a user ID supplied in the request body. Derive the identity from a verified Firebase ID token.
- Do not let the browser increment its own quota.
- Do not reload the model for every request.
- Keep the existing UI styling and unrelated behavior unchanged unless required for integration.
- Inspect the repository before editing. Reuse the existing framework, Firebase initialization, routing, and naming conventions.

## Required repository inspection

Before making changes, inspect:

- The frontend entry point.
- The current legacy translation function.
- Existing Firebase initialization.
- Existing Firebase Auth state handling.
- Existing Firestore crowdsourcing writes.
- Existing environment-variable conventions.
- Existing build and GitHub Pages deployment configuration.
- Existing tests and linting configuration.
- Whether a backend directory already exists.

Do not assume filenames. Use the repository’s existing structure where practical.

## Backend requirements

Create or update a backend service using the project’s existing conventions. If no backend exists, use a small Python API suitable for Cloud Run.

The backend must provide:

### `GET /health`

Return a small JSON response indicating that the process is alive and whether the model has loaded successfully. Do not expose secrets or internal filesystem details.

### `POST /translate`

Expected request:

```json
{
  "text": "Please open the door."
}
```

Required behavior:

1. Require an `Authorization` header using the Firebase bearer-token convention.
2. Verify the Firebase ID token with the Firebase Admin SDK.
3. Derive the authenticated Firebase `uid` from the verified token.
4. Validate that `text` is a non-empty string.
5. Enforce a maximum input length using a clearly documented configuration value.
6. Atomically check and increment the user’s daily usage counter in Firestore.
7. Reject requests at or above 20 translations for the current UTC date.
8. Run English-to-Marathi IndicTrans2 inference.
9. Return the translation and quota information.
10. Return structured JSON errors with appropriate HTTP status codes.

Suggested successful response shape:

```json
{
  "translation": "...",
  "modelVersion": "base-v1",
  "usage": {
    "used": 1,
    "limit": 20,
    "remaining": 19,
    "date": "YYYY-MM-DD"
  }
}
```

Suggested error statuses:

- `400`: invalid or empty input
- `401`: missing or invalid Firebase token
- `429`: daily translation limit reached
- `500`: model or backend failure
- `503`: model is not ready

Do not expose stack traces to the browser.

## Model-loading requirements

Use a model abstraction rather than hard-coding inference throughout the request handler.

Current configuration:

```text
MODEL_VERSION=base-v1
MODEL_ID=ai4bharat/indictrans2-en-indic-dist-200M
SOURCE_LANGUAGE=eng_Latn
TARGET_LANGUAGE=mar_Deva
```

Load these once during application startup:

- Tokenizer
- IndicTrans2 model
- IndicProcessor

Set evaluation/inference mode. Use inference-only execution for requests. Reuse the loaded objects across requests.

The future model configuration should be possible through a backend configuration change, for example:

```text
MODEL_VERSION=thanjavur-v1
```

Do not require a frontend change when the model is replaced later.

## Firestore usage-counter requirements

Use a deterministic document key based on the authenticated user and current UTC date, for example:

```text
translationUsage/{uid}_{YYYY-MM-DD}
```

Store at least:

- `uid`
- `date`
- `count`
- `limit`
- `updatedAt`

Use a Firestore transaction for the read-check-increment operation. The transaction must prevent two simultaneous requests from both bypassing the limit.

Keep usage counters separate from crowdsourced input documents.

Count a request before inference unless the existing product decision explicitly requires failed model calls not to consume quota. Document the chosen behavior.

## Firebase authentication requirements

The frontend should:

1. Confirm the user is authenticated.
2. Obtain a current Firebase ID token.
3. Send it in the backend request’s `Authorization` header.
4. Never send a user ID as a trusted identity field.

The backend should verify the token and use the verified `uid` for quota enforcement.

Preserve the existing authentication flow. Do not create a second login system.

## Frontend integration requirements

Replace only the legacy translation request path.

The new frontend flow should be:

1. User enters English text.
2. Existing UI validation runs.
3. Frontend checks authentication.
4. Frontend obtains a Firebase ID token.
5. Frontend sends an HTTPS `POST` request to the backend.
6. UI displays a loading state.
7. UI displays the returned Marathi translation.
8. UI displays remaining daily translations.
9. UI handles authentication, quota, timeout, and server errors clearly.

Use a configurable backend URL. Do not hard-code a local address such as `localhost` for the deployed build.

Do not remove existing crowdsourcing submission behavior.

The frontend must not contain:

- Cloud Run service-account credentials
- Firebase Admin credentials
- Private API keys
- Model-provider tokens

The Cloud Run URL is not a secret.

## CORS and request protection

Configure CORS to allow the actual GitHub Pages origin and any approved local development origin only.

Add:

- Empty-input validation
- Maximum input length
- Request timeout handling
- Duplicate-click protection
- Safe structured error handling
- No unrestricted debug responses

Do not log full user text by default. If request logging is needed, prefer metadata such as timestamp, user identifier hash or internal ID, character count, model version, status, and latency. Follow the project’s privacy requirements.

## Deployment requirements

Prepare Cloud Run deployment artifacts as needed:

- Backend dependency file
- Container configuration or Dockerfile
- Startup command
- Health check configuration
- Non-secret environment variables
- Service-account configuration using the runtime service account

Use the runtime service account for Firestore access. Do not require a downloaded service-account JSON file in the container.

Initial deployment settings should be conservative:

- CPU and memory sufficient for a 200M model
- Low maximum instance count for cost control
- Controlled concurrency while benchmarking CPU inference
- Request timeout long enough for cold starts
- Model loaded once per instance

Do not assume a free or always-on runtime. Document cold-start behavior and resource assumptions.

## Configuration

Use the repository’s existing configuration approach. If none exists, document non-secret configuration values such as:

```text
MODEL_ID=ai4bharat/indictrans2-en-indic-dist-200M
MODEL_VERSION=base-v1
SOURCE_LANGUAGE=eng_Latn
TARGET_LANGUAGE=mar_Deva
DAILY_TRANSLATION_LIMIT=20
MAX_INPUT_CHARACTERS=500
ALLOWED_ORIGIN=https://<github-pages-origin>
```

Provide a safe example configuration file without secrets. Do not commit real credentials.

## Testing requirements

Add or update tests for:

### Backend

- Health endpoint
- Valid authenticated translation request
- Missing token
- Invalid token
- Empty text
- Overlong text
- Quota below 20
- Quota exactly at 20
- Quota above 20
- Concurrent quota updates
- Model-not-ready behavior
- Structured error responses

### Frontend

- Authenticated request flow
- Token attachment
- Translation loading state
- Successful response rendering
- Remaining-quota rendering
- Unauthorized response
- Rate-limit response
- Timeout response
- Backend failure response
- No regression to crowdsourcing submission

### Manual end-to-end test

1. Sign in with test account A.
2. Translate one sentence.
3. Confirm Firestore usage count becomes 1.
4. Repeat until request 20.
5. Confirm request 21 returns a rate-limit response.
6. Sign in with test account B.
7. Confirm account B has a separate quota.
8. Test after backend inactivity to observe cold-start behavior.
9. Verify the deployed GitHub Pages app calls Cloud Run rather than legacy concatenation.

## Observability

Return or record, as appropriate:

- `modelVersion`
- Request status
- Inference latency
- Total API latency
- Input character count
- Cold-start or model-ready status
- Quota used and remaining

Do not expose internal errors, stack traces, credentials, or model filesystem paths.

## Acceptance criteria

The implementation is complete only when:

- The frontend no longer uses legacy concatenation for production translation.
- The deployed frontend successfully calls Cloud Run.
- Cloud Run loads the direct IndicTrans2 200M model without LoRA.
- The model is loaded once per instance, not once per request.
- Firebase ID tokens are verified server-side.
- Firestore quota updates are transactional.
- A user cannot make request 21 within the same UTC day through the normal API flow.
- A second authenticated user receives an independent quota.
- Existing crowdsourcing functionality still works.
- No secrets or model weights are committed.
- Health, error, quota, and timeout behavior are tested.
- The backend model configuration can later switch to a Thanjavur model without changing the public frontend contract.

## Implementation style

- Make the smallest safe changes.
- Preserve existing UI behavior and styling.
- Prefer named functions over complex inline logic.
- Keep model loading, authentication, quota, translation, and response formatting as separate modules or functions.
- Add concise comments only where behavior is non-obvious.
- Do not silently rewrite unrelated files.
- Before finalizing, summarize changed files, required environment variables, deployment commands, tests run, and any assumptions.

## Definition of done

Provide:

1. A backend API that serves direct IndicTrans2.
2. A frontend integration replacing legacy translation.
3. Firebase token verification.
4. Firestore transactional quota enforcement.
5. Deployment configuration for Cloud Run.
6. Tests and a manual verification checklist.
7. A short deployment README.
8. A clear list of any manual console configuration still required.