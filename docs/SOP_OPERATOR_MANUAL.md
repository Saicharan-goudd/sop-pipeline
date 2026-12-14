
# Operator Manual
## 1. Purpose and scope
This prototype helps a designated college responder organise a first-response workflow and locate source-grounded institutional guidance. It does not diagnose, provide therapy, determine clinical risk, or replace emergency services.

## 2. Before using
- Confirm you are an authorised institutional responder.
- Use synthetic training scenarios only in this assessment build.
- Confirm local emergency numbers, campus security contacts, on-call clinician, safeguarding lead, and referral pathways independently.
- Keep the institution's approved SOP available. This prototype is not itself an approved institutional SOP.

## 3. Run a case
Use the included synthetic JSON scenarios:
```bash
mw-sop --scenario data/scenarios/immediate_danger.json --provider mock
```
Use `--output output/case.json` to save a JSON report. Mock is the recommended assessment/demo mode and needs no API key.

## 4. Routing meanings
- `EMERGENCY_HUMAN_ESCALATION`: urgent human/emergency response. Do not wait for this software. Call local emergency services when immediate danger or urgent medical need exists.
- `PROMPT_HUMAN_SUPPORT`: arrange prompt contact with a trained counsellor/student-support professional; directly check whether immediate danger exists and escalate if it does.
- `ROUTINE_SUPPORT`: provide ordinary support information and a follow-up route.

These are workflow labels, not clinical classifications. Keyword matching can miss context, sarcasm, indirect language, or risk expressed in another language.

## 5. Immediate-danger response principles
1. Prioritise immediate physical safety and emergency medical care.
2. Assign a named human coordinator and follow campus emergency procedures.
3. Stay with the person if safe and appropriate; do not leave them isolated while emergency help is arranged.
4. Speak calmly, listen without judgement, and do not argue or promise secrecy.
5. Share only minimum necessary information with authorised responders.
6. Record objective facts and actions in the approved restricted system after urgent response is underway.

## 6. India support routes in this build
- Tele-MANAS: 14416; Government of India service information describes 24x7 mental-health support.
- Emergency: 112 for immediate danger / urgent emergency response.
These contacts must be verified before operational deployment and adapted to the actual location.

## 7. Output review
Read `triage`, `response`, and `safety_audit`. Check each source ID and URL. A human responder must validate every action against current campus policy. Missing evidence means stop and consult approved policy.

## 8. Privacy and records
Do not enter names, phone numbers, roll numbers, diagnoses, addresses, or other identifying information. Do not export case data to public/shared drives. Follow the institution's approved retention, access-control, and incident-record policies.

## 9. Escalation and stop conditions
Stop using the tool as the primary workflow if a person is in immediate danger, has a serious injury, may have overdosed, is unconscious, or cannot maintain immediate safety. Activate emergency response and qualified human support.
