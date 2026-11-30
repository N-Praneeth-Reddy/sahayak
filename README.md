# Sahayak — voice-first government services demo

Sahayak helps users ask about fictional farmer payments, pension applications and a fictional senior-support age criterion. It is **not affiliated with any government**, cannot access real records, and does not determine actual eligibility. Never enter real personal information.

## Quick start (Docker)

Install Docker Desktop (Compose v2) and use Chrome or Edge on localhost. From the repository root:

```sh
docker compose up --build
```

Open http://localhost:8000. The Dockerfile builds the React/Vite UI and serves it through FastAPI on one origin. Build requires internet access to npm, PyPI and container registries. No API key is required for default operation. Copy `.env.example` to `.env` only to change configuration. Never commit `.env`.

## Run without Docker

Python 3.12 recommended; Node 22 for React.

```sh
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --port 8000
```

In a second terminal:

```sh
cd frontend
npm install
npm run dev
```

Open the Vite URL (usually http://localhost:5173). The Vite proxy forwards API calls to FastAPI. To run a simpler no-Node UI, open http://localhost:8000 instead. If LangGraph cannot be installed but FastAPI, httpx and uvicorn are already present, the backend automatically runs the equivalent local workflow. This is an explicit fallback, not a claim that LangGraph is running. `/health` reports the actual engine.

## Environment variables

| Variable | Default | Purpose |
|---|---|---|
| ENABLE_GEMINI | false | Explicit opt-in to send unrecognized initial requests to Gemini for intent classification |
| GEMINI_API_KEY | empty | Server-side Google Gemini credential; required only for opt-in |
| GEMINI_MODEL | gemini-2.5-flash | Configurable model name; check access and availability in your account |
| DEMO_API_FAILURE | false | Simulates service lookup failure for the walkthrough |

Gemini is an optional HTTP integration, not a source of payment or eligibility facts. Only allowlisted intent labels are accepted. Network or parsing failures revert to local clarification. No API key is exposed to the frontend. Cloud classification may incur costs; leave disabled for offline testing. No live Gemini request has been verified in this environment.

## Voice and Wispr Flow

1. Select English, Telugu or Hindi. Click the microphone and grant permission. Speak a short request; review and submit the transcript. Browser speech recognition can require internet access and may send audio to the browser's speech provider. Some browsers lack native speech recognition.
2. Alternatively, install Wispr Flow separately, focus the standard conversation input and dictate using your configured shortcut. Review the inserted text and submit. The app processes it exactly like typed input. There is no Wispr SDK or direct API integration. Desktop dictation compatibility must be verified on your device.
3. Responses are spoken if the operating system/browser provides a matching language voice. Text is always displayed. On a missing voice or denied microphone permission, the interface offers a fallback rather than inventing a transcript.
4. For background noise or low confidence, repeat in a quieter location or correct the transcript. This app does not implement dedicated acoustic noise suppression, voice wake words or automatic spoken-language switching. Script detection and limited code-mixed intent matching are implemented; selected language controls native speech recognition.

To comply with the hackathon's development workflow, actually use Wispr Flow to dictate coding instructions and demonstrate that usage in your walkthrough. Do not claim it was used until you have done so. Confirm participant-specific requirements in your dashboard.

## Demo script

| Say or type | Next step | Expected |
|---|---|---|
| Naaku Rythu Bharosa payment vachinda? | F101, then yes | Paid, fictional ₹6000 |
| Na pension status check cheyyi | P102, then avunu | Pending |
| किसान भुगतान | F१०२, then हाँ | Pending |
| Scheme eligibility | 65 | Fictional age criterion met |
| Farmer payment | F999, then yes | Record not found |
| F101 | no, F102, yes | Corrected reference, pending |

## Architecture

React or offline static UI → browser STT / Wispr dictation → FastAPI `/api/chat` → per-session server state → LangGraph classify node → service node → deterministic mock lookup and localized response → result card and browser TTS. When LangGraph is unavailable the same two node functions execute sequentially. The mock service is an in-process read-only repository, with a REST demo reference endpoint; it is not a separate government API. Five original fictional records were retained from the previous MVP. No persistent database is necessary; sessions are bounded in memory (1000), reset on restart, and intended for a single-process local demo. There is no authentication or production multi-tenant security.

API: `GET /health`, `POST /api/chat` (`session_id` UUID, `text` max 500 characters, `language` en/te/hi), `POST /api/reset`, `GET /api/demo/records`, `/docs`. Confirmation is required before status lookup. Privacy checks are best-effort pattern matching, not a general PII detector. No transcript persistence in the backend; access logs may record request metadata.

## Testing

```sh
pip install pytest
python -m pytest -q
cd frontend
npm test
npm run build
```

Run the Docker command and verify `/health` reports `langgraph`. Test the three service journeys, reference corrections, mic denial, speech playback in all three languages, Wispr dictation, mixed accents, network interruption, and mobile layout. Verify the build before publishing. See `VERIFICATION.md` for results obtained during generation.

## Publishing checklist

- Create a public GitHub repository, initialize git, commit source (not `.env`) and push using your own authorized account.
- Verify fresh clone and `docker compose up --build` on a machine with Docker and network access.
- Record a real video of the working app and actual Wispr Flow usage; upload publicly to YouTube.
- Prepare idea deck with problem, solution, market assumptions, downstream dependency costs/availability, rollout and go-to-market. See `SUBMISSION.md` for a draft outline and script.
- Confirm the assigned Round 2 prompt and submit the required links before the actual dashboard deadline.

This is a hackathon MVP, not a production government-service platform. Deployment is optional; if deployed, HTTPS, authentication, rate limiting, data handling policies and appropriate integrations are needed. Docker binds localhost by default.
