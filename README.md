
# Mental Wellness Crisis Response SOP Pipeline
**Technical assessment submission | Python + retrieval + multi-agent workflow**

> Safety boundary: this is an administrative decision-support prototype for trained college responders. It is not a diagnostic tool, therapist, emergency dispatch system, or substitute for local institutional policy or qualified clinical judgement. It must never autonomously decide that a person is safe.

## What is included
- Deterministic mock LLM provider (default; no credentials/network required).
- Optional OpenAI-compatible provider (requires `OPENAI_API_KEY` and `OPENAI_MODEL`).
- Local retrieval over a small, source-attributed knowledge base (RAG).
- Four bounded agents: triage signal extraction, SOP retrieval, response drafting, and safety/audit review.
- CLI, synthetic scenarios, JSON output, operator/developer manuals, test suite, source register.
- AI disclosure folder with a manifest and a transcript-capture checklist.

## Quick start (Python 3.10+)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e .
mw-sop --scenario data/scenarios/immediate_danger.json --provider mock
```
Or without installing:
```bash
python -m src.mw_sop.cli --scenario data/scenarios/immediate_danger.json --provider mock
```

Run tests:
```bash
python -m unittest discover -s tests -v
```

Optional LLM mode:
```bash
pip install -e ".[llm]"
# Set OPENAI_API_KEY and OPENAI_MODEL in your environment.
mw-sop --scenario data/scenarios/distress.json --provider openai
```
Mock mode is the acceptance baseline. It is deterministic and does not call a model or the internet.

## Example
```bash
mw-sop --scenario data/scenarios/distress.json --provider mock --output output/case.json
```

## Important limitations / deployment gates
1. All scenarios are synthetic. Never enter identifiable student/patient data.
2. The prototype deliberately avoids diagnosis, risk scores, or promises of confidentiality.
3. Immediate danger, injury, suspected overdose, or inability to maintain immediate safety requires human emergency escalation; do not wait for AI output.
4. Replace generic role labels and contact placeholders with institution-approved, verified contacts before operational use.
5. Have the institution's legal counsel, safeguarding lead, and qualified mental-health professionals validate the SOP and jurisdiction-specific duties.
6. Verify all cited source pages and current contact details before each deployment. The source register records the exact cited provision/section and access date.

## Architecture
`CLI -> Scenario validator -> Triage signal agent -> RAG retriever -> Response drafting agent -> Safety/audit agent -> JSON + human-readable output`

The agents are sequential and bounded, not autonomous planners. They cannot contact people, dispatch emergency services, or make clinical decisions. Retrieval returns source IDs and quotations/snippets; generated recommendations must remain within retrieved policy.

## Assessment design decisions
- Audience: designated college responder / student-support coordinator.
- Jurisdictional baseline: India; institution-specific policy takes precedence where lawful.
- Triage: conservative rule-based routing; no numeric risk score.
- Knowledge retrieval: transparent keyword scoring with source IDs; no vector DB dependency.
- Mock provider: fixed templates and deterministic output.
- Output: recommended actions, escalation level, limitations, and evidence trace.
