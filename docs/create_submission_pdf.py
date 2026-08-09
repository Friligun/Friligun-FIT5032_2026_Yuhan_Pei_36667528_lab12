from pathlib import Path
import textwrap

from PIL import Image as PILImage
from PIL import ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "FIT5032_Lab10_Submission_Yuhan_Pei_36667528.pdf"
SCREENSHOTS = ROOT / "docs" / "screenshots"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").splitlines()


def excerpt(path, start, end):
    lines = read(path)
    return "\n".join(f"{index + 1:>4}  {line}" for index, line in enumerate(lines[start - 1 : end]))


def make_code_screenshot(path, start, end, output_name):
    font_path = Path("C:/Windows/Fonts/consola.ttf")
    if not font_path.exists():
        font_path = Path("C:/Windows/Fonts/cour.ttf")
    font = ImageFont.truetype(str(font_path), 22)
    small_font = ImageFont.truetype(str(font_path), 18)
    raw_lines = read(path)[start - 1 : end]
    lines = []
    for index, raw_line in enumerate(raw_lines, start=start):
        wrapped = textwrap.wrap(raw_line, width=100, replace_whitespace=False) or [""]
        lines.append((index, wrapped[0]))
        lines.extend((None, part) for part in wrapped[1:])
    line_height = 28
    image = PILImage.new("RGB", (1500, max(160, 100 + line_height * len(lines))), "#17202a")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1500, 66), fill="#243447")
    draw.ellipse((26, 25, 42, 41), fill="#ff6b6b")
    draw.ellipse((52, 25, 68, 41), fill="#ffd166")
    draw.ellipse((78, 25, 94, 41), fill="#06d6a0")
    draw.text((125, 20), Path(path).name, font=font, fill="#e8eef5")
    y = 88
    for number, line in lines:
        if number is not None:
            draw.text((28, y), str(number).rjust(4), font=small_font, fill="#7f8c8d")
        draw.text((120, y), line, font=small_font, fill="#dfe6e9")
        y += line_height
    output = SCREENSHOTS / output_name
    image.save(output)
    return output


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER, fontSize=22, leading=28, textColor=colors.HexColor("#16324f")))
styles.add(ParagraphStyle(name="SubtitleCenter", parent=styles["Normal"], alignment=TA_CENTER, fontSize=11, leading=16, textColor=colors.HexColor("#5b6770")))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontSize=16, leading=20, textColor=colors.HexColor("#0d6efd"), spaceBefore=8, spaceAfter=8))
styles.add(ParagraphStyle(name="BodySmall", parent=styles["BodyText"], fontSize=9.5, leading=14))
styles.add(ParagraphStyle(name="CodeSmall", fontName="Courier", fontSize=6.8, leading=8.5, leftIndent=4, rightIndent=4, backColor=colors.HexColor("#f5f7fa"), borderPadding=6, borderColor=colors.HexColor("#d9e1ea"), borderWidth=0.5, borderRadius=3))

weather_code_img = make_code_screenshot("src/views/WeatherView.vue", 1, 70, "weather-code.png")
api_code_img = make_code_screenshot("src/views/CountBookAPI.vue", 1, 90, "count-book-api-code.png")


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#d9e1ea"))
    canvas.line(0.6 * inch, 0.55 * inch, A4[0] - 0.6 * inch, 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#6c757d"))
    canvas.drawString(0.6 * inch, 0.35 * inch, "FIT5032 Assessed Lab 10 | Yuhan Pei | 36667528")
    canvas.drawRightString(A4[0] - 0.6 * inch, 0.35 * inch, f"Page {doc.page}")
    canvas.restoreState()


story = [
    Spacer(1, 0.55 * inch),
    Paragraph("FIT5032 Assessed Lab 10", styles["TitleCenter"]),
    Paragraph("API usage and creating a local JSON API", styles["SubtitleCenter"]),
    Spacer(1, 0.18 * inch),
    Paragraph("Student: Yuhan Pei (36667528)", styles["SubtitleCenter"]),
    Paragraph("Project: monash-library | Submission commit: lab10", styles["SubtitleCenter"]),
    Spacer(1, 0.35 * inch),
    Paragraph("Completed work", styles["Section"]),
    Paragraph("The Lab 10 requirements were completed in the existing Vue 3 project. Axios is installed, the weather page is available at <b>/WeatherCheck</b>, and the local JSON API is available at <b>/CountBookAPI</b> and <b>/GetAllBookAPI</b>.", styles["BodySmall"]),
    Spacer(1, 0.1 * inch),
]

checklist = [
    ["Requirement", "Evidence / implementation"],
    ["External API", "Axios request, city search, Celsius temperature, description, icon, loading and error states."],
    ["Weather route", "Route /WeatherCheck and BHeader link Get Weather."],
    ["Own API", "Axios loads authors.json and returns authorsCount, totalBooks, authors and timestamp as JSON."],
    ["Book API route", "Routes /CountBookAPI and /GetAllBookAPI with Count Book API navigation link."],
    ["Submission evidence", "Browser screenshots and source excerpts included below."],
]
table = Table(checklist, colWidths=[1.35 * inch, 5.6 * inch], repeatRows=1)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0d6efd")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
    ("LEADING", (0, 0), (-1, -1), 11),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#cfd8e3")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f8fc")]),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
story.extend([table, PageBreak()])

story.extend([
    Paragraph("Weather API implementation", styles["Section"]),
    Paragraph("The page uses the OpenWeatherMap endpoint when VITE_OPENWEATHER_API_KEY is configured. For a reproducible demonstration without committing a secret, it falls back to the free Open-Meteo endpoint and still returns the required city, temperature, description and icon.", styles["BodySmall"]),
    Spacer(1, 0.08 * inch),
    Image(str(weather_code_img), width=7.05 * inch, height=7.05 * inch * 0.63),
    PageBreak(),
    Paragraph("Local JSON API implementation", styles["Section"]),
    Paragraph("CountBookAPI loads the supplied authors.json data with axios, calculates the number of authors and books, and renders a formatted JSON response suitable for the assessed screenshot.", styles["BodySmall"]),
    Spacer(1, 0.08 * inch),
    Image(str(api_code_img), width=7.05 * inch, height=7.05 * inch * 0.63),
    PageBreak(),
])

weather_img = ROOT / "docs" / "screenshots" / "weather-clayton.png"
api_img = ROOT / "docs" / "screenshots" / "count-book-api.png"
story.extend([
    Paragraph("Browser evidence: WeatherCheck", styles["Section"]),
    Paragraph("Production preview at http://127.0.0.1:4173/WeatherCheck after searching for Clayton, AU.", styles["BodySmall"]),
    Spacer(1, 0.1 * inch),
    Image(str(weather_img), width=7.05 * inch, height=4.02 * inch),
    PageBreak(),
    Paragraph("Browser evidence: CountBookAPI", styles["Section"]),
    Paragraph("Production preview at http://127.0.0.1:4173/CountBookAPI showing 3 authors, 6 total books and the JSON response.", styles["BodySmall"]),
    Spacer(1, 0.1 * inch),
    Image(str(api_img), width=7.05 * inch, height=4.02 * inch),
    PageBreak(),
    Paragraph("Verification notes", styles["Section"]),
    Paragraph("npm run build: passed. Browser verification: WeatherCheck returned Clayton, AU at 22.3 °C with a weather icon; CountBookAPI returned success=true, authorsCount=3 and totalBooks=6. The existing project has three pre-existing ESLint unused-variable errors in JSONLab.vue, FirebaseRegisterView.vue and FirebaseSigninView.vue; they are unrelated to Lab 10 and do not prevent the production build.", styles["BodySmall"]),
])

doc = SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=0.6 * inch, leftMargin=0.6 * inch, topMargin=0.55 * inch, bottomMargin=0.72 * inch, title="FIT5032 Assessed Lab 10 Submission")
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(OUT)
