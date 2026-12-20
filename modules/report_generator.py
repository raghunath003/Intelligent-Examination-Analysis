
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch


def generate_report(df, duplicates, output_path):

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Intelligent Examination Analysis Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Total Questions: {len(df)}",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            "Difficulty Distribution",
            styles["Heading2"]
        )
    )

    difficulty = df["Difficulty"].value_counts()

    difficulty_data = [
        ["Difficulty", "Number of Questions"]
    ]

    for level in ["Easy", "Medium", "Hard"]:
        difficulty_data.append([
            level,
            int(difficulty.get(level, 0))
        ])

    table = Table(difficulty_data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    elements.append(table)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Bloom's Taxonomy Distribution",
            styles["Heading2"]
        )
    )

    bloom = df["Bloom Level"].value_counts()

    bloom_data = [
        ["Bloom Level", "Number of Questions"]
    ]

    levels = [
        "Remember",
        "Understand",
        "Apply",
        "Analyze",
        "Evaluate",
        "Create"
    ]

    for level in levels:
        bloom_data.append([
            level,
            int(bloom.get(level, 0))
        ])

    bloom_table = Table(bloom_data)

    bloom_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkgreen),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    elements.append(bloom_table)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Individual Question Analysis",
            styles["Heading2"]
        )
    )

    question_data = [
        ["Question", "Difficulty", "Bloom Level", "Quality"]
    ]

    for _, row in df.iterrows():

        question_data.append([
            Paragraph(
                str(row["Question"]).replace("&", "&amp;"),
                styles["BodyText"]
            ),
            str(row["Difficulty"]),
            str(row["Bloom Level"]),
            str(row["Quality"])
        ])

    question_table = Table(
        question_data,
        repeatRows=1,
        colWidths=[3.0 * inch, 1.0 * inch,
                   1.0 * inch, 1.0 * inch]
    )

    question_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("PADDING", (0, 0), (-1, -1), 6)
    ]))

    elements.append(question_table)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Duplicate Question Analysis",
            styles["Heading2"]
        )
    )

    if duplicates:

        for duplicate in duplicates:

            elements.append(
                Paragraph(
                    f"Similarity: {duplicate['Similarity']}%",
                    styles["BodyText"]
                )
            )

            elements.append(
                Paragraph(
                    str(duplicate["Question 1"]),
                    styles["BodyText"]
                )
            )

            elements.append(
                Paragraph(
                    str(duplicate["Question 2"]),
                    styles["BodyText"]
                )
            )

            elements.append(Spacer(1, 10))

    else:

        elements.append(
            Paragraph(
                "No possible duplicate questions detected.",
                styles["BodyText"]
            )
        )

    doc.build(elements)

    return output_path
