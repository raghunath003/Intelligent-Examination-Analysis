
def analyze_bloom(question):

    question = question.lower()

    bloom_keywords = {

        "Remember": [
            "define", "list", "name", "state",
            "identify", "recall", "what is"
        ],

        "Understand": [
            "explain", "describe", "summarize",
            "discuss", "interpret"
        ],

        "Apply": [
            "apply", "use", "solve", "calculate",
            "demonstrate", "execute"
        ],

        "Analyze": [
            "analyze", "analyse", "compare",
            "differentiate", "examine", "classify"
        ],

        "Evaluate": [
            "evaluate", "justify", "critique",
            "assess", "recommend"
        ],

        "Create": [
            "design", "develop", "construct",
            "formulate", "create", "build"
        ]
    }

    # Check higher cognitive levels first
    priority = [
        "Create",
        "Evaluate",
        "Analyze",
        "Apply",
        "Understand",
        "Remember"
    ]

    for level in priority:

        for keyword in bloom_keywords[level]:

            if keyword in question:
                return level

    return "Understand"
