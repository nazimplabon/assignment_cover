from io import BytesIO
from pathlib import Path

from django.conf import settings
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


def create_cover_pdf(submission):
    """
    Generate a professional A4 assignment cover page.

    Design:
    - Navy + gold academic theme
    - Decorative top-left and bottom-right corners
    - Thin gold inner border
    - Centered logo
    - Centered university name
    - Assignment title
    - Submitted By / Submitted To sections
    - Supports custom university name and custom uploaded logo
    """

    buffer = BytesIO()

    width, height = A4

    pdf = canvas.Canvas(
        buffer,
        pagesize=A4
    )

    # =========================================================
    # COLORS
    # =========================================================

    navy = colors.HexColor("#14213D")
    gold = colors.HexColor("#D9A441")
    dark_text = colors.HexColor("#14213D")
    gray = colors.HexColor("#6B7280")
    light_gray = colors.HexColor("#D1D5DB")
    white = colors.white

    # =========================================================
    # PAGE BACKGROUND
    # =========================================================

    pdf.setFillColor(white)
    pdf.rect(
        0,
        0,
        width,
        height,
        stroke=0,
        fill=1
    )

    # =========================================================
    # OUTER / INNER BORDER
    # =========================================================

    # Main navy border
    pdf.setStrokeColor(navy)
    pdf.setLineWidth(1)

    pdf.rect(
        27,
        27,
        width - 54,
        height - 54,
        stroke=1,
        fill=0
    )

    # Thin gold inner border
    pdf.setStrokeColor(gold)
    pdf.setLineWidth(0.7)

    pdf.rect(
        32,
        32,
        width - 64,
        height - 64,
        stroke=1,
        fill=0
    )

    # =========================================================
    # DECORATIVE CORNERS
    # =========================================================

    def draw_top_left_corner():

        # Navy main shape
        pdf.setFillColor(navy)

        pdf.saveState()

        path = pdf.beginPath()

        path.moveTo(27, height - 27)
        path.lineTo(105, height - 27)
        path.lineTo(27, height - 105)
        path.close()

        pdf.drawPath(
            path,
            stroke=0,
            fill=1
        )

        pdf.restoreState()

        # Gold diagonal band
        pdf.setFillColor(gold)

        pdf.saveState()

        path = pdf.beginPath()

        path.moveTo(27, height - 57)
        path.lineTo(27, height - 70)
        path.lineTo(88, height - 27)
        path.lineTo(105, height - 27)
        path.close()

        pdf.drawPath(
            path,
            stroke=0,
            fill=1
        )

        pdf.restoreState()

    def draw_bottom_right_corner():

        # Navy main shape
        pdf.setFillColor(navy)

        pdf.saveState()

        path = pdf.beginPath()

        path.moveTo(width - 27, 27)
        path.lineTo(width - 105, 27)
        path.lineTo(width - 27, 105)
        path.close()

        pdf.drawPath(
            path,
            stroke=0,
            fill=1
        )

        pdf.restoreState()

        # Gold diagonal band
        pdf.setFillColor(gold)

        pdf.saveState()

        path = pdf.beginPath()

        path.moveTo(width - 27, 57)
        path.lineTo(width - 27, 70)
        path.lineTo(width - 88, 27)
        path.lineTo(width - 105, 27)
        path.close()

        pdf.drawPath(
            path,
            stroke=0,
            fill=1
        )

        pdf.restoreState()

    draw_top_left_corner()
    draw_bottom_right_corner()

    # =========================================================
    # UNIVERSITY LOGO
    # =========================================================

    logo_path = None

    # Custom logo first
    try:
        if submission.custom_logo:
            logo_path = Path(
                submission.custom_logo.path
            )
    except Exception:
        logo_path = None

    # Otherwise university logo
    if not logo_path:

        try:
            if (
                submission.university
                and submission.university.logo
            ):
                logo_path = Path(
                    submission.university.logo.path
                )
        except Exception:
            logo_path = None

    # Logo position
    logo_max_width = 78
    logo_max_height = 78

    logo_bottom = height - 145

    if logo_path and logo_path.exists():

        try:

            image = ImageReader(
                str(logo_path)
            )

            image_width, image_height = image.getSize()

            scale = min(
                logo_max_width / image_width,
                logo_max_height / image_height
            )

            final_width = image_width * scale
            final_height = image_height * scale

            logo_x = (
                width - final_width
            ) / 2

            logo_y = (
                logo_bottom
                + (logo_max_height - final_height) / 2
            )

            pdf.drawImage(
                image,
                logo_x,
                logo_y,
                width=final_width,
                height=final_height,
                preserveAspectRatio=True,
                mask="auto"
            )

        except Exception:
            pass

    # =========================================================
    # UNIVERSITY NAME
    # =========================================================

    if (
        submission.custom_university_name
        and submission.custom_university_name.strip()
    ):

        university_name = (
            submission.custom_university_name
            .strip()
        )

    elif (
        submission.university
        and submission.university.university_name
    ):

        university_name = (
            submission.university.university_name
            .strip()
        )

    else:

        university_name = "UNIVERSITY NAME"

    university_name = university_name.upper()

    # Large university name
    university_font = "Helvetica-Bold"
    university_size = 20

    pdf.setFillColor(navy)
    pdf.setFont(
        university_font,
        university_size
    )

    uni_width = stringWidth(
        university_name,
        university_font,
        university_size
    )

    # Prevent extremely long names from leaving page
    if uni_width > width - 100:

        university_size = 16

        pdf.setFont(
            university_font,
            university_size
        )

        uni_width = stringWidth(
            university_name,
            university_font,
            university_size
        )

    university_y = height - 184

    pdf.drawString(
        (width - uni_width) / 2,
        university_y,
        university_name
    )

    # =========================================================
    # GOLD DECORATIVE DIVIDER
    # =========================================================

    divider_y = height - 207

    divider_left = 175
    divider_right = width - 175

    pdf.setStrokeColor(gold)
    pdf.setLineWidth(0.8)

    # Left line
    pdf.line(
        divider_left,
        divider_y,
        width / 2 - 10,
        divider_y
    )

    # Right line
    pdf.line(
        width / 2 + 10,
        divider_y,
        divider_right,
        divider_y
    )

    # Center diamond
    diamond_size = 3.2

    pdf.setFillColor(gold)

    diamond = pdf.beginPath()

    diamond.moveTo(
        width / 2,
        divider_y + diamond_size
    )

    diamond.lineTo(
        width / 2 + diamond_size,
        divider_y
    )

    diamond.lineTo(
        width / 2,
        divider_y - diamond_size
    )

    diamond.lineTo(
        width / 2 - diamond_size,
        divider_y
    )

    diamond.close()

    pdf.drawPath(
        diamond,
        stroke=0,
        fill=1
    )

    # =========================================================
    # ASSIGNMENT TITLE
    # =========================================================

    heading = "ASSIGNMENT"

    heading_font = "Helvetica-Bold"
    heading_size = 25

    pdf.setFillColor(navy)
    pdf.setFont(
        heading_font,
        heading_size
    )

    heading_width = stringWidth(
        heading,
        heading_font,
        heading_size
    )

    heading_y = height - 252

    pdf.drawString(
        (width - heading_width) / 2,
        heading_y,
        heading
    )

    # =========================================================
    # SUBMISSION COVER PAGE
    # =========================================================

    subtitle = "SUBMISSION COVER PAGE"

    subtitle_font = "Helvetica"
    subtitle_size = 10

    pdf.setFillColor(navy)
    pdf.setFont(
        subtitle_font,
        subtitle_size
    )

    subtitle_width = stringWidth(
        subtitle,
        subtitle_font,
        subtitle_size
    )

    pdf.drawString(
        (width - subtitle_width) / 2,
        heading_y - 20,
        subtitle
    )

    # =========================================================
    # SECTION HELPERS
    # =========================================================

    left_margin = 78
    right_margin = width - 78

    def draw_section_heading(text, y):

        pdf.setFillColor(navy)

        pdf.setFont(
            "Helvetica-Bold",
            11
        )

        pdf.drawString(
            left_margin,
            y,
            text
        )

        # Small gold underline
        text_width = stringWidth(
            text,
            "Helvetica-Bold",
            11
        )

        pdf.setStrokeColor(gold)
        pdf.setLineWidth(0.8)

        pdf.line(
            left_margin,
            y - 7,
            left_margin + text_width,
            y - 7
        )

    def draw_info_row(label, value, y):

        value = value or ""

        # Label
        pdf.setFillColor(navy)

        pdf.setFont(
            "Helvetica",
            10
        )

        pdf.drawString(
            left_margin,
            y,
            label
        )

        # Colon
        pdf.drawString(
            left_margin + 70,
            y,
            ":"
        )

        # Value
        pdf.setFillColor(
            colors.HexColor("#111827")
        )

        pdf.setFont(
            "Helvetica",
            10
        )

        value = str(value)

        # Prevent extremely long values
        value = value[:70]

        pdf.drawString(
            left_margin + 88,
            y,
            value
        )

        # Underline
        pdf.setStrokeColor(light_gray)
        pdf.setLineWidth(0.6)

        pdf.line(
            left_margin + 88,
            y - 7,
            right_margin,
            y - 7
        )

    # =========================================================
    # SUBMITTED BY
    # =========================================================

    submitted_by_heading_y = 408

    draw_section_heading(
        "SUBMITTED BY",
        submitted_by_heading_y
    )

    draw_info_row(
        "Name",
        submission.submitted_by_name,
        submitted_by_heading_y - 48
    )

    draw_info_row(
        "Roll",
        submission.roll,
        submitted_by_heading_y - 82
    )

    # =========================================================
    # SUBMITTED TO
    # =========================================================

    submitted_to_heading_y = 286

    draw_section_heading(
        "SUBMITTED TO",
        submitted_to_heading_y
    )

    draw_info_row(
        "Name",
        submission.submitted_to_name,
        submitted_to_heading_y - 48
    )

    draw_info_row(
        "Title",
        submission.title,
        submitted_to_heading_y - 82
    )

    # =========================================================
    # BOTTOM DECORATIVE DIVIDER
    # =========================================================

    bottom_divider_y = 75

    bottom_left = 150
    bottom_right = width - 150

    pdf.setStrokeColor(gold)
    pdf.setLineWidth(0.8)

    pdf.line(
        bottom_left,
        bottom_divider_y,
        width / 2 - 10,
        bottom_divider_y
    )

    pdf.line(
        width / 2 + 10,
        bottom_divider_y,
        bottom_right,
        bottom_divider_y
    )

    # Center diamond
    pdf.setFillColor(gold)

    diamond = pdf.beginPath()

    diamond.moveTo(
        width / 2,
        bottom_divider_y + 3.5
    )

    diamond.lineTo(
        width / 2 + 3.5,
        bottom_divider_y
    )

    diamond.lineTo(
        width / 2,
        bottom_divider_y - 3.5
    )

    diamond.lineTo(
        width / 2 - 3.5,
        bottom_divider_y
    )

    diamond.close()

    pdf.drawPath(
        diamond,
        stroke=0,
        fill=1
    )

    # =========================================================
    # NO WEBSITE HEADER / NO FORM UI
    # ONLY FINAL COVER PAGE
    # =========================================================

    pdf.showPage()
    pdf.save()

    buffer.seek(0)

    return buffer