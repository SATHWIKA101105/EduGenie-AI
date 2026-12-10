# --------------------------------------------------
# PERSONALIZED INTERVENTION MODULE
# --------------------------------------------------

import pandas as pd


def generate_intervention_plan(student_name, student_scores):

    # --------------------------------------------------
    # CLEAN SCORE DATA
    # --------------------------------------------------

    scores = {}

    for topic, score in student_scores.items():

        # Ignore non-score fields
        if topic in ["Student", "Average"]:
            continue

        try:
            numeric_score = float(score)
            scores[topic] = numeric_score

        except (ValueError, TypeError):
            continue

    # --------------------------------------------------
    # SAFETY CHECK
    # --------------------------------------------------

    if not scores:
        return {
            "student": student_name,
            "average": 0,
            "priority": "Low",
            "weak_topics": [],
            "recommendations": [
                "No valid subject scores were found."
            ],
            "learning_strategy": (
                "Please upload a CSV containing numeric "
                "scores for each subject."
            )
        }

    # --------------------------------------------------
    # CALCULATE AVERAGE
    # --------------------------------------------------

    average = sum(scores.values()) / len(scores)

    # --------------------------------------------------
    # FIND WEAK TOPICS
    # --------------------------------------------------

    weak_topics = [
        topic
        for topic, score in scores.items()
        if score < 60
    ]

    # Sort weakest topics first
    weak_topics = sorted(
        weak_topics,
        key=lambda topic: scores[topic]
    )

    # --------------------------------------------------
    # DETERMINE PRIORITY
    # --------------------------------------------------

    if average < 50:
        priority = "High"

    elif average < 70:
        priority = "Medium"

    else:
        priority = "Low"

    # --------------------------------------------------
    # GENERATE RECOMMENDATIONS
    # --------------------------------------------------

    recommendations = []

    for topic in weak_topics:

        score = scores[topic]

        if score < 40:

            recommendations.append(
                f"Provide intensive support and fundamental "
                f"practice in {topic}."
            )

        elif score < 60:

            recommendations.append(
                f"Provide additional practice and revision "
                f"in {topic}."
            )

    # If no weak topics
    if not recommendations:

        recommendations.append(
            "Continue regular practice and monitor "
            "performance for further improvement."
        )

    # --------------------------------------------------
    # PERSONALIZED LEARNING STRATEGY
    # --------------------------------------------------

    if priority == "High":

        learning_strategy = (
            "Follow a structured learning plan with "
            "short daily practice sessions, concept "
            "revision, worked examples, and frequent "
            "low-stakes assessments."
        )

    elif priority == "Medium":

        learning_strategy = (
            "Focus on weak concepts through targeted "
            "practice, revision exercises, and weekly "
            "progress checks."
        )

    else:

        learning_strategy = (
            "Maintain consistent practice while working "
            "on advanced concepts and application-based "
            "problems."
        )

    # --------------------------------------------------
    # RETURN INTERVENTION PLAN
    # --------------------------------------------------

    return {
        "student": student_name,
        "average": average,
        "priority": priority,
        "weak_topics": weak_topics,
        "recommendations": recommendations,
        "learning_strategy": learning_strategy
    }