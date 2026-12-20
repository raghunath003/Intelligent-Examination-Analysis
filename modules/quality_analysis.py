
import re

def analyze_quality(question):

    q = question.lower().strip()

    issues = []
    score = 100

    # Check question length
    words = q.split()

    if len(words) < 4:
        issues.append("Question is too short")
        score -= 20

    # Check question-ending punctuation
    if not re.search(r'[?.!]$', q):
        issues.append("Missing ending punctuation")
        score -= 10

    # Check vague wording
    vague_words = [
        "something", "anything", "etc",
        "and so on", "somehow"
    ]

    if any(word in q for word in vague_words):
        issues.append("Question contains vague wording")
        score -= 20

    # Check whether an instruction is present
    action_words = [
        "define", "explain", "describe", "discuss",
        "compare", "analyse", "analyze", "evaluate",
        "design", "construct", "calculate", "list",
        "state", "identify", "differentiate", "what",
        "why", "how", "derive", "illustrate",
        "mention", "write", "prove", "justify"
    ]

    if not any(word in q for word in action_words):
        issues.append("Question instruction is unclear")
        score -= 20

    score = max(0, score)

    if score >= 80:
        quality = "Good"
    elif score >= 50:
        quality = "Average"
    else:
        quality = "Needs Improvement"

    if not issues:
        issues.append("No basic quality issues detected")

    return {
        "score": score,
        "quality": quality,
        "issues": issues
    }
