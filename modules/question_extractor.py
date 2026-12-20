
import re

def extract_questions(text):

    questions = []

    pattern = (
        r'(?im)^\s*'
        r'(?:Q(?:uestion)?\s*)'
        r'\d{1,2}\s*[\.\):\-]\s*'
    )

    matches = list(re.finditer(pattern, text))

    for i, match in enumerate(matches):

        start = match.start()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        question = text[start:end].strip()

        # Remove section headings and paper endings
        question = re.split(
            r'(?i)\bSECTION\s+[A-Z]\b|'
            r'\bEND\s+OF\s+QUESTION\s+PAPER\b',
            question
        )[0].strip()

        if len(question) > 8:
            questions.append(question)

    return questions
