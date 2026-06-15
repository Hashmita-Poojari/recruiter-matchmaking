def generate_explanation(
    matched_skills,
    missing_skills,
    portfolio_score
):
    reasons = []

    if len(matched_skills) >= 3:
        reasons.append(
            "Strong skill match."
        )

    if portfolio_score >= 85:
        reasons.append(
            "Excellent portfolio quality."
        )

    if missing_skills:
        reasons.append(
            f"Missing: {', '.join(missing_skills)}"
        )

    return " ".join(reasons)