from app.services.explanation_service import generate_explanation

text = generate_explanation(
    matched_skills=["python", "aws", "sql"],
    missing_skills=["docker"],
    portfolio_score=90
)

print(text)