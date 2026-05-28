from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os


def build_brochure(output_path: str) -> None:
    # Page setup
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=1.6 * cm,
        bottomMargin=1.6 * cm,
    )

    styles = getSampleStyleSheet()

    # Custom styles
    styles.add(
        ParagraphStyle(
            name="TitleBig",
            parent=styles["Title"],
            fontSize=28,
            leading=32,
            textColor=colors.HexColor("#1F2A44"),
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Subtitle",
            parent=styles["Normal"],
            fontSize=13,
            leading=18,
            textColor=colors.HexColor("#3B4B66"),
            spaceAfter=14,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SectionHeader",
            parent=styles["Heading2"],
            fontSize=16,
            leading=20,
            textColor=colors.HexColor("#0B5ED7"),
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["Normal"],
            fontSize=11,
            leading=16,
            textColor=colors.HexColor("#1A2233"),
        )
    )
    styles.add(
        ParagraphStyle(
            name="Badge",
            parent=styles["Normal"],
            fontSize=9,
            leading=12,
            textColor=colors.white,
        )
    )

    story = []

    # Title block
    story.append(Paragraph("CODEVERSE 2026", styles["TitleBig"]))
    story.append(Paragraph("Round Rules — Competitive Coding Quest", styles["Subtitle"]))

    # Banner table (quick facts)
    banner_data = [
        [
            Paragraph("<b>Format</b><br/>5 Rounds", styles["Body"]),
            Paragraph("<b>Focus</b><br/>Speed · Accuracy · Teamwork", styles["Body"]),
            Paragraph("<b>Finale</b><br/>Real‑World Build + Presentation", styles["Body"]),
        ]
    ]
    banner = Table(banner_data, colWidths=[5.3 * cm, 5.3 * cm, 5.3 * cm])
    banner.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F0F5FF")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D6E4FF")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D6E4FF")),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(banner)
    story.append(Spacer(1, 0.6 * cm))

    # Round cards
    rounds = [
        {
            "title": "Round 1 — Code Sprint",
            "content": "<b>Format:</b> 15–20 MCQs + 2 Easy Coding Problems<br/>"
            "<b>Time Limit:</b> 25–30 minutes<br/>"
            "<b>Topics:</b> Programming Basics, Arrays, Strings, Loops, OOP<br/>"
            "<b>Elimination:</b> Top 60–70% qualify<br/>"
            "<b>Twist:</b> Solve a hidden clue (Binary Puzzle, Caesar Cipher, QR Code)",
        },
        {
            "title": "Round 2 — Debug Hunt",
            "content": "<b>Format:</b> Debug buggy programs + treasure hunt clues<br/>"
            "<b>Mechanics:</b> Each bug solved reveals a location, password, or encrypted string<br/>"
            "<b>Teamwork:</b> Essential for rapid decoding<br/>"
            "<b>Elimination:</b> Only top 20 teams or top 30 participants advance",
        },
        {
            "title": "Round 3 — DSA Arena",
            "content": "<b>Format:</b> Competitive coding with Easy, Medium, Hard problems<br/>"
            "<b>Concepts:</b> Arrays, Sorting, HashMaps, Sliding Window, Stack &amp; Queue<br/>"
            "<b>Scoring:</b> Accuracy, Time Penalty, Hidden Test Cases<br/>"
            "<b>Twist:</b> Each solved problem reveals part of the master password for Round 4",
        },
        {
            "title": "Round 4 — Tech Twist",
            "content": "<b>Choose ONE challenge:</b><br/>"
            "🤖 AI Prompt Battle — craft the best AI prompts<br/>"
            "🛠️ Build in 30 Minutes — calculator, chatbot, portfolio, or mini‑game<br/>"
            "🔍 Reverse Engineering — analyze encrypted code, broken websites, mystery outputs<br/>"
            "<b>Elimination:</b> Minimal — most finalists move forward",
        },
        {
            "title": "Round 5 — Final Boss",
            "content": "<b>Format:</b> Real‑world technical challenge + live presentation<br/>"
            "<b>Examples:</b> Smart Attendance System, AI Startup Prototype, Campus Solution Builder<br/>"
            "<b>Judging:</b> Innovation, Logic, UI/UX, Speed, Presentation Skills<br/>"
            "<b>Goal:</b> Crown the ultimate champion",
        },
    ]

    for round_item in rounds:
        header = Paragraph(round_item["title"], styles["SectionHeader"])
        body = Paragraph(round_item["content"], styles["Body"])
        card = Table([[header], [body]], colWidths=[16.4 * cm])
        card.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                    ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#D9E2F3")),
                    ("INNERGRID", (0, 0), (-1, -1), 0.0, colors.white),
                    ("LEFTPADDING", (0, 0), (-1, -1), 10),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                    ("TOPPADDING", (0, 0), (-1, -1), 8),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )
        story.append(card)
        story.append(Spacer(1, 0.4 * cm))

    # Footer note
    story.append(Spacer(1, 0.2 * cm))
    story.append(
        Paragraph(
            "Ready to battle? Train smart, code fast, and collaborate to unlock the crown.",
            styles["Body"],
        )
    )

    doc.build(story)


if __name__ == "__main__":
    output_file = os.path.join(os.path.dirname(__file__), "CodeVerse-2026-Brochure.pdf")
    build_brochure(output_file)
    print(f"Brochure created: {output_file}")
