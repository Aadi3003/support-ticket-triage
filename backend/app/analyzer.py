import re
from app.config import (
    CATEGORY_KEYWORDS,
    URGENCY_KEYWORDS,
    SEVERITY_KEYWORDS,
    SECURITY_KEYWORDS,
)


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def extract_keywords(message: str) -> list[str]:
    text = normalize_text(message)
    found_keywords = set()

    all_keywords = []
    for keywords in CATEGORY_KEYWORDS.values():
        all_keywords.extend(keywords)

    all_keywords.extend(URGENCY_KEYWORDS)
    all_keywords.extend(SECURITY_KEYWORDS)

    for keyword in all_keywords:
        if keyword in text:
            found_keywords.add(keyword)

    return sorted(found_keywords)


def classify_ticket(message: str) -> dict:
    text = normalize_text(message)

    category_scores = {
        "Billing": 0,
        "Technical": 0,
        "Account": 0,
        "Feature Request": 0,
        "Other": 0,
    }

    signals = []
    matched_keywords = set()

    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                category_scores[category] += 1
                matched_keywords.add(keyword)
                signals.append(f"{category.lower()}_keyword:{keyword}")

    urgency_found = False
    for keyword in URGENCY_KEYWORDS:
        if keyword in text:
            urgency_found = True
            matched_keywords.add(keyword)
            signals.append(f"urgency_keyword:{keyword}")

    severity_hits = 0
    for keyword in SEVERITY_KEYWORDS:
        if keyword in text:
            severity_hits += 1
            matched_keywords.add(keyword)
            signals.append(f"severity_keyword:{keyword}")

    security_hits = 0
    for keyword in SECURITY_KEYWORDS:
        if keyword in text:
            security_hits += 1
            matched_keywords.add(keyword)
            signals.append(f"security_keyword:{keyword}")

    best_category = max(category_scores, key=category_scores.get)
    if category_scores[best_category] == 0:
        best_category = "Other"

    # Custom rule: security escalation
    if security_hits > 0:
        signals.append("custom_rule:security_escalation")
        if best_category == "Other":
            best_category = "Account"

    priority_score = 0

    if best_category in ["Billing", "Technical", "Account"]:
        priority_score += 1

    if urgency_found:
        priority_score += 2

    priority_score += min(severity_hits, 2)

    if security_hits > 0:
        priority_score += 2

    if priority_score >= 5:
        priority = "P0"
    elif priority_score >= 3:
        priority = "P1"
    elif priority_score >= 2:
        priority = "P2"
    else:
        priority = "P3"

    total_matches = len(matched_keywords)
    confidence = min(0.95, 0.35 + (total_matches * 0.1))
    confidence = round(confidence, 2)

    return {
        "category": best_category,
        "priority": priority,
        "urgency": urgency_found,
        "confidence": confidence,
        "keywords": sorted(matched_keywords),
        "signals": signals,
    }