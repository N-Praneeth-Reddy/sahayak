# Verification report

## Environment

| Item | Value |
|---|---|
| OS | Windows (host machine) |
| Python | 3.13.2 |
| Node | 22.14.0 |
| npm | 10.9.2 |
| LangGraph | 1.0.3 |

---

## ✅ All checks passed on host machine (2026-11-30)

### Backend — 19/19 passed
```
python -m pytest tests/ -v
```
```
tests/test_api.py::test_payment                     PASSED
tests/test_api.py::test_pension                     PASSED
tests/test_api.py::test_hindi                       PASSED
tests/test_api.py::test_scheme                      PASSED
tests/test_api.py::test_correction                  PASSED
tests/test_api.py::test_invalid                     PASSED
tests/test_api.py::test_cross_service               PASSED
tests/test_api.py::test_isolation                   PASSED
tests/test_api.py::test_privacy                     PASSED
tests/test_api.py::test_failure                     PASSED
tests/test_api.py::test_reset                       PASSED
tests/test_api.py::test_input_validation            PASSED
tests/test_api.py::test_gemini_failure              PASSED
tests/test_api.py::test_health                      PASSED
tests/test_api.py::test_ambiguous_reference         PASSED
tests/test_api.py::test_unrecognized_confirmation   PASSED
tests/test_api.py::test_static                      PASSED
tests/test_api.py::test_model_cannot_supply_status  PASSED
tests/test_api.py::test_privacy_preserves_no_lookup PASSED

19 passed in 5.76s
```

### JavaScript voice helpers — 4/4 passed
```
node --test src/voice.test.js
```
```
ok 1 - exact locale preferred
ok 2 - no unrelated voice
ok 3 - normalizes dictated spaces
ok 4 - permission failure actionable
# pass 4 / fail 0
```

### React / Vite production build — passed
```
cd frontend && npm run build
```
```
dist/index.html                   0.42 kB │ gzip:  0.29 kB
dist/assets/index-CR2fvOYs.css    3.36 kB │ gzip:  1.25 kB
dist/assets/index-CbAhTWlw.js   149.30 kB │ gzip: 49.19 kB
✓ built in 752ms
```

### LangGraph runtime — confirmed live
```python
from backend.engine import compiled
# compiled is not None → True
```

### Live server health check — passed
```
GET http://localhost:8000/health
→ {"status":"ok","workflow":"langgraph","demo":true}
```
`workflow: "langgraph"` confirms the actual LangGraph graph is executing, not the local fallback.

```
GET http://localhost:8000/api/demo/records
→ {"demo":true,"references":["F101","F102","P101","P102","P103"]}
```

---

## Remaining items (require your device / account)

| Item | Blocker |
|---|---|
| Docker Compose build | Requires Docker Desktop running |
| Native microphone & browser STT | Hardware / browser permission |
| Telugu and Hindi TTS playback | Device voice pack availability |
| Wispr Flow dictation | Wispr desktop app installed |
| Gemini live API calls | Real `GEMINI_API_KEY` and network |
| Public GitHub repository | Participant GitHub account |
| YouTube walkthrough video | Recording + upload |
| Hackathon dashboard submission | Participant login |

---

No claims of production readiness or real government integration are made.
All demo records are explicitly fictional.
