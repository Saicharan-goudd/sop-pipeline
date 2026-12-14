
# Technical Design and Assessment Rationale
## Chapter plan for the institutional SOP
| ID | Chapter | Objective | Key contents | Dependencies |
|---|---|---|---|---|
| C01 | Governance, scope and definitions | Define authority and boundaries | Roles, scope, terms, non-clinical responder limits, review cycle | Institutional policy |
| C02 | Prevention and early identification | Make help easy to access | Awareness, referral routes, staff training, student support centre | UGC student-wellbeing guidance |
| C03 | Initial disclosure and supportive engagement | Standardise first contact | Listen, validate, privacy limits, non-judgmental language, factual notes | C01, C02 |
| C04 | Immediate danger and emergency escalation | Prioritise life safety | Red flags, emergency call, campus coordination, urgent medical care | C01, C03, local emergency plan |
| C05 | Prompt support and referral | Connect students to qualified care | Counselling, Tele-MANAS, consent-aware referral, follow-up | C02, C03 |
| C06 | Safeguarding, privacy and records | Protect rights and information | Minimum-necessary records, access restrictions, lawful disclosure, retention | Applicable law, institutional policy |
| C07 | Follow-up, reintegration and continuity | Avoid abandonment after first contact | Check-in ownership, academic support referral, continuity plan | C05, C06 |
| C08 | Training, audit and continuous improvement | Maintain readiness | Drills, incident review, metrics, version control, annual review | All chapters |

## Roles
- **First-contact staff / faculty / resident advisor:** listen, identify immediate danger indicators, activate protocol; not a clinician.
- **Duty coordinator:** coordinates response and records operational actions.
- **Qualified counsellor / mental-health professional:** performs professional assessment and care within scope.
- **Campus security / emergency services:** physical safety and emergency response.
- **Safeguarding / student-welfare lead:** policy oversight, appropriate notifications, follow-up coordination.
- **AI pipeline:** retrieves sources and drafts checklists only; has no authority to make decisions or contact anyone.

## Workflow
1. Receive concern; do not promise absolute confidentiality.
2. Check immediate danger using plain, direct, non-leading questions by a trained human.
3. If immediate danger/urgent medical need: emergency services + campus emergency protocol now.
4. If not immediate: connect promptly to trained support and offer Tele-MANAS.
5. Agree follow-up and responsible owner.
6. Document factual minimum-necessary details in approved system.
7. Review and improve policy without exposing identities.

## Retrieval-augmented generation
The local knowledge base contains UGC guidance, the Mental Healthcare Act 2017, Tele-MANAS official service/emergency pages, and the ERSS 112 portal. The retriever ranks chunks by token overlap and returns source IDs, title, reference, and URL. Generated response templates remain constrained and do not invent law.

## Evaluation rubric (100 points)
| Area | Points | Acceptance evidence |
|---|---:|---|
| SOP architecture and chapter plan | 15 | Eight linked chapters, objectives, dependencies |
| Roles and workflow design | 10 | Clear human accountability and escalation |
| RAG and source traceability | 5 | Local retrieval, source IDs, references, URLs |
| Agent decomposition | 15 | Four bounded agents with explicit contracts |
| Python implementation and CLI | 15 | Runnable package, validation, JSON output |
| Deterministic mock mode | 10 | No credentials/network; repeatable output |
| Safety, privacy and ethics | 15 | Synthetic-only, no diagnosis, emergency-first, human review |
| Manuals and testing | 10 | Operator/developer manuals and test suite |
| AI disclosure and reproducibility | 5 | Transcript exports and shareable links supplied by applicant |
| **Total** | **100** | |

## Test plan
- Emergency language routes to human emergency escalation.
- Distress language routes to prompt support.
- Neutral information request routes to routine support.
- Each output includes synthetic-data and human-approval flags.
- Source traceability is present where matching chunks are found.
- Mock provider works without API credentials.
