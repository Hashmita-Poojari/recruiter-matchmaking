def calculate_skill_match(
    student_skills,
    required_skills
):
    student_set = {
        skill.lower().strip()
        for skill in student_skills
    }

    required_set = {
        skill.lower().strip()
        for skill in required_skills
    }

    matched = list(
        student_set & required_set
    )

    missing = list(
        required_set - student_set
    )

    if len(required_set) == 0:
        score = 0
    else:
        score = (
            len(matched)
            / len(required_set)
        ) * 100

    return score, matched, missing


def calculate_final_score(
    skill_score,
    portfolio_score,
    similarity_score
):
    final_score = (
        skill_score * 0.40 +
        portfolio_score * 0.35 +
        similarity_score * 0.25
    )

    return round(final_score, 2)