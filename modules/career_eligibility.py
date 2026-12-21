
from utils.ai_service import generate_response


def assess_career_eligibility(
    resume_text,
    career_goal,
    matched_skills,
    missing_skills
):
    """
    Assess a candidate's readiness for a career goal.
    """

    prompt = f"""
You are a professional career eligibility advisor.

Analyze the candidate's career readiness using the
information below.

CAREER GOAL:
{career_goal}

MATCHED SKILLS:
{", ".join(matched_skills) if matched_skills else "None identified"}

MISSING SKILLS:
{", ".join(missing_skills) if missing_skills else "None identified"}

RESUME:
{resume_text[:10000] if resume_text else "Not provided"}

Provide the following sections:

1. Overall Eligibility Assessment
2. Suitable Entry-Level Job Roles
3. Suitable Internship Categories
4. Educational Qualification Assessment
5. Matching Skills
6. Missing Skills
7. Recommended Improvements
8. Suggested Next Steps

IMPORTANT RULES:
- Use only the information provided.
- Do not invent job vacancies or company hiring details.
- Do not guarantee employment or internship selection.
- Do not assume that a candidate meets requirements
  that are not mentioned in the resume.
- Clearly distinguish between potential suitability
  and confirmed eligibility.
- Explain what additional information is needed
  when eligibility cannot be determined.
- Use simple, professional English.
"""

    response = generate_response(prompt)

    if response.startswith("AI service error:"):
        raise RuntimeError(response)

    return response
