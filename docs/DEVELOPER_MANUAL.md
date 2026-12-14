
# Developer Manual
## Architecture
- `cli.py`: command-line interface, scenario loading, provider selection, JSON output.
- `providers.py`: provider contract; deterministic `MockProvider` and optional OpenAI adapter.
- `knowledge.py`: transparent local keyword retrieval; each chunk includes source identity, reference, and URL.
- `agents.py`: bounded sequential agents for signal extraction, retrieval, response drafting, and safety audit.
- `data/knowledge_base.json`: small source-grounded retrieval corpus.
- `data/scenarios/`: synthetic examples only.

## Agent contracts
1. **TriageSignalAgent** extracts exact configured phrases and selects one of three workflow routes. It does not calculate a probability or diagnose.
2. **SOPRetrievalAgent** retrieves up to five chunks by token overlap and returns source metadata.
3. **ResponseDraftingAgent** maps route to fixed safety-oriented action templates. Provider output is diagnostic metadata only; it does not control actions.
4. **SafetyAuditAgent** adds limitations and requires human approval.

## RAG design
The assessment prototype uses local, deterministic lexical retrieval. Query and chunk text are tokenised; overlap count ranks candidates. This is intentionally explainable and dependency-light. It is not semantic retrieval and may miss synonyms. A production extension could use embeddings, but must preserve source-level provenance, versioning, and a human-verifiable citation trail.

## Provider interface
A provider implements `complete(task, context) -> str`. The mock provider is deterministic and default. The optional OpenAI provider reads credentials from environment variables and uses temperature 0. Do not hard-code API keys. Never send real personal data to an external provider.

## Safety controls
- Synthetic-data-only marker in every output.
- No diagnosis or numeric risk score.
- Emergency route includes explicit instruction not to delay escalation.
- Human approval is always required.
- Sources are returned with exact identifiers and URLs.
- LLM response is not allowed to alter routing or action templates.

## Tests
Run:
```bash
python -m unittest discover -s tests -v
```
Add tests for multilingual phrasing, false negatives, malformed scenarios, stale sources, provider failure, and prompt-injection attempts before any real-world pilot.

## Known limitations and future work
- Keyword rules are not validated clinical instruments and have false positives/negatives.
- Source corpus is intentionally small; institutional policy is not included.
- No authentication, access control, encrypted storage, audit server, or deployment hardening.
- No integration with emergency dispatch, campus systems, calendars, or clinical records.
- Legal applicability and campus-specific safeguarding obligations require professional review.
