
import fitz
from docx import Document
from io import BytesIO

from utils.ai_service import generate_response


def extract_resume_text(uploaded_file):
    """Extract text from PDF or DOCX resumes."""

    file_name = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    if file_name.endswith(".pdf"):
        pdf = fitz.open(stream=file_bytes, filetype="pdf")
        text = "\n".join(page.get_text() for page in pdf)
        pdf.close()

    elif file_name.endswith(".docx"):
        document = Document(BytesIO(file_bytes))
        text = "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

        # Also extract text from tables.
        for table in document.tables:
            for row in table.rows:
                text += "\n" + " | ".join(
                    cell.text for cell in row.cells
                )

    else:
        raise ValueError("Only PDF and DOCX files are supported.")

    if not text.strip():
        raise ValueError(
            "No readable text found. Your PDF may be scanned or image-based."
        )

    return text.strip()


def analyze_resume(resume_text):
    """Analyze resume content using the configured AI provider."""

    prompt = f"""
You are an expert resume analyst working for CareerPath AI.

Analyze the resume below carefully.

Return these sections:

1. Candidate Name
2. Education
3. Technical Skills
4. Soft Skills
5. Projects
6. Certifications
7. Work Experience or Internships
8. Strengths
9. Missing or Weak Information
10. Suggestions for Improvement

Rules:
- Use only information present in the resume.
- Do not invent qualifications, skills, projects, or experience.
- If information is missing, write "Not mentioned".
- Keep the analysis clear and student-friendly.
- Do not assign arbitrary skill percentages.
- Use headings and bullet points.

RESUME CONTENT:
{resume_text[:15000]}
"""

    result = generate_response(prompt)

    if result.startswith("AI service error:"):
        raise RuntimeError(result)

    return result
