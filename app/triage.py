from dataclasses import asdict, dataclass
import re


@dataclass(frozen=True)
class TriageResult:
    priority: str
    score: int
    route: str
    reasons: list[str]
    summary: str


RULES = {
    "outage": (35, "incident-response", ("outage", "offline", "unavailable", "down")),
    "security": (50, "security", ("breach", "leak", "unauthorized", "credential", "fraud")),
    "payment": (20, "billing", ("payment", "charged", "invoice", "refund")),
    "access": (18, "identity", ("login", "sign in", "locked", "password")),
    "urgency": (12, "general", ("urgent", "asap", "immediately", "production")),
}


def _sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]


def _contains_term(text: str, term: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(term)}(?!\w)", text) is not None


def triage_message(message: str) -> dict:
    clean = " ".join(message.split())
    if len(clean) < 12:
        raise ValueError("message_too_short")

    lowered = clean.lower()
    score = 10
    reasons: list[str] = []
    route_scores: dict[str, int] = {}

    for label, (weight, route, terms) in RULES.items():
        matches = [term for term in terms if _contains_term(lowered, term)]
        if not matches:
            continue
        score += weight
        route_scores[route] = route_scores.get(route, 0) + weight
        reasons.append(f"{label}: {', '.join(matches)}")

    score = min(score, 100)
    priority = "critical" if score >= 70 else "high" if score >= 40 else "normal"
    route = max(route_scores, key=route_scores.get) if route_scores else "customer-success"
    first_sentence = _sentences(clean)[0]
    summary = first_sentence if len(first_sentence) <= 130 else f"{first_sentence[:127]}..."

    result = TriageResult(
        priority=priority,
        score=score,
        route=route,
        reasons=reasons or ["No high-risk operational keywords detected"],
        summary=summary,
    )
    return asdict(result)
