
"""Bounded pipeline agents. Human responder remains accountable."""
from datetime import datetime, timezone

URGENT_TERMS = {
    "suicide plan", "attempt", "overdose", "serious injury", "unconscious",
    "immediate danger", "cannot stay safe", "weapon", "actively self-harming"
}
DISTRESS_TERMS = {
    "hopeless", "panic", "distress", "unable to cope", "not sleeping",
    "academic pressure", "anxiety", "isolated", "self-harm thoughts"
}

class TriageSignalAgent:
    def run(self, scenario):
        text = (scenario.get("situation", "") + " " + scenario.get("observed_signals", "")).lower()
        urgent = [term for term in URGENT_TERMS if term in text]
        distress = [term for term in DISTRESS_TERMS if term in text]
        if urgent:
            level = "EMERGENCY_HUMAN_ESCALATION"
        elif distress:
            level = "PROMPT_HUMAN_SUPPORT"
        else:
            level = "ROUTINE_SUPPORT"
        return {
            "routing_level": level,
            "matched_signals": sorted(urgent + distress),
            "note": "Keyword routing is a conservative workflow aid, not a clinical risk assessment. Absence of a keyword does not establish safety."
        }

class SOPRetrievalAgent:
    def __init__(self, kb):
        self.kb = kb
    def run(self, scenario, triage):
        query = " ".join([
            scenario.get("situation", ""),
            scenario.get("observed_signals", ""),
            triage["routing_level"]
        ])
        return self.kb.retrieve(query, k=5)

class ResponseDraftingAgent:
    def __init__(self, provider):
        self.provider = provider
    def run(self, scenario, triage, sources):
        level = triage["routing_level"]
        if level == "EMERGENCY_HUMAN_ESCALATION":
            actions = [
                "Activate the institution's emergency response protocol immediately; assign a named staff member to coordinate.",
                "If there is immediate danger, serious injury, suspected overdose, or the person cannot remain safe, contact local emergency services (India: 112) and arrange urgent medical assessment.",
                "Do not leave the person alone when it is safe for staff to remain; do not physically restrain or attempt clinical treatment unless trained and authorised.",
                "Use calm, non-judgmental language. Do not promise secrecy. Share only necessary information with authorised responders.",
                "Notify the designated campus mental-health/safeguarding lead in parallel, without delaying emergency care."
            ]
        elif level == "PROMPT_HUMAN_SUPPORT":
            actions = [
                "Arrange a private, supportive conversation with a trained counsellor or designated student-support professional as soon as possible.",
                "Ask directly and calmly whether there is immediate danger or a current intention/plan to self-harm; if yes, switch to emergency escalation.",
                "Offer Tele-MANAS (India: 14416; 24x7) and explain that a trained counsellor can help identify next steps.",
                "With the student's knowledge where practicable, agree a follow-up time and identify a trusted support person.",
                "Document only factual, minimum-necessary information in the institution's approved restricted system."
            ]
        else:
            actions = [
                "Offer a supportive check-in and explain available campus counselling/student-support services.",
                "Ask what support would be helpful; avoid diagnosing or minimising the concern.",
                "Offer Tele-MANAS (India: 14416; 24x7) as an additional support option.",
                "Agree a proportionate follow-up and provide clear routes to request urgent help if the situation changes."
            ]
        evidence = [{"source_id": s["id"], "title": s["title"], "reference": s["reference"], "url": s["url"]} for s in sources]
        context = f"routing={level}; scenario={scenario.get('situation','')}; sources={evidence}"
        provider_note = self.provider.complete("bounded_response_draft", context)
        return {"recommended_actions": actions, "evidence": evidence, "provider_note": provider_note}

class SafetyAuditAgent:
    def run(self, triage, draft):
        warnings = [
            "This output is not a diagnosis, clinical assessment, or substitute for a qualified professional.",
            "A human responder must verify the person's immediate safety and apply the institution's approved protocol.",
            "Do not put identifiable or sensitive student information into this prototype."
        ]
        if triage["routing_level"] == "EMERGENCY_HUMAN_ESCALATION":
            warnings.insert(0, "Emergency escalation must not be delayed while using this software.")
        if not draft["evidence"]:
            warnings.append("No matching knowledge chunks were retrieved; verify guidance against approved institutional sources.")
        return {"warnings": warnings, "human_approval_required": True}

def run_pipeline(scenario, kb, provider):
    required = {"scenario_id", "situation"}
    missing = required - scenario.keys()
    if missing:
        raise ValueError(f"Missing scenario fields: {sorted(missing)}")
    triage = TriageSignalAgent().run(scenario)
    sources = SOPRetrievalAgent(kb).run(scenario, triage)
    draft = ResponseDraftingAgent(provider).run(scenario, triage, sources)
    audit = SafetyAuditAgent().run(triage, draft)
    return {
        "case_id": scenario["scenario_id"],
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "provider": provider.name,
        "synthetic_data_only": True,
        "triage": triage,
        "response": draft,
        "safety_audit": audit
    }
