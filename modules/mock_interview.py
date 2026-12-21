
from utils.ai_service import generate_response


def generate_interview_question(career_goal, question_number):
    prompt = f"""
You are an expert technical interviewer.

Career goal: {career_goal}
Question number: {question_number}

Generate one relevant interview question for this career goal.

Rules:
- Ask only one question.
- Adjust difficulty progressively.
- Do not provide the answer.
- Keep the question clear and realistic.
"""
    response = generate_response(prompt)

    if response.startswith("AI service error:"):
        raise RuntimeError(response)

    return response


def evaluate_interview_answer(career_goal, question, answer):
    prompt = f"""
You are an experienced technical interviewer.

Career goal: {career_goal}

Interview question:
{question}

Candidate answer:
{answer}

Evaluate the answer using this structure:

1. Score: Give a score out of 10.
2. Correctness: Explain technical accuracy.
3. Strengths: Identify what was explained correctly.
4. Improvements: Identify missing or incorrect points.
5. Better Answer: Provide an improved sample answer.
6. Interview Tip: Give one practical suggestion.

Rules:
- Be fair and constructive.
- Do not give high scores without justification.
- Do not invent information about the candidate.
- Use simple English.
"""

    response = generate_response(prompt)

    if response.startswith("AI service error:"):
        raise RuntimeError(response)

    return response
