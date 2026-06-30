import json
import random

from resume_score import calculate_resume_score
from roadmap import get_roadmap


with open("ideas.json", "r") as file:
    projects = json.load(file)


def get_recommendations(language, skill, interest, goal):

    matches = []

    for project in projects:

        score = 0

        if project["language"].lower() == language.lower():
            score += 1

        if project["skill"].lower() == skill.lower():
            score += 1

        if project["interest"].lower() == interest.lower():
            score += 1

        if project["goal"].lower() == goal.lower():
            score += 1

        if score >= 3:

            resume = calculate_resume_score(project)

            project["resume_score"] = resume["score"]
            project["rating"] = resume["rating"]

            project["roadmap"] = get_roadmap(
    language,
    project["interest"]
)

            matches.append(project)

    if len(matches) == 0:

        project = random.choice(projects)

        resume = calculate_resume_score(project)

        project["resume_score"] = resume["score"]
        project["rating"] = resume["rating"]

        project["roadmap"] = get_roadmap(
            project["interest"]
        )

        return [project]

    matches.sort(
        key=lambda x: x["resume_score"],
        reverse=True
    )

    return matches[:5]