import pandas as pd


def analyze_student_performance(df, pass_mark=50):
    """
    Analyze student performance from a DataFrame.

    Expected format:
    Student,Python,DBMS,Java,Networks
    Aarav,85,72,91,88
    Priya,42,78,55,61
    """

    # Make a copy so the original data is not modified
    data = df.copy()

    # First column is treated as the student name
    student_column = data.columns[0]

    # All remaining columns are treated as subjects/topics
    score_columns = list(data.columns[1:])

    # Convert scores to numeric values
    for column in score_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    # Remove rows where all scores are missing
    data = data.dropna(subset=score_columns, how="all")

    # Calculate each student's average
    data["Average"] = data[score_columns].mean(axis=1)

    # Identify students needing attention
    at_risk_students = data[data["Average"] < pass_mark]

    # Calculate average for every topic
    topic_averages = data[score_columns].mean().sort_values()

    # Weakest topic
    weakest_topic = topic_averages.index[0]

    # Strongest topic
    strongest_topic = topic_averages.index[-1]

    # Overall class average
    class_average = data["Average"].mean()

    # Create recommendations
    recommendations = []

    if class_average < 50:
        recommendations.append(
            "The class needs additional foundational instruction "
            "and revision activities."
        )
    elif class_average < 70:
        recommendations.append(
            "Provide targeted revision and additional practice "
            "for difficult topics."
        )
    else:
        recommendations.append(
            "Class performance is generally good. Provide "
            "advanced activities to strengthen learning."
        )

    recommendations.append(
        f"Focus additional practice on the weakest topic: {weakest_topic}."
    )

    if len(at_risk_students) > 0:
        recommendations.append(
            "Provide personalized support and follow-up assessments "
            "for students below the pass threshold."
        )

    return {
        "data": data,
        "class_average": class_average,
        "at_risk_students": at_risk_students,
        "topic_averages": topic_averages,
        "weakest_topic": weakest_topic,
        "strongest_topic": strongest_topic,
        "recommendations": recommendations,
    }