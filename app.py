import streamlit as st
import pandas as pd

from modules.lesson_planner import generate_lesson_plan
from modules.assessment import generate_quiz
from modules.analytics import analyze_student_performance
from modules.personalization import generate_intervention_plan
from modules.translator import translate_content
from modules.complete_class import generate_complete_class
from modules.resources import generate_teaching_resource
from modules.resource_generator import generate_teaching_resources
from modules.ai_service import generate_ai_response

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "student_data" not in st.session_state:
    st.session_state.student_data = None

if "analysis" not in st.session_state:
    st.session_state.analysis = None
# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="EduGenie AI",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🎓 EduGenie AI")
st.subheader("Intelligent Teacher Empowerment Assistant")

st.write(
    "AI-powered support for lesson planning, assessments, "
    "student performance analysis, and personalized learning."
)

st.divider()
# --------------------------------------------------
# LESSON PLANNER
# --------------------------------------------------

st.markdown("## 📚 AI Lesson Plan Generator")

st.write(
    "Create a structured lesson plan based on your "
    "subject, class, topic, duration, and difficulty level."
)

col1, col2 = st.columns(2)

with col1:

    subject = st.text_input(
        "📖 Subject",
        placeholder="Example: Python Programming"
    )

    class_name = st.text_input(
        "🎓 Class",
        placeholder="Example: B.Tech 2nd Year"
    )

    topic = st.text_input(
        "💡 Topic",
        placeholder="Example: Python Functions"
    )

with col2:

    duration = st.number_input(
        "⏱️ Duration (minutes)",
        min_value=15,
        max_value=180,
        value=60,
        step=15
    )

    difficulty = st.selectbox(
        "📊 Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )


st.write("")


if st.button(
    "✨ Generate Lesson Plan",
    use_container_width=True
):

    if not subject or not class_name or not topic:

        st.warning(
            "Please enter the subject, class, and topic."
        )

    else:

        with st.spinner("Creating your lesson plan..."):

            try:

                lesson_plan = generate_ai_response(
                    f"Create a detailed, structured lesson plan for a teacher.\n\n"
                    f"Subject: {subject}\n"
                    f"Class / Grade: {class_name}\n"
                    f"Topic: {topic}\n"
                    f"Duration: {duration} minutes\n"
                    f"Difficulty Level: {difficulty}\n\n"
                    f"Include: learning objectives, lesson structure with timings, "
                    f"teaching activities, assessment strategy, and homework."
                )

                st.success("✅ Lesson plan created successfully!")

                st.markdown(lesson_plan)

            except RuntimeError as e:

                st.error(f"⚠️ Configuration error: {e}")

            except Exception as e:

                st.error(
                    f"⚠️ Could not generate lesson plan: {e}"
                )


st.divider()


# --------------------------------------------------
# QUIZ GENERATOR
# --------------------------------------------------

st.divider()

st.markdown("## 📝 AI Quiz Generator")

st.write(
    "Create a customized assessment based on your "
    "subject, topic, difficulty, and question type."
)

col1, col2 = st.columns(2)

with col1:

    quiz_subject = st.text_input(
        "📖 Quiz Subject",
        placeholder="Example: Python Programming",
        key="quiz_subject"
    )

    quiz_class = st.text_input(
        "🎓 Quiz Class",
        placeholder="Example: B.Tech 2nd Year",
        key="quiz_class"
    )

    quiz_topic = st.text_input(
        "💡 Quiz Topic",
        placeholder="Example: Python Functions",
        key="quiz_topic"
    )

with col2:

    num_questions = st.number_input(
        "🔢 Number of Questions",
        min_value=1,
        max_value=20,
        value=5,
        step=1
    )

    quiz_difficulty = st.selectbox(
        "📊 Difficulty",
        ["Beginner", "Intermediate", "Advanced"],
        key="quiz_difficulty"
    )

    question_type = st.selectbox(
        "❓ Question Type",
        [
            "Multiple Choice",
            "True / False",
            "Short Answer"
        ]
    )


if st.button(
    "✨ Generate Quiz",
    use_container_width=True
):

    if not quiz_subject or not quiz_class or not quiz_topic:

        st.warning(
            "Please enter the subject, class, and topic."
        )

    else:

        with st.spinner("Creating your quiz..."):

            try:

                quiz = generate_ai_response(
                    f"Create a {question_type} quiz for a teacher to use in class.\n\n"
                    f"Subject: {quiz_subject}\n"
                    f"Class / Grade: {quiz_class}\n"
                    f"Topic: {quiz_topic}\n"
                    f"Number of Questions: {int(num_questions)}\n"
                    f"Difficulty Level: {quiz_difficulty}\n"
                    f"Question Type: {question_type}\n\n"
                    f"Generate exactly {int(num_questions)} {question_type} questions "
                    f"with correct answers clearly marked. "
                    f"Number each question. Format answers after each question."
                )

                st.success("✅ Quiz generated successfully!")

                st.markdown(quiz)

            except RuntimeError as e:

                st.error(f"⚠️ Configuration error: {e}")

            except Exception as e:

                st.error(
                    f"⚠️ Could not generate quiz: {e}"
                )

# --------------------------------------------------
# STUDENT PERFORMANCE ANALYZER
# --------------------------------------------------

st.divider()

st.markdown("## 📊 Student Performance Analyzer")

st.write(
    "Upload a CSV file containing student marks to identify "
    "performance trends, weak topics, and students who may "
    "need additional support."
)

uploaded_file = st.file_uploader(
    "📂 Upload Student Marks CSV",
    type=["csv"],
    key="student_marks_upload"
)

st.caption(
    "CSV format: Student, followed by subject or topic scores."
)


# --------------------------------------------------
# LOAD CSV
# --------------------------------------------------

if uploaded_file is not None:

    try:

        student_data = pd.read_csv(uploaded_file)

        if student_data.shape[1] < 2:

            st.error(
                "The CSV must contain a Student column "
                "and at least one score column."
            )

        else:

            # Store data permanently during Streamlit session
            st.session_state.student_data = student_data

    except Exception as e:

        st.error(
            f"Unable to read the CSV file: {e}"
        )


# --------------------------------------------------
# DISPLAY DATA FROM SESSION STATE
# --------------------------------------------------

if st.session_state.student_data is not None:

    student_data = st.session_state.student_data

    st.markdown("### 📄 Uploaded Data")

    st.dataframe(
        student_data,
        use_container_width=True
    )

    # ------------------------------------------
    # ANALYZE BUTTON
    # ------------------------------------------

    if st.button(
        "🔍 Analyze Performance",
        use_container_width=True,
        key="analyze_performance"
    ):

        with st.spinner(
            "Analyzing student performance..."
        ):

            result = analyze_student_performance(
                student_data
            )

            # Store analysis in session state
            st.session_state.analysis = result

        st.success(
            "✅ Performance analysis completed!"
        )


# --------------------------------------------------
# DISPLAY ANALYSIS
# --------------------------------------------------

if st.session_state.analysis is not None:

    analysis = st.session_state.analysis

    # ------------------------------------------
    # CLASS OVERVIEW
    # ------------------------------------------

    st.markdown("### 📈 Class Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Class Average",
            f"{analysis['class_average']:.1f}%"
        )

    with col2:

        st.metric(
            "Students",
            len(analysis["data"])
        )

    with col3:

        st.metric(
            "At Risk",
            len(analysis["at_risk_students"])
        )

    with col4:

        st.metric(
            "Weakest Topic",
            analysis["weakest_topic"]
        )

    # ------------------------------------------
    # TOPIC PERFORMANCE
    # ------------------------------------------

    st.markdown("### 📚 Topic Performance")

    topic_display = (
        analysis["topic_averages"]
        .round(1)
        .reset_index()
    )

    topic_display.columns = [
        "Topic",
        "Average Score"
    ]

    st.dataframe(
        topic_display,
        use_container_width=True
    )

    # ------------------------------------------
    # AT-RISK STUDENTS
    # ------------------------------------------

    st.markdown(
        "### ⚠️ Students Needing Attention"
    )

    at_risk = analysis["at_risk_students"]

    if len(at_risk) == 0:

        st.success(
            "🎉 No students are currently below "
            "the intervention threshold."
        )

    else:

        st.dataframe(
            at_risk,
            use_container_width=True
        )

        st.warning(
            f"{len(at_risk)} student(s) may benefit "
            "from additional support."
        )

    # ------------------------------------------
    # RECOMMENDATIONS
    # ------------------------------------------

    st.markdown(
        "### 🎯 Recommended Teacher Actions"
    )

    for recommendation in analysis["recommendations"]:

        st.info(
            f"💡 {recommendation}"
        )


# --------------------------------------------------
# PERSONALIZED INTERVENTION ASSISTANT
# --------------------------------------------------

st.divider()

st.markdown(
    "## 🎯 Personalized Intervention Assistant"
)

st.write(
    "Select a student to generate a personalized "
    "learning intervention plan based on their performance."
)


# Only show selector after analysis exists
if st.session_state.analysis is not None:

    analyzed_data = st.session_state.analysis["data"]

    # ------------------------------------------
    # Student names
    # ------------------------------------------

    student_names = (
        analyzed_data.iloc[:, 0]
        .astype(str)
        .tolist()
    )

    selected_student = st.selectbox(
        "👤 Select Student",
        student_names,
        key="selected_student"
    )

    # ------------------------------------------
    # Generate intervention
    # ------------------------------------------

    if st.button(
        "🎯 Generate Intervention Plan",
        use_container_width=True,
        key="generate_intervention"
    ):

        student_row = analyzed_data[
            analyzed_data.iloc[:, 0].astype(str)
            == selected_student
        ].iloc[0]

        student_scores = student_row.to_dict()

        intervention = generate_intervention_plan(
            selected_student,
            student_scores
        )

        # Store intervention in session
        st.session_state.intervention = intervention
        st.session_state.intervention_scores = student_scores

        # ------------------------------------------
        # AI-POWERED RECOMMENDATIONS
        # ------------------------------------------

        scores_summary = ", ".join(
            f"{k}: {v}"
            for k, v in student_scores.items()
            if k not in ("Student", "Average")
        )

        weak_topics_str = (
            ", ".join(intervention["weak_topics"])
            if intervention["weak_topics"]
            else "None identified"
        )

        with st.spinner(
            "🤖 Generating AI-powered recommendations..."
        ):

            try:

                ai_plan = generate_ai_response(
                    f"You are an expert educational advisor. "
                    f"Generate a detailed personalized intervention plan "
                    f"for the following student.\n\n"
                    f"Student: {selected_student}\n"
                    f"Average Score: {intervention['average']:.1f}%\n"
                    f"Priority Level: {intervention['priority']}\n"
                    f"Subject Scores: {scores_summary}\n"
                    f"Weak Topics: {weak_topics_str}\n\n"
                    f"Please provide:\n"
                    f"1. Identified learning gaps\n"
                    f"2. Recommended topics to revise\n"
                    f"3. Specific learning activities and resources\n"
                    f"4. A short weekly study plan\n"
                    f"5. Suggested teacher intervention actions"
                )

                st.session_state.intervention_ai = ai_plan

            except RuntimeError as e:

                st.session_state.intervention_ai = None
                st.error(f"⚠️ Configuration error: {e}")

            except Exception as e:

                st.session_state.intervention_ai = None
                st.error(
                    f"⚠️ Could not generate AI recommendations: {e}"
                )


# --------------------------------------------------
# DISPLAY INTERVENTION
# --------------------------------------------------

if "intervention" in st.session_state:

    intervention = st.session_state.intervention

    student_scores = st.session_state.intervention_scores

    st.success(
        f"✅ Personalized plan created for "
        f"{intervention['student']}"
    )

    # ------------------------------------------
    # STUDENT PROFILE
    # ------------------------------------------

    st.markdown("### 👤 Student Profile")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Student",
            intervention["student"]
        )

    with col2:

        st.metric(
            "Average Score",
            f"{intervention['average']:.1f}%"
        )

    with col3:

        st.metric(
            "Priority",
            intervention["priority"]
        )

    # ------------------------------------------
    # WEAK AREAS
    # ------------------------------------------

    st.markdown(
        "### 🔴 Areas Needing Attention"
    )

    if intervention["weak_topics"]:

        for topic in intervention["weak_topics"]:

            score = float(student_scores[topic])

            st.warning(
                f"**{topic}** — {score:.0f}%"
            )

    else:

        st.success(
            "🎉 No major weak areas detected."
        )

    # ------------------------------------------
    # RECOMMENDATIONS
    # ------------------------------------------

    st.markdown(
        "### 🎯 Recommended Intervention"
    )

    for recommendation in intervention[
        "recommendations"
    ]:

        st.info(
            f"💡 {recommendation}"
        )

    # ------------------------------------------
    # LEARNING STRATEGY
    # ------------------------------------------

    st.markdown(
        "### 📚 Personalized Learning Strategy"
    )

    st.success(
        intervention["learning_strategy"]
    )

    # ------------------------------------------
    # AI RECOMMENDATIONS
    # ------------------------------------------

    if st.session_state.get("intervention_ai"):

        st.markdown(
            "### 🤖 AI-Powered Recommendations"
        )

        st.markdown(st.session_state.intervention_ai)

else:

    if st.session_state.analysis is None:

        st.info(
            "📂 Upload and analyze a student marks CSV "
            "above to generate personalized intervention plans."
        )

# --------------------------------------------------
# MULTILINGUAL LEARNING SUPPORT
# --------------------------------------------------

st.divider()

st.markdown(
    "## 🌍 Multilingual Learning Support"
)

st.write(
    "Convert educational content into regional languages "
    "to make learning more accessible and inclusive."
)

# --------------------------------------------------
# INPUT CONTENT
# --------------------------------------------------

learning_content = st.text_area(
    "📝 Enter Learning Content",
    placeholder=(
        "Example: Python is a high-level programming "
        "language used for developing applications."
    ),
    height=150,
    key="learning_content"
)

# --------------------------------------------------
# LANGUAGE SELECTION
# --------------------------------------------------

language = st.selectbox(
    "🌐 Select Language",
    [
        "Telugu",
        "Hindi",
        "Tamil",
        "Kannada",
        "Malayalam",
        "English"
    ],
    key="translation_language"
)

# --------------------------------------------------
# TRANSLATE BUTTON
# --------------------------------------------------

if st.button(
    "🌍 Generate Multilingual Content",
    use_container_width=True,
    key="translate_content"
):

    if not learning_content.strip():

        st.warning(
            "⚠️ Please enter some learning content first."
        )

    else:

        with st.spinner(
            "Generating multilingual learning content..."
        ):

            try:

                translated_content = generate_ai_response(
                    f"You are an expert educational translator.\n\n"
                    f"Translate the following educational content into "
                    f"{language}. Preserve all educational meaning, "
                    f"formatting, headings, numbered lists, questions, "
                    f"and answer choices exactly as structured. "
                    f"Use clear, student-friendly language appropriate "
                    f"for a classroom setting.\n\n"
                    f"Content to translate:\n{learning_content}"
                )

                st.success(
                    "✅ Multilingual content generated!"
                )

                st.markdown(
                    "### 📖 Generated Learning Content"
                )

                st.info(translated_content)

            except RuntimeError as e:

                st.error(f"⚠️ Configuration error: {e}")

            except Exception as e:

                st.error(
                    f"⚠️ Could not generate translation: {e}"
                )

# --------------------------------------------------
# COMPLETE CLASS GENERATOR
# --------------------------------------------------

st.divider()

st.markdown("## 🚀 Generate Complete Class")

st.write(
    "Create a complete teaching package including a lesson plan, "
    "quiz, assignment, homework, and learning objectives in one click."
)

col1, col2 = st.columns(2)

with col1:

    complete_subject = st.text_input(
        "📚 Subject",
        placeholder="Example: Computer Science"
    )

    complete_class = st.text_input(
        "🎓 Class / Grade",
        placeholder="Example: B.Tech 2nd Year"
    )

    complete_topic = st.text_input(
        "📖 Topic",
        placeholder="Example: Python Functions"
    )

with col2:

    complete_duration = st.selectbox(
        "⏱️ Class Duration",
        [
            "30 minutes",
            "45 minutes",
            "60 minutes",
            "90 minutes"
        ]
    )

    complete_difficulty = st.selectbox(
    "📊 Difficulty Level",
    [
        "Easy",
        "Medium",
        "Hard"
    ],
    key="complete_difficulty"
    )

    complete_language = st.selectbox(
        "🌐 Language",
        [
            "English",
            "Telugu",
            "Hindi",
            "Tamil",
            "Kannada"
        ]
    )


if st.button(
    "🚀 Generate Complete Class",
    use_container_width=True,
    key="generate_complete_class"
):

    if not complete_subject.strip():

        st.warning("Please enter the subject.")

    elif not complete_class.strip():

        st.warning("Please enter the class/grade.")

    elif not complete_topic.strip():

        st.warning("Please enter the topic.")

    else:

        with st.spinner(
            "🤖 EduGenie is preparing your complete class..."
        ):

            complete_class_data = generate_complete_class(
                complete_subject,
                complete_class,
                complete_topic,
                complete_duration,
                complete_difficulty,
                complete_language
            )

        st.session_state.complete_class = complete_class_data

        st.success(
            "✅ Complete teaching package generated!"
        )


# --------------------------------------------------
# DISPLAY COMPLETE CLASS
# --------------------------------------------------

if "complete_class" in st.session_state:

    complete_data = st.session_state.complete_class

    st.markdown("## 📦 Complete Teaching Package")

    # ------------------------------------------
    # CLASS SUMMARY
    # ------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Subject",
            complete_data["subject"]
        )

    with col2:
        st.metric(
            "Class",
            complete_data["class_level"]
        )

    with col3:
        st.metric(
            "Duration",
            complete_data["duration"]
        )

    with col4:
        st.metric(
            "Difficulty",
            complete_data["difficulty"]
        )

    # ------------------------------------------
    # LEARNING OBJECTIVES
    # ------------------------------------------

    st.markdown("### 🎯 Learning Objectives")

    for objective in complete_data["objectives"]:

        st.info(
            f"🎯 {objective}"
        )

    # ------------------------------------------
    # LESSON PLAN
    # ------------------------------------------

    st.markdown("### 📘 Lesson Plan")

    for section, content in complete_data["lesson_plan"].items():

        with st.expander(section):

            st.write(content)

    # ------------------------------------------
    # QUIZ
    # ------------------------------------------

    st.markdown("### 📝 Assessment")

    for index, question in enumerate(
        complete_data["quiz"],
        start=1
    ):

        st.write(
            f"**Q{index}. {question['question']}**"
        )

        st.caption(
            f"Question Type: {question['type']}"
        )

    # ------------------------------------------
    # ASSIGNMENT
    # ------------------------------------------

    st.markdown("### 📄 Assignment")

    st.info(
        complete_data["assignment"]
    )

    # ------------------------------------------
    # HOMEWORK
    # ------------------------------------------

    st.markdown("### 🏠 Homework")

    st.info(
        complete_data["homework"]
    )

    # ------------------------------------------
    # LANGUAGE SUPPORT
    # ------------------------------------------

    st.markdown("### 🌐 Language Support")

    st.success(
        complete_data["language_note"]
    )

    # --------------------------------------------------
# TEACHER DASHBOARD
# --------------------------------------------------

st.divider()

st.markdown("## 👩‍🏫 Teacher Dashboard")

st.write(
    "Get a quick overview of class performance, student progress, "
    "and areas that require attention."
)

# --------------------------------------------------
# DASHBOARD DATA
# --------------------------------------------------

if st.session_state.analysis is not None:

    dashboard_analysis = st.session_state.analysis

    dashboard_data = dashboard_analysis["data"]

    # --------------------------------------------------
    # KEY METRICS
    # --------------------------------------------------

    st.markdown("### 📊 Class Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "👨‍🎓 Total Students",
            len(dashboard_data)
        )

    with col2:
        st.metric(
            "📈 Class Average",
            f"{dashboard_analysis['class_average']:.1f}%"
        )

    with col3:
        st.metric(
            "⚠️ At Risk Students",
            len(dashboard_analysis["at_risk_students"])
        )

    with col4:
        st.metric(
            "📚 Weakest Topic",
            dashboard_analysis["weakest_topic"]
        )

    # --------------------------------------------------
    # TOPIC PERFORMANCE
    # --------------------------------------------------

    st.markdown("### 📚 Topic-wise Performance")

    topic_averages = dashboard_analysis["topic_averages"]

    st.bar_chart(
        topic_averages
    )

    # --------------------------------------------------
    # STUDENT PERFORMANCE
    # --------------------------------------------------

    st.markdown("### 👨‍🎓 Student Performance")

    student_names = dashboard_data.iloc[:, 0].astype(str)

    score_data = dashboard_data.iloc[:, 1:].apply(
        pd.to_numeric,
        errors="coerce"
    )

    student_averages = score_data.mean(axis=1)

    student_performance = pd.DataFrame({
        "Student": student_names,
        "Average Score": student_averages
    })

    st.dataframe(
        student_performance,
        use_container_width=True
    )

    # --------------------------------------------------
    # STUDENT PERFORMANCE CHART
    # --------------------------------------------------

    st.markdown("### 📈 Student Average Scores")

    chart_data = student_performance.set_index(
        "Student"
    )

    st.bar_chart(
        chart_data
    )

    # --------------------------------------------------
    # AT-RISK STUDENTS
    # --------------------------------------------------

    st.markdown("### ⚠️ Students Requiring Attention")

    at_risk_students = dashboard_analysis[
        "at_risk_students"
    ]

    if len(at_risk_students) > 0:

        st.warning(
            f"⚠️ {len(at_risk_students)} student(s) "
            "may require additional support."
        )

        st.dataframe(
            at_risk_students,
            use_container_width=True
        )

    else:

        st.success(
            "🎉 No students currently require intervention."
        )

    # --------------------------------------------------
    # TEACHER ACTIONS
    # --------------------------------------------------

    st.markdown("### 🎯 Suggested Teacher Actions")

    weakest_topic = dashboard_analysis["weakest_topic"]

    st.info(
        f"💡 Focus the next revision session on **{weakest_topic}**."
    )

    st.info(
        "💡 Generate additional practice questions "
        "for students who are below the intervention threshold."
    )

    st.info(
        "💡 Use the Personalized Intervention Assistant "
        "to create individual learning plans."
    )

else:

    st.info(
        "📂 Upload and analyze a student marks CSV above "
        "to activate the Teacher Dashboard."
    )

# --------------------------------------------------
# AI TEACHING RESOURCE GENERATOR
# --------------------------------------------------

st.divider()

st.markdown(
    "## 🧰 AI Teaching Resource Generator"
)

st.write(
    "Create ready-to-use worksheets, classroom activities, "
    "discussion questions, and homework for your students."
)

# --------------------------------------------------
# INPUTS
# --------------------------------------------------

resource_col1, resource_col2 = st.columns(2)

with resource_col1:

    resource_subject = st.text_input(
        "📚 Subject",
        placeholder="Example: Computer Science",
        key="resource_subject"
    )

    resource_topic = st.text_input(
        "📖 Topic",
        placeholder="Example: Python Functions",
        key="resource_topic"
    )

    resource_class = st.text_input(
        "🎓 Class / Level",
        placeholder="Example: B.Tech 2nd Year",
        key="resource_class"
    )

with resource_col2:

    resource_type = st.selectbox(
        "📝 Resource Type",
        [
            "Worksheet",
            "Classroom Activity",
            "Discussion Questions",
            "Homework"
        ],
        key="resource_type"
    )

    resource_difficulty = st.selectbox(
        "📊 Difficulty Level",
        [
            "Easy",
            "Medium",
            "Hard"
        ],
        key="resource_difficulty"
    )

# --------------------------------------------------
# GENERATE BUTTON
# --------------------------------------------------

if st.button(
    "🧰 Generate Teaching Resource",
    use_container_width=True,
    key="generate_teaching_resource"
):

    if not resource_subject.strip():

        st.warning(
            "⚠️ Please enter a subject."
        )

    elif not resource_topic.strip():

        st.warning(
            "⚠️ Please enter a topic."
        )

    elif not resource_class.strip():

        st.warning(
            "⚠️ Please enter the class or level."
        )

    else:

        with st.spinner(
            "🤖 Creating teaching resource..."
        ):

            resource_result = generate_teaching_resources(
                resource_subject,
                resource_topic,
                resource_class,
                resource_type,
                resource_difficulty
            )

        # Store result in session state
        st.session_state.resource_result = resource_result

        st.success(
            "✅ Teaching resource generated!"
        )


# --------------------------------------------------
# DISPLAY GENERATED RESOURCE
# --------------------------------------------------

if "resource_result" in st.session_state:

    resource = st.session_state.resource_result

    st.markdown(
        "### 📦 Generated Teaching Resource"
    )

    # ------------------------------------------
    # RESOURCE INFORMATION
    # ------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Subject",
            resource["subject"]
        )

    with col2:

        st.metric(
            "Topic",
            resource["topic"]
        )

    with col3:

        st.metric(
            "Difficulty",
            resource["difficulty"]
        )

    # ------------------------------------------
    # RESOURCE CONTENT
    # ------------------------------------------

    st.markdown(
        f"### 📝 {resource['resource_type']}"
    )

    for index, item in enumerate(
        resource["resources"],
        start=1
    ):

        st.info(
            f"**{index}.** {item}"
        )

    # ------------------------------------------
    # TEACHER TIP
    # ------------------------------------------

    st.markdown(
        "### 👩‍🏫 Teacher Tip"
    )

    st.success(
        f"Use this {resource['resource_type'].lower()} "
        f"to reinforce student understanding of "
        f"**{resource['topic']}**."
    )


# --------------------------------------------------
# ASK EDUGENIE AI
# --------------------------------------------------

st.divider()

st.markdown("## 🤖 Ask EduGenie AI")

st.write(
    "Ask EduGenie any teaching question — lesson ideas, "
    "explanations, activity suggestions, or anything else "
    "you need help with."
)

ask_question = st.text_area(
    "📝 Your Question or Request",
    placeholder=(
        "Example: Give me 5 creative classroom activities "
        "for teaching recursion to beginners."
    ),
    height=120,
    key="ask_edugenie_input"
)

if st.button(
    "✨ Ask EduGenie",
    use_container_width=True,
    key="ask_edugenie_button"
):

    if not ask_question.strip():

        st.warning(
            "⚠️ Please enter a question or request first."
        )

    else:

        with st.spinner("🤖 EduGenie is thinking..."):

            try:

                ai_response = generate_ai_response(ask_question)

                st.session_state.ask_edugenie_response = ai_response

            except RuntimeError as e:

                st.error(f"⚠️ Configuration error: {e}")

            except Exception as e:

                st.error(
                    f"⚠️ Something went wrong while contacting "
                    f"the AI service: {e}"
                )


# --------------------------------------------------
# DISPLAY AI RESPONSE
# --------------------------------------------------

if "ask_edugenie_response" in st.session_state:

    st.markdown("### 💡 EduGenie's Response")

    with st.container():

        st.markdown(st.session_state.ask_edugenie_response)
