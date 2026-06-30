def calculate_resume_score(project):

    score = 5

    libraries = project["libraries"].lower()

    if "tensorflow" in libraries:
        score += 2

    if "opencv" in libraries:
        score += 2

    if "flask" in libraries:
        score += 1

    if "pandas" in libraries:
        score += 1

    if "numpy" in libraries:
        score += 1

    difficulty = project["difficulty"].lower()

    if difficulty == "medium":
        score += 1

    elif difficulty == "hard":
        score += 2

    if score > 10:
        score = 10

    if score >= 9:
        rating = "Excellent"

    elif score >= 7:
        rating = "Very Good"

    elif score >= 5:
        rating = "Good"

    else:
        rating = "Average"

    return {
        "score": score,
        "rating": rating
    }