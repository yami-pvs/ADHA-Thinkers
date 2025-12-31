def calculate_level(readiness):
    if readiness < 30:
        return "Beginner"
    elif readiness < 60:
        return "Explorer"
    elif readiness < 85:
        return "Intermediate"
    else:
        return "Job‑Ready"


def update_streak(previous_streak):
    if previous_streak is None:
        return 1
    return previous_streak + 1
def update_completed_skills(completed_skills, new_skills):
    for skill in new_skills:
        if skill not in completed_skills:
            completed_skills.append(skill)
    return completed_skills

