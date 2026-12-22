
import os
import streamlit as st
from dotenv import load_dotenv

from config import APP_NAME, APP_VERSION
from modules.resume_analyzer import (
    extract_resume_text,
    analyze_resume
)
from modules.skill_gap import (
    CAREER_SKILLS,
    detect_skills,
    calculate_readiness
)
from modules.learning_path import generate_learning_path
from modules.learning_hub import get_lesson
from modules.career_tutor import get_career_tutor_response
from modules.mock_interview import (
    generate_interview_question,
    evaluate_interview_answer
)
from modules.career_eligibility import assess_career_eligibility
from modules.progress_dashboard import (
    calculate_progress,
    get_progress_message
)
from database.auth_ui import render_auth_page
from database.auth import sign_out
load_dotenv()

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "resume_text": "",
    "resume_name": "",
    "missing_skills": [],
    "matched_skills": [],
    "career_goal": "",
    "learning_path": [],
    "completed_skills": [],
    "readiness": 0,
    "quiz_results": {},
    "tutor_messages": [],
    "interview_question_number": 0,
    "interview_current_question": "",
    "interview_history": [],
    "interview_finished": False,
    "career_eligibility_result": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- AUTHENTICATION CHECK ----------------

if "auth_user" not in st.session_state:
    render_auth_page()
    st.stop()

# ---------------- RESTORE SAVED USER DATA ----------------

user = st.session_state.auth_user

if not st.session_state.get("profile_loaded", False):

    try:
        from database.db_service import (
            get_resume_analyses,
            get_latest_skill_assessment,
            get_learning_progress,
            get_quiz_attempts,
            get_interview_history,
            get_eligibility_reports
        )

        client = st.session_state.supabase_client

        # Restore resume analysis history
        resume_records = get_resume_analyses(client, user)
        st.session_state.saved_resume_analyses = resume_records

        if resume_records:
            latest_resume = resume_records[0]
            st.session_state.resume_name = latest_resume.get(
                "resume_name", ""
            )
            analysis_data = latest_resume.get("analysis") or {}

            if isinstance(analysis_data, dict):
                st.session_state.saved_resume_analysis = analysis_data.get(
                    "text", ""
                )

                st.session_state.resume_text = analysis_data.get(
                    "resume_text", ""
                )
            else:
                st.session_state.saved_resume_analysis = analysis_data
                st.session_state.resume_text = ""
        # Restore latest skill assessment
        assessment = get_latest_skill_assessment(client, user)

        if assessment:
            st.session_state.career_goal = assessment.get(
                "career_goal", ""
            )
            st.session_state.matched_skills = (
                assessment.get("matched_skills") or []
            )
            st.session_state.missing_skills = (
                assessment.get("missing_skills") or []
            )
            st.session_state.readiness = assessment.get(
                "readiness", 0
            )

        # Restore learning progress
        progress_records = get_learning_progress(client, user)

        st.session_state.completed_skills = [
            item["skill_name"]
            for item in progress_records
            if item.get("completed")
        ]

        # Restore quiz results
        quiz_records = get_quiz_attempts(client, user)

        st.session_state.quiz_results = {}

        for item in quiz_records:
            skill = item["skill_name"]

            if skill not in st.session_state.quiz_results:
                st.session_state.quiz_results[skill] = {
                    "answer": "",
                    "correct": item["is_correct"]
                }

        # Restore interview history
        interview_records = get_interview_history(client, user)

        st.session_state.interview_history = [
            {
                "question": item["question"],
                "answer": item["answer"],
                "feedback": item["feedback"]
            }
            for item in reversed(interview_records)
        ]

        # Restore latest eligibility report
        eligibility_records = get_eligibility_reports(client, user)

        if eligibility_records:
            st.session_state.career_eligibility_result = (
                eligibility_records[0]["report"]
            )

        st.session_state.profile_loaded = True

    except Exception as error:
        st.warning(f"Could not restore saved data: {error}")


# ---------------- USER SIDEBAR ----------------

st.sidebar.success(
    f"Logged in: {user.email}"
)

if st.sidebar.button("Logout", use_container_width=True):
    try:
        sign_out(st.session_state.supabase_client)
    finally:
        for key in [
            "auth_user",
            "supabase_client",
            "profile_loaded"
        ]:
            st.session_state.pop(key, None)

        st.rerun()


# ---------------- HEADER ----------------

st.title("🎯 CareerPath AI")
st.subheader("Your Personal AI Career Readiness Platform")

st.write(
    "Analyze your skills, identify skill gaps, "
    "learn new technologies and prepare for your career."
)

st.divider()

# ---------------- NAVIGATION ----------------

st.sidebar.title("Navigation")

selected_module = st.sidebar.radio(
    "Choose a module",
    [
        "Dashboard",
        "Resume Analyzer",
        "Skill Gap Analysis",
        "Learning Path",
        "Learning Hub",
        "AI Career Tutor",
        "Mock Interviews",
        "Career Eligibility",
        "Progress Dashboard"
    ]
)

# ---------------- DASHBOARD ----------------

if selected_module == "Dashboard":

    st.header("Welcome to CareerPath AI")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Platform Version", APP_VERSION)

    with col2:
        st.metric(
            "AI Provider",
            os.getenv("AI_PROVIDER", "ollama").upper()
        )

    with col3:
        st.metric("Modules", "9")

    st.info("Your journey towards career readiness starts here!")

    st.success("CareerPath AI application initialized successfully!")

# ---------------- RESUME ANALYZER ----------------

elif selected_module == "Resume Analyzer":

    st.header("📄 Resume Analyzer")

    st.write(
        "Upload your resume to extract your qualifications, "
        "skills, projects and certifications."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx"]
    )

    if uploaded_file is not None:

        if uploaded_file.size > 10 * 1024 * 1024:
            st.error("Maximum file size is 10 MB.")

        else:
            st.success(f"Uploaded: {uploaded_file.name}")

            if st.button("Analyze My Resume", type="primary"):

                try:
                    with st.spinner("Extracting resume information..."):
                        resume_text = extract_resume_text(uploaded_file)

                    with st.spinner("AI is analyzing your resume..."):
                        analysis = analyze_resume(resume_text)

                    st.session_state.resume_text = resume_text
                    st.session_state.resume_name = uploaded_file.name
                    # Save resume analysis to Supabase
                    try:
                        from database.db_service import save_resume_analysis

                        save_resume_analysis(
                            st.session_state.supabase_client,
                            st.session_state.auth_user,
                            uploaded_file.name,
                            analysis,
                            resume_text
                        )

                        st.success("Resume analysis saved to your account!")

                    except Exception as error:
                        st.warning(f"Resume analyzed, but saving failed: {error}")

                    # Reset previous analysis for a new resume
                    st.session_state.missing_skills = []
                    st.session_state.matched_skills = []
                    st.session_state.career_goal = ""
                    st.session_state.learning_path = []
                    st.session_state.completed_skills = []
                    st.session_state.quiz_results = {}
                    st.session_state.readiness = 0

                    st.success("Resume analyzed successfully!")

                    with st.expander("View extracted resume text"):
                        st.text(resume_text)

                    st.subheader("📊 Resume Analysis")
                    st.markdown(analysis)

                except Exception as error:
                    st.error(f"Analysis failed: {error}")

    if st.session_state.resume_text:
        st.success(
            f"Resume available: {st.session_state.resume_name}"
        )

# ---------------- SKILL GAP ANALYSIS ----------------

elif selected_module == "Skill Gap Analysis":

    st.header("📊 Skill Gap Analysis")

    if not st.session_state.resume_text:

        st.warning("Please upload and analyze your resume first.")

    else:

        st.success(f"Using resume: {st.session_state.resume_name}")

        career_goal = st.selectbox(
            "Select your career goal",
            list(CAREER_SKILLS.keys())
        )

        if st.button("Analyze My Skill Gap", type="primary"):

            matched, missing = detect_skills(
                st.session_state.resume_text,
                career_goal
            )

            readiness = calculate_readiness(
                matched,
                career_goal
            )

            st.session_state.matched_skills = matched
            st.session_state.missing_skills = missing
            st.session_state.career_goal = career_goal
            st.session_state.readiness = readiness
            # Save skill assessment to Supabase
            try:
                from database.db_service import save_skill_assessment

                save_skill_assessment(
                    st.session_state.supabase_client,
                    st.session_state.auth_user,
                    career_goal,
                    matched,
                    missing,
                    readiness
                )

                st.success("Skill assessment saved to your account!")

            except Exception as error:
                st.warning(
                    f"Assessment calculated, but saving failed: {error}"
                )

            st.session_state.learning_path = generate_learning_path(
                missing
            )

            st.session_state.completed_skills = []
            st.session_state.quiz_results = {}

        if st.session_state.career_goal == career_goal:

            st.divider()
            st.subheader("Your Career Readiness")

            st.metric(
                "Skill Readiness Score",
                f"{st.session_state.readiness}%"
            )

            st.progress(st.session_state.readiness / 100)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("✅ Skills Found")

                if st.session_state.matched_skills:
                    for skill in st.session_state.matched_skills:
                        st.write(f"• {skill}")
                else:
                    st.info("No required skills detected.")

            with col2:
                st.subheader("📚 Skills to Learn")

                if st.session_state.missing_skills:
                    for skill in st.session_state.missing_skills:
                        st.write(f"• {skill}")
                else:
                    st.success("All listed skills were detected!")

            st.caption(
                "This score measures the proportion of required "
                "skill names detected in your resume. It does not "
                "measure actual proficiency."
            )

# ---------------- LEARNING PATH ----------------

elif selected_module == "Learning Path":

    st.header("🗺️ Personalized Learning Path")

    if not st.session_state.resume_text:

        st.warning("Upload your resume first.")

    elif not st.session_state.career_goal:

        st.warning("Complete Skill Gap Analysis first.")

    else:

        st.write(
            f"Your learning roadmap for "
            f"**{st.session_state.career_goal}**"
        )

        learning_path = st.session_state.learning_path

        if not learning_path:

            st.success("No missing skills found in this analysis.")

        else:

            total = len(learning_path)
            completed = len(st.session_state.completed_skills)

            st.metric("Completed Skills", f"{completed}/{total}")
            st.progress(completed / total)

            for index, item in enumerate(learning_path):

                skill = item["skill"]

                with st.expander(
                    f"{index + 1}. {skill} — {item['level']}"
                ):

                    st.write(f"**Duration:** {item['duration']}")
                    st.write("**Topics to learn:**")

                    for topic in item["topics"]:
                        st.write(f"• {topic}")

                    st.write("**Practical task:**")
                    st.info(item["task"])

                    is_completed = (
                        skill in st.session_state.completed_skills
                    )

                    checked = st.checkbox(
                        f"Mark {skill} as completed",
                        value=is_completed,
                        key=f"learning_{skill}"
                    )

                    if checked and not is_completed:
                        st.session_state.completed_skills.append(skill)

                        try:
                            from database.db_service import save_learning_progress

                            save_learning_progress(
                                st.session_state.supabase_client,
                                st.session_state.auth_user,
                                skill,
                                True
                            )
                        except Exception as error:
                            st.warning(f"Could not save learning progress: {error}")

                    elif not checked and is_completed:
                        st.session_state.completed_skills.remove(skill)

                        try:
                            from database.db_service import save_learning_progress

                            save_learning_progress(
                                st.session_state.supabase_client,
                                st.session_state.auth_user,
                                skill,
                                False
                            )
                        except Exception as error:
                            st.warning(f"Could not save learning progress: {error}")

            completed = len(st.session_state.completed_skills)

            st.divider()
            st.subheader("Your Learning Progress")
            st.progress(completed / total)

            st.write(f"{completed} out of {total} skills completed.")

            if completed == total:
                st.success("You completed your learning roadmap!")

# ---------------- LEARNING HUB ----------------

elif selected_module == "Learning Hub":

    st.header("📚 Learning Hub")

    st.write(
        "Learn your missing skills through explanations, "
        "video resources, practical exercises and quizzes."
    )

    if not st.session_state.learning_path:

        st.warning(
            "Complete Resume Analyzer and Skill Gap Analysis "
            "to generate your personalized lessons."
        )

    else:

        available_skills = [
            item["skill"]
            for item in st.session_state.learning_path
        ]

        selected_skill = st.selectbox(
            "Choose a skill to learn",
            available_skills
        )

        roadmap_item = next(
            item for item in st.session_state.learning_path
            if item["skill"] == selected_skill
        )

        lesson = get_lesson(selected_skill, roadmap_item)

        st.divider()

        st.subheader(f"📖 Learn {selected_skill}")

        st.write(f"**Level:** {roadmap_item['level']}")
        st.write(f"**Estimated duration:** {lesson['duration']}")

        # Video resource
        st.subheader("🎥 Video Lessons")

        st.link_button(
            f"Find {selected_skill} tutorials on YouTube",
            lesson["video_url"]
        )

        # Explanation
        st.subheader("📝 Concept Explanation")
        st.markdown(lesson["explanation"])

        if lesson.get("topics"):
            st.write("**Topics covered:**")

            for topic in lesson["topics"]:
                st.write(f"• {topic}")

        # Exercise
        st.subheader("💻 Practical Exercise")
        st.info(lesson["exercise"])

        # Quiz
        st.divider()
        st.subheader("🧠 Knowledge Assessment")

        st.write(lesson["question"])

        answer = st.radio(
            "Choose your answer:",
            lesson["options"],
            index=None,
            key=f"quiz_answer_{selected_skill}"
        )

        if st.button(
            "Submit Answer",
            key=f"submit_quiz_{selected_skill}"
        ):

            if answer is None:
                st.warning("Please select an answer first.")

            else:

                correct = answer == lesson["answer"]

                st.session_state.quiz_results[selected_skill] = {
                    "answer": answer,
                    "correct": correct
                }

                # Save quiz attempt to Supabase
                try:
                    from database.db_service import save_quiz_attempt

                    save_quiz_attempt(
                        st.session_state.supabase_client,
                        st.session_state.auth_user,
                        selected_skill,
                        correct
                    )

                except Exception as error:
                    st.warning(f"Quiz result could not be saved: {error}")

                if correct:
                    st.success("Correct answer! Well done.")
                else:
                    st.error("Incorrect answer. Review the explanation.")

                st.info(f"Hint: {lesson['hint']}")

        # Previous result
        previous_result = st.session_state.quiz_results.get(
            selected_skill
        )

        if previous_result:
            if previous_result["correct"]:
                st.success("Your latest quiz result: Correct")
            else:
                st.warning(
                    "Your latest quiz result: Incorrect. "
                    "Try again to improve."
                )

        # Mark lesson complete
        st.divider()

        if selected_skill in st.session_state.completed_skills:
            st.success("This skill is marked as completed.")

        else:
            if st.button(
                "Mark This Skill as Completed",
                key=f"complete_hub_{selected_skill}"
            ):
                st.session_state.completed_skills.append(
                    selected_skill
                )
                st.success("Skill marked as completed!")

elif selected_module == "AI Career Tutor":

    st.header("🤖 AI Career Tutor")
    st.write(
        "Ask questions about programming, AI, technology, "
        "projects, interviews, and career preparation."
    )

    # Display career context
    if st.session_state.career_goal:
        st.info(
            f"Your selected career goal: "
            f"{st.session_state.career_goal}"
        )

    if st.session_state.missing_skills:
        st.write("**Skills you need to improve:**")
        st.write(", ".join(st.session_state.missing_skills))

    # Clear chat
    if st.button("Clear Chat"):
        st.session_state.tutor_messages = []
        st.rerun()

    # Display previous messages
    for message in st.session_state.tutor_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    question = st.chat_input("Ask your career tutor...")

    if question:

        st.session_state.tutor_messages.append({
            "role": "user",
            "content": question
        })

        try:
            with st.spinner("CareerPath AI is thinking..."):

                response = get_career_tutor_response(
                    question=question,
                    career_goal=st.session_state.career_goal,
                    missing_skills=st.session_state.missing_skills,
                    chat_history=st.session_state.tutor_messages[:-1]
                )

            st.session_state.tutor_messages.append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:
            st.error(f"AI Tutor Error: {e}")

        st.rerun()

elif selected_module == "Mock Interviews":

    st.header("🎤 AI Mock Interview")

    if not st.session_state.career_goal:
        st.warning(
            "Please complete Skill Gap Analysis and select "
            "your career goal before starting the interview."
        )

    else:
        st.write(
            f"**Career Goal:** {st.session_state.career_goal}"
        )

        st.write("Practice your interview one question at a time.")

        # Start or restart interview
        if st.button("Start / Restart Interview"):
            st.session_state.interview_question_number = 1
            st.session_state.interview_current_question = ""
            st.session_state.interview_history = []
            st.session_state.interview_finished = False
            st.rerun()

        # Generate first or next question
        if (
            st.session_state.interview_question_number > 0
            and not st.session_state.interview_current_question
            and not st.session_state.interview_finished
        ):
            try:
                with st.spinner("Generating interview question..."):
                    question = generate_interview_question(
                        st.session_state.career_goal,
                        st.session_state.interview_question_number
                    )

                st.session_state.interview_current_question = question

            except Exception as e:
                st.error(f"Question generation failed: {e}")

        if st.session_state.interview_current_question:

            st.subheader(
                f"Question {st.session_state.interview_question_number}"
            )

            st.info(st.session_state.interview_current_question)

            answer = st.text_area(
                "Your Answer",
                key=f"interview_answer_{st.session_state.interview_question_number}",
                height=150,
                placeholder="Type your answer here..."
            )

            if st.button("Submit Answer"):

                if not answer.strip():
                    st.warning("Please enter your answer first.")

                else:
                    try:
                        with st.spinner("Evaluating your answer..."):
                            feedback = evaluate_interview_answer(
                                st.session_state.career_goal,
                                st.session_state.interview_current_question,
                                answer
                            )

                        st.session_state.interview_history.append({
                            "question": st.session_state.interview_current_question,
                            "answer": answer,
                            "feedback": feedback
                        })
                        # Save interview response to Supabase
                        try:
                            from database.db_service import save_interview_history

                            save_interview_history(
                                st.session_state.supabase_client,
                                st.session_state.auth_user,
                                st.session_state.career_goal,
                                st.session_state.interview_current_question,
                                answer,
                                feedback
                            )

                        except Exception as error:
                            st.warning(f"Interview history could not be saved: {error}")

                        st.session_state.interview_current_question = ""

                        st.session_state.interview_question_number += 1

                        st.success("Answer evaluated!")

                        st.markdown("### Interview Feedback")
                        st.markdown(feedback)

                    except Exception as e:
                        st.error(f"Evaluation failed: {e}")

        # Show previous answers
        if st.session_state.interview_history:

            st.divider()
            st.subheader("Interview History")

            for index, item in enumerate(
                st.session_state.interview_history,
                start=1
            ):
                with st.expander(f"Question {index}"):
                    st.write("**Question:**", item["question"])
                    st.write("**Your Answer:**", item["answer"])
                    st.markdown("**Feedback:**")
                    st.markdown(item["feedback"])

            if st.button("Finish Interview"):
                st.session_state.interview_finished = True
                st.session_state.interview_current_question = ""
                st.success("Interview practice completed!")

elif selected_module == "Career Eligibility":

    st.header("🎯 Career Eligibility Assessment")

    st.write(
        "Discover suitable entry-level roles and internships "
        "based on your resume, career goal, and skills."
    )

    if not st.session_state.resume_text:
        st.warning(
            "Please upload and analyze your resume first "
            "in the Resume Analyzer section."
        )

    elif not st.session_state.career_goal:
        st.warning(
            "Please select your career goal in Skill Gap Analysis first."
        )

    else:

        st.subheader("Your Career Profile")

        st.write(
            f"**Selected Career Goal:** "
            f"{st.session_state.career_goal}"
        )

        st.write(
            f"**Matched Skills:** "
            f"{', '.join(st.session_state.matched_skills) or 'None'}"
        )

        st.write(
            f"**Missing Skills:** "
            f"{', '.join(st.session_state.missing_skills) or 'None'}"
        )

        st.divider()

        if st.button("Assess My Career Eligibility"):

            try:
                with st.spinner(
                    "Analyzing your career eligibility..."
                ):

                    assessment = assess_career_eligibility(
                        resume_text=st.session_state.resume_text,
                        career_goal=st.session_state.career_goal,
                        matched_skills=st.session_state.matched_skills,
                        missing_skills=st.session_state.missing_skills
                    )

                st.session_state.career_eligibility_result = assessment
                # Save eligibility report to Supabase
                try:
                    from database.db_service import save_eligibility_report

                    save_eligibility_report(
                        st.session_state.supabase_client,
                        st.session_state.auth_user,
                        st.session_state.career_goal,
                        assessment
                    )

                    st.success("Eligibility report saved to your account!")

                except Exception as error:
                    st.warning(
                        f"Report generated, but saving failed: {error}"
                    )

            except Exception as e:
                st.error(f"Eligibility assessment failed: {e}")

        if st.session_state.get("career_eligibility_result"):

            st.divider()
            st.subheader("Your Career Eligibility Report")

            st.markdown(
                st.session_state.career_eligibility_result
            )


elif selected_module == "Progress Dashboard":

    st.header("📊 Your Progress Dashboard")

    st.write(
        "Track your learning activities and career preparation."
    )

    progress = calculate_progress(
        matched_skills=st.session_state.matched_skills,
        missing_skills=st.session_state.missing_skills,
        completed_skills=st.session_state.completed_skills,
        interview_history=st.session_state.interview_history,
        quiz_results=st.session_state.quiz_results
    )

    st.divider()

    # Career readiness
    st.subheader("🎯 Career Readiness")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Skill Readiness",
            f"{progress['skill_readiness']}%"
        )

    with col2:
        st.metric(
            "Learning Progress",
            f"{progress['learning_progress']}%"
        )

    st.progress(progress["learning_progress"] / 100)

    st.info(get_progress_message(progress))

    st.divider()

    # Learning statistics
    st.subheader("📚 Learning Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Completed Skills",
            progress["completed_skills"]
        )

    with col2:
        st.metric(
            "Total Skills",
            progress["total_skills"]
        )

    with col3:
        remaining = max(
            0,
            progress["total_skills"] -
            progress["completed_skills"]
        )

        st.metric("Remaining Skills", remaining)

    st.divider()

    # Interview statistics
    st.subheader("🎤 Interview Practice")

    st.metric(
        "Answers Evaluated",
        progress["interview_attempts"]
    )

    st.divider()

    # Quiz statistics
    st.subheader("📝 Quiz Performance")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Quiz Accuracy",
            f"{progress['quiz_accuracy']}%"
        )

    with col2:
        st.metric(
            "Quizzes Attempted",
            progress["total_quizzes"]
        )

    st.divider()

    # Career eligibility status
    st.subheader("💼 Career Eligibility")

    if st.session_state.get("career_eligibility_result"):
        st.success("Career eligibility assessment completed.")
    else:
        st.warning("Career eligibility assessment not completed yet.")

    st.divider()

    st.caption(
        "Your progress is currently stored in Streamlit session state. "
        "It may reset when your session ends."
    )


# ---------------- OTHER MODULES ----------------

else:

    st.header(selected_module)

    st.info(
        "This module will be implemented in a later "
        "development stage."
    )
