from app.services.scoring_engine import calculate_final_score

score = calculate_final_score(
    skill_score=75,
    portfolio_score=90,
    similarity_score=80
)

print("Final Score:", score)