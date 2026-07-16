from app.enums import Severity
from app.schemas import BriefDecodeResult, Risk


def build_fake_result(brief_text: str) -> BriefDecodeResult:
    lowered = brief_text.lower()

    goals = ["Understand and address the core request in the brief"]
    deliverables = ["Structured summary of the request"]
    constraints: list[str] = []
    risks: list[Risk] = []
    clarifying_questions: list[str] = []

    if "budget" in lowered:
        constraints.append("Limited budget")
    if "week" in lowered or "deadline" in lowered:
        constraints.append("Tight timeline")
        risks.append(
            Risk(
                risk="Timeline may be too aggressive",
                severity=Severity.medium,
                reason="An explicit deadline was mentioned in the brief",
            )
        )
    if "email" in lowered:
        goals.append("Capture emails from visitors")
        deliverables.append("Email capture form")
    if "seo" in lowered:
        deliverables.append("Basic SEO setup")
    if "pricing" in lowered:
        deliverables.append("Pricing teaser section")
    if "copy" in lowered:
        deliverables.append("Copy suggestions")

    if not constraints:
        clarifying_questions.append("What is the budget and timeline for this request?")
    if not risks:
        risks.append(
            Risk(
                risk="Requirements may be incomplete",
                severity=Severity.low,
                reason="No explicit constraints were provided in the brief",
            )
        )

    summary = brief_text.strip().split(".")[0][:200] or "Client brief"

    return BriefDecodeResult(
        summary=summary,
        goals=goals,
        deliverables=deliverables,
        constraints=constraints or ["No explicit constraints provided"],
        risks=risks,
        clarifying_questions=clarifying_questions or ["Any additional context to share?"],
        recommended_next_action=(
            "Review the extracted goals and constraints with the client before starting."
        ),
    )
