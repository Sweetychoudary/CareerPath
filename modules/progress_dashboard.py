
def calculate_progress(
    matched_skills,
    missing_skills,
    completed_skills,
    interview_history,
    quiz_results
):
    total_skills = len(matched_skills) + len(missing_skills)

    if total_skills > 0:
        skill_readiness = round(
            len(matched_skills) / total_skills * 100
        )
        learning_progress = round(
            len(completed_skills) / total_skills * 100
        )
    else:
        skill_readiness = 0
        learning_progress = 0

    total_quizzes = len(quiz_results)
    correct_answers = sum(
        1 for result in quiz_results.values()
        if result is True
    )

    quiz_accuracy = (
        round(correct_answers / total_quizzes * 100)
        if total_quizzes else 0
    )

    return {
        "skill_readiness": skill_readiness,
        "learning_progress": learning_progress,
        "completed_skills": len(completed_skills),
        "total_skills": total_skills,
        "interview_attempts": len(interview_history),
        "quiz_accuracy": quiz_accuracy,
        "total_quizzes": total_quizzes
    }


def get_progress_message(progress):
    learning = progress["learning_progress"]

    if learning == 100:
        return "You have completed all skills in your current learning path!"

    elif learning >= 70:
        return "You are making strong progress. Keep practising!"

    elif learning >= 30:
        return "You are building momentum. Continue learning consistently."

    elif learning > 0:
        return "You have started your learning journey. Keep going!"

    return "Start completing your learning tasks to track your progress."
