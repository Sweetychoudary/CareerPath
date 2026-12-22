
def save_user_profile(client, user):
    """Save or update the authenticated user's profile."""

    user_metadata = user.user_metadata or {}

    profile_data = {
        "id": str(user.id),
        "full_name": user_metadata.get("full_name", ""),
    }

    response = (
        client.table("profiles")
        .upsert(profile_data, on_conflict="id")
        .execute()
    )

    return response.data


def get_user_profile(client, user_id):
    """Retrieve the authenticated user's profile."""

    response = (
        client.table("profiles")
        .select("*")
        .eq("id", str(user_id))
        .limit(1)
        .execute()
    )

    if response.data:
        return response.data[0]

    return None

def save_resume_analysis(client, user, resume_name, analysis, resume_text=None):
    """Save a user's resume analysis and extracted resume text."""

    resume_data = {
        "user_id": str(user.id),
        "resume_name": resume_name,
        "analysis": {
            "text": analysis,
            "resume_text": resume_text or ""
        }
    }

    response = (
        client.table("resume_analyses")
        .insert(resume_data)
        .execute()
    )

    return response.data
def save_skill_assessment(
    client,
    user,
    career_goal,
    matched_skills,
    missing_skills,
    readiness
):
    """Save a user's skill gap assessment."""

    assessment_data = {
        "user_id": str(user.id),
        "career_goal": career_goal,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "readiness": int(readiness)
    }

    response = (
        client.table("skill_assessments")
        .insert(assessment_data)
        .execute()
    )

    return response.data
def save_learning_progress(client, user, skill_name, completed):
    """Save or update a user's learning progress."""

    progress_data = {
        "user_id": str(user.id),
        "skill_name": skill_name,
        "completed": bool(completed)
    }

    response = (
        client.table("learning_progress")
        .upsert(
            progress_data,
            on_conflict="user_id,skill_name"
        )
        .execute()
    )

    return response.data
def save_quiz_attempt(client, user, skill_name, is_correct):
    """Save a user's quiz attempt."""

    quiz_data = {
        "user_id": str(user.id),
        "skill_name": skill_name,
        "is_correct": bool(is_correct)
    }

    response = (
        client.table("quiz_attempts")
        .insert(quiz_data)
        .execute()
    )

    return response.data
def save_interview_history(
    client,
    user,
    career_goal,
    question,
    answer,
    feedback
):
    """Save an AI mock interview response."""

    interview_data = {
        "user_id": str(user.id),
        "career_goal": career_goal,
        "question": question,
        "answer": answer,
        "feedback": feedback
    }

    response = (
        client.table("interview_history")
        .insert(interview_data)
        .execute()
    )

    return response.data
def save_eligibility_report(client, user, career_goal, report):
    """Save a user's career eligibility report."""

    report_data = {
        "user_id": str(user.id),
        "career_goal": career_goal,
        "report": report
    }

    response = (
        client.table("eligibility_reports")
        .insert(report_data)
        .execute()
    )

    return response.data

def get_resume_analyses(client, user):
    response = (
        client.table("resume_analyses")
        .select("*")
        .eq("user_id", str(user.id))
        .order("created_at", desc=True)
        .execute()
    )
    return response.data or []


def get_latest_skill_assessment(client, user):
    response = (
        client.table("skill_assessments")
        .select("*")
        .eq("user_id", str(user.id))
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )
    return response.data[0] if response.data else None


def get_learning_progress(client, user):
    response = (
        client.table("learning_progress")
        .select("*")
        .eq("user_id", str(user.id))
        .execute()
    )
    return response.data or []


def get_quiz_attempts(client, user):
    response = (
        client.table("quiz_attempts")
        .select("*")
        .eq("user_id", str(user.id))
        .order("created_at", desc=True)
        .execute()
    )
    return response.data or []


def get_interview_history(client, user):
    response = (
        client.table("interview_history")
        .select("*")
        .eq("user_id", str(user.id))
        .order("created_at", desc=True)
        .execute()
    )
    return response.data or []


def get_eligibility_reports(client, user):
    response = (
        client.table("eligibility_reports")
        .select("*")
        .eq("user_id", str(user.id))
        .order("created_at", desc=True)
        .execute()
    )
    return response.data or []
