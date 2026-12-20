
def analyze_difficulty(question):

    question = question.lower()

    easy_keywords = [
        "define", "list", "state", "name",
        "identify", "what is", "mention",
        "write short note"
    ]

    medium_keywords = [
        "explain", "describe", "compare",
        "differentiate", "discuss", "illustrate",
        "summarize", "demonstrate"
    ]

    hard_keywords = [
        "analyze", "analyse", "evaluate",
        "design", "construct", "develop",
        "justify", "optimize", "prove",
        "derive", "calculate", "solve"
    ]

    hard_score = sum(
        keyword in question for keyword in hard_keywords
    )

    medium_score = sum(
        keyword in question for keyword in medium_keywords
    )

    easy_score = sum(
        keyword in question for keyword in easy_keywords
    )

    if hard_score > 0:
        return "Hard"

    elif medium_score > 0:
        return "Medium"

    elif easy_score > 0:
        return "Easy"

    return "Medium"
