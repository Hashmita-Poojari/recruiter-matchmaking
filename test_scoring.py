from app.services.scoring_engine import calculate_skill_match

student_skills = [
    "Python",
    "AWS",
    "SQL"
]

required_skills = [
    "Python",
    "AWS",
    "Docker",
    "SQL"
]

score, matched, missing = calculate_skill_match(
    student_skills,
    required_skills
)

print("Score:", score)
print("Matched:", matched)
print("Missing:", missing)