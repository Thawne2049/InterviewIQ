
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from io import BytesIO


def generate_report(results, role):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#6D4BC3"),
        fontSize=24,
        spaceAfter=15
    )

    story = []

    story.append(
        Paragraph("InterviewIQ", title_style)
    )

    story.append(
        Paragraph("AI Mock Interview Performance Report", styles["Heading2"])
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(f"<b>Interview Role:</b> {role}", styles["Normal"])
    )

    story.append(
        Paragraph(
            f"<b>Questions Answered:</b> {len(results)}",
            styles["Normal"]
        )
    )

    average_score = round(
        sum(item["score"] for item in results) / len(results)
    )

    average_speed = round(
        sum(item["speaking_speed"] for item in results) / len(results)
    )

    story.append(
        Paragraph(
            f"<b>Average Answer Score:</b> {average_score}/100",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Average Speaking Speed:</b> {average_speed} WPM",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Individual Answer Evaluation", styles["Heading2"])
    )

    table_data = [
        ["Question", "Score", "Coverage", "Words"]
    ]

    for index, item in enumerate(results):

        table_data.append([
            f"Question {index + 1}",
            f'{item["score"]}/100',
            f'{item["coverage"]}%',
            str(item["word_count"])
        ])

    table = Table(
        table_data,
        colWidths=[2.2 * inch, 1.1 * inch, 1.1 * inch, 1 * inch]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#49347A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#F0ECF8")])
    ]))

    story.append(table)

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Detailed Feedback", styles["Heading2"])
    )

    for index, item in enumerate(results):

        story.append(
            Paragraph(
                f"<b>Question {index + 1}:</b> {item['question']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Your Answer:</b> {item['transcript']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Evaluation:</b> {item['evaluation_feedback']}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 12))

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Note: Scores are automated estimates based on predefined "
            "keywords and answer length. They should be treated as "
            "practice feedback, not a definitive assessment.",
            styles["Italic"]
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()
