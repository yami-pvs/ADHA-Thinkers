def get_learning_recommendations(missing_skills, resources):
    recommendations = []

    for skill in missing_skills:
        key = skill.lower().strip()   # 🔥 THIS LINE IS CRITICAL
        if key in resources:
            recommendations.append({
                "skill": skill,
                "title": resources[key]["title"],
                "type": resources[key]["type"],
                "link": resources[key]["link"]
            })

    return recommendations
