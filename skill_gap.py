def analyze_skill_gap(user_skills, required_skills):
    user_skills = set([s.strip().lower() for s in user_skills])
    required_skills = set([s.lower() for s in required_skills])

    missing_skills = list(required_skills - user_skills)

    readiness = int(
        (len(required_skills) - len(missing_skills)) / len(required_skills) * 100
    )

    return missing_skills, readiness
