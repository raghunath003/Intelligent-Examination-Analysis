
import re


def extract_questions(text):

    # Remove page markers
    text = re.sub(
        r"--- Page \d+ ---",
        "",
        text
    )

    # Remove unnecessary blank lines
    lines = text.splitlines()

    questions = []

    ignored_phrases = [
        "this question paper consists",
        "follow the instructions",
        "all questions are compulsory",
        "answer all questions",
        "time allowed",
        "maximum marks",
        "general instructions",
        "instructions given against",
        "write your answers",
        "question paper contains"
    ]

    pattern = re.compile(
        r"^\s*(?:Q(?:uestion)?\s*)?(\d{1,2})\s*[.)\:]\s+(.+)",
        re.IGNORECASE
    )

    for line in lines:

        line = line.strip()

        if not line:
            continue

        match = pattern.match(line)

        if match:

            question_text = match.group(2).strip()

            # Ignore general instructions
            if any(
                phrase in question_text.lower()
                for phrase in ignored_phrases
            ):
                continue

            # Ignore very short entries
            if len(question_text) < 15:
                continue

            questions.append({
                "Question Number": len(questions) + 1,
                "Original Number": match.group(1),
                "Question Text": question_text
            })

    return questions
