# Submission companion (draft, not published)

## Idea deck outline
1. Sahayak — voice-first access to government information; demonstration is fictional.
2. Problem — text-heavy portals, language barriers and dependency on intermediaries for routine status checks.
3. Users — farmers, senior citizens and people with limited digital literacy; initial Telugu/Hindi focus.
4. Solution — ask, confirm, retrieve, speak; no payment or identity actions.
5. Demo — F101 welfare, P102 pension, age 65 criterion, correction and failure.
6. Addressable market — use verified Census and official scheme beneficiary figures before submission; avoid adding overlapping populations. Planning scenario: 10 communities × 100 participating users = 1,000 potential pilot participants (assumption, not validated demand).
7. Architecture — React, FastAPI, LangGraph, optional Gemini, read-only mock repository, browser voice and external Wispr dictation.
8. Dependencies — browser STT/TTS support, network, optional Gemini quota and cost, Wispr desktop availability, future authorized government data access. No paid API needed for default demo; browser/provider policies still apply.
9. Rollout — local assisted pilot with community organizations, evaluate real language usability; only expand after official data access and security review. Potential distribution via service centers and NGO partnerships, not existing agreements.
10. Impact — targets: 80% unaided task completion, under 3 min routine inquiry, accuracy checked against fixture/authorized source, 70% preference for voice. Real status accuracy must be treated as a release gate; no validated impact yet.

## Walkthrough script (3–5 minutes)
- Show the actual repository and `docker compose up --build` command; open `/health` to show the active workflow.
- Explain the rural access problem and visible demo disclaimer.
- Set Telugu, use native microphone or Wispr Flow to dictate a farmer status inquiry. Confirm F101, show the fictional result and spoken output if available.
- Demonstrate pension P102 with mixed Telugu/English, then the fictional age criterion.
- Correct a reference and demonstrate an unavailable record. Explain that the optional model cannot invent status values.
- Show actual Wispr Flow dictation into the builder or application (do not fabricate evidence), README, test output and dependency limitations.
- Close with the pilot plan, verified-data dependency and impact targets.

Public GitHub and YouTube links remain for the participant to create. This companion is not a completed PowerPoint or recorded video.
