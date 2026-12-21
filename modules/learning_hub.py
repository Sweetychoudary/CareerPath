
from urllib.parse import quote


LESSON_CONTENT = {
    "Python": {
        "explanation": """
Python is a high-level programming language known for its
simple syntax and readability.

Important concepts:
- Variables store data.
- Data types define the kind of data.
- Conditions help make decisions.
- Loops repeat instructions.
- Functions organize reusable code.
""",
        "exercise": """
Write a Python program that:
1. Accepts a student's name.
2. Accepts marks in three subjects.
3. Calculates the average.
4. Displays Pass if the average is at least 40,
   otherwise displays Fail.
""",
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "fun", "define"],
        "answer": "def",
        "hint": "It is a three-letter Python keyword."
    },

    "SQL": {
        "explanation": """
SQL (Structured Query Language) is used to communicate
with relational databases.

Important concepts:
- SELECT retrieves data.
- WHERE filters records.
- ORDER BY sorts records.
- GROUP BY groups records.
- JOIN combines related tables.
""",
        "exercise": """
Create a Students table with:
- student_id
- name
- marks

Write SQL queries to:
1. Display all students.
2. Find students scoring above 80.
3. Sort students by marks in descending order.
""",
        "question": "Which SQL command retrieves data from a table?",
        "options": ["INSERT", "UPDATE", "SELECT", "DELETE"],
        "answer": "SELECT",
        "hint": "It begins a query that reads records."
    },

    "Git": {
        "explanation": """
Git is a version control system that tracks changes
in your source code.

Important commands:
- git init: initialize a repository.
- git add: stage changes.
- git commit: save a version.
- git push: upload commits.
- git pull: retrieve remote changes.
""",
        "exercise": """
Practice these commands in a test project:

1. Initialize a Git repository.
2. Create a Python file.
3. Stage the file.
4. Commit your changes.
5. Push the project to GitHub.
""",
        "question": "Which command saves staged changes as a commit?",
        "options": ["git push", "git commit", "git pull", "git init"],
        "answer": "git commit",
        "hint": "It creates a saved version in the repository."
    },

    "HTML": {
        "explanation": """
HTML stands for HyperText Markup Language.

It defines the structure of web pages.

Important elements:
- h1: main heading.
- p: paragraph.
- a: hyperlink.
- img: image.
- form: user input form.
""",
        "exercise": """
Create a simple personal portfolio webpage containing:
1. Your name as a heading.
2. An About Me paragraph.
3. Your technical skills.
4. Your projects.
5. A contact link.
""",
        "question": "Which HTML element creates a hyperlink?",
        "options": ["<p>", "<a>", "<h1>", "<img>"],
        "answer": "<a>",
        "hint": "It is the anchor element."
    },

    "JavaScript": {
        "explanation": """
JavaScript is a programming language commonly used
to make websites interactive.

Important concepts:
- Variables and data types.
- Functions.
- Arrays and objects.
- Conditions and loops.
- DOM manipulation.
- Events.
""",
        "exercise": """
Build a simple calculator that can perform:
1. Addition.
2. Subtraction.
3. Multiplication.
4. Division.
""",
        "question": "Which keyword declares a block-scoped variable?",
        "options": ["var", "let", "print", "define"],
        "answer": "let",
        "hint": "It is commonly used for variables that can change."
    },

    "Machine Learning": {
        "explanation": """
Machine Learning allows computers to learn patterns
from data and make predictions.

Main types:
- Supervised learning.
- Unsupervised learning.
- Reinforcement learning.

A typical ML workflow:
1. Collect data.
2. Clean data.
3. Train a model.
4. Evaluate the model.
5. Make predictions.
""",
        "exercise": """
Build a simple supervised learning project:

1. Load a sample dataset.
2. Separate features and target.
3. Split the data into training and testing sets.
4. Train a classification model.
5. Evaluate its accuracy.
""",
        "question": "Which learning type uses labelled training data?",
        "options": [
            "Supervised learning",
            "Unsupervised learning",
            "Reinforcement learning",
            "Random learning"
        ],
        "answer": "Supervised learning",
        "hint": "The correct category learns from input-output examples."
    }
}


def get_lesson(skill, roadmap_item=None):
    """Return learning content for a selected skill."""

    content = LESSON_CONTENT.get(skill)

    if content is None:
        content = {
            "explanation": (
                f"{skill} is an important technical skill. "
                f"Start by understanding its fundamentals, "
                f"then practise with real examples and projects."
            ),
            "exercise": (
                f"Create a beginner-level practical project "
                f"using {skill}. Document what you learn."
            ),
            "question": f"What is the best first step when learning {skill}?",
            "options": [
                "Understand its fundamentals",
                "Skip directly to advanced topics",
                "Avoid practical exercises",
                "Memorize without practising"
            ],
            "answer": "Understand its fundamentals",
            "hint": "Start with the basics before moving to advanced concepts."
        }

    if roadmap_item:
        content["topics"] = roadmap_item.get("topics", [])
        content["duration"] = roadmap_item.get("duration", "Not specified")

    content["video_url"] = (
        "https://www.youtube.com/results?search_query="
        + quote(skill + " tutorial for beginners")
    )

    return content
