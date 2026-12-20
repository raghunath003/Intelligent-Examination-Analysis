
import re
from difflib import SequenceMatcher

def clean_question(question):

    question = question.lower()

    question = re.sub(
        r'^(?:question|q)\s*\d+\s*[\.\):\-]\s*',
        '',
        question
    )

    question = re.sub(
        r'[^a-z0-9\s]',
        '',
        question
    )

    question = re.sub(
        r'\s+',
        ' ',
        question
    )

    return question.strip()


def detect_duplicates(questions, threshold=0.75):

    duplicates = []

    for i in range(len(questions)):

        for j in range(i + 1, len(questions)):

            q1 = clean_question(questions[i])
            q2 = clean_question(questions[j])

            similarity = SequenceMatcher(
                None,
                q1,
                q2
            ).ratio()

            if similarity >= threshold:

                duplicates.append({
                    "Question 1": questions[i],
                    "Question 2": questions[j],
                    "Similarity": round(
                        similarity * 100, 2
                    )
                })

    return duplicates
