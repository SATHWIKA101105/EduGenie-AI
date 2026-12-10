# --------------------------------------------------
# COMPLETE CLASS GENERATOR
# --------------------------------------------------

def generate_complete_class(
    subject,
    class_level,
    topic,
    duration,
    difficulty,
    language
):

    # Learning objectives
    objectives = [
        f"Understand the basic concepts of {topic}.",
        f"Explain the important principles of {topic}.",
        f"Apply the concepts of {topic} using examples.",
        f"Demonstrate understanding through assessment."
    ]

    # Lesson structure
    lesson_plan = {
        "Introduction": f"Introduce {topic} and explain its importance.",
        "Concept Explanation": (
            f"Explain the fundamental concepts of {topic} "
            f"using simple examples."
        ),
        "Class Activity": (
            f"Conduct a practical classroom activity related to {topic}."
        ),
        "Discussion": (
            f"Ask students questions about {topic} "
            f"and encourage classroom discussion."
        ),
        "Assessment": (
            f"Conduct a short assessment to evaluate understanding of {topic}."
        )
    }

    # Quiz
    quiz = [
        {
            "question": f"What is the main purpose of {topic}?",
            "type": "MCQ"
        },
        {
            "question": f"Explain one important concept related to {topic}.",
            "type": "Short Answer"
        },
        {
            "question": f"Give one real-world example of {topic}.",
            "type": "Application"
        }
    ]

    # Assignment
    assignment = (
        f"Prepare a short assignment explaining {topic}. "
        f"Include definitions, examples, and one real-world application."
    )

    # Homework
    homework = (
        f"Revise {topic} and solve three practice questions "
        f"based on the concepts discussed in class."
    )

    # Multilingual note
    if language.lower() != "english":
        language_note = (
            f"The generated learning material should be provided "
            f"in {language} using simple student-friendly language."
        )
    else:
        language_note = (
            "Content is prepared in English using "
            "student-friendly language."
        )

    return {
        "subject": subject,
        "class_level": class_level,
        "topic": topic,
        "duration": duration,
        "difficulty": difficulty,
        "language": language,
        "objectives": objectives,
        "lesson_plan": lesson_plan,
        "quiz": quiz,
        "assignment": assignment,
        "homework": homework,
        "language_note": language_note
    }