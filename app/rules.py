from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ClassificationResult:
    priority: str
    category: str
    team: str
    confidence: float


CATEGORY_KEYWORDS = {
    "BILLING": [
        "billing",
        "invoice",
        "charge",
        "payment",
        "refund",
        "subscription",
        "plan",
        "credit card",
    ],
    "TECHNICAL": [
        "error",
        "bug",
        "issue",
        "crash",
        "timeout",
        "slow",
        "latency",
        "server",
        "api",
        "500",
        "exception",
        "stacktrace",
        "down",
        "outage",
        "login failed",
    ],
    "ACCOUNT": [
        "account",
        "password",
        "reset",
        "email",
        "verification",
        "signup",
        "sign up",
        "login",
        "profile",
        "username",
        "two factor",
        "2fa",
    ],
}

PRIORITY_KEYWORDS = {
    "HIGH": [
        "urgent",
        "immediately",
        "asap",
        "down",
        "outage",
        "cannot access",
        "can't access",
        "security",
        "payment failed",
        "production",
    ],
    "MEDIUM": [
        "error",
        "bug",
        "issue",
        "failed",
        "slow",
        "problem",
        "unable",
        "degraded",
    ],
}

TEAM_LABELS = {
    "BILLING": "Billing",
    "TECHNICAL": "Technical",
    "ACCOUNT": "Account",
    "OTHER": "General",
}


def _score_keywords(text: str, keywords: list[str]) -> int:
    score = 0
    for keyword in keywords:
        if keyword in text:
            score += 1
    return score


def classify_ticket(title: str, description: str) -> ClassificationResult:
    combined = f"{title} {description}".lower()

    # Category scoring
    category_scores = {
        category: _score_keywords(combined, keywords)
        for category, keywords in CATEGORY_KEYWORDS.items()
    }
    best_category = max(category_scores, key=category_scores.get)
    if category_scores[best_category] == 0:
        best_category = "OTHER"

    # Priority scoring
    priority = "LOW"
    for level in ("HIGH", "MEDIUM"):
        if _score_keywords(combined, PRIORITY_KEYWORDS[level]) > 0:
            priority = level
            break

    confidence = 0.6
    if best_category != "OTHER":
        confidence = 0.75 + min(category_scores[best_category], 3) * 0.05

    team = TEAM_LABELS.get(best_category, "General")

    return ClassificationResult(
        priority=priority,
        category=best_category,
        team=team,
        confidence=round(min(confidence, 0.95), 2),
    )
