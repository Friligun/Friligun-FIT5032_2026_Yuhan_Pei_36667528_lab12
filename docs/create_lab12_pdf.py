from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "FIT5032_Lab12_Submission_Yuhan_Pei_36667528.pdf"
ACTION_IMAGE = ROOT / "docs" / "screenshots" / "lab12-actions-success.png"
PAGES_IMAGE = ROOT / "docs" / "screenshots" / "lab12-pages-live.png"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER, fontSize=22, leading=28, textColor=colors.HexColor("#16324f")))
styles.add(ParagraphStyle(name="SubtitleCenter", parent=styles["Normal"], alignment=TA_CENTER, fontSize=11, leading=16, textColor=colors.HexColor("#5b6770")))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontSize=16, leading=20, textColor=colors.HexColor("#0d6efd"), spaceBefore=8, spaceAfter=8))
styles.add(ParagraphStyle(name="BodySmall", parent=styles["BodyText"], fontSize=9.5, leading=14))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#d9e1ea"))
    canvas.line(0.6 * inch, 0.55 * inch, A4[0] - 0.6 * inch, 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#6c757d"))
    canvas.drawString(0.6 * inch, 0.35 * inch, "FIT5032 Assessed Lab 12 | Yuhan Pei | 36667528")
    canvas.drawRightString(A4[0] - 0.6 * inch, 0.35 * inch, f"Page {doc.page}")
    canvas.restoreState()


repo_url = "https://github.com/Friligun/Friligun-FIT5032_2026_Yuhan_Pei_36667528_lab12"
pages_url = "https://friligun.github.io/Friligun-FIT5032_2026_Yuhan_Pei_36667528_lab12/"
actions_url = "https://github.com/Friligun/Friligun-FIT5032_2026_Yuhan_Pei_36667528_lab12/actions/runs/31294521663"

requirements = [
    ["Lab requirement", "Evidence / status"],
    ["12.1: workflow triggered by push to main", "Completed in .github/workflows/deploy.yml"],
    ["12.1: npm ci, build, and gh-pages deployment", "Completed; successful run shown on page 2"],
    ["12.1: GitHub Pages link", pages_url + " (live; verified HTTP 200)"],
    ["12.2: TTBF research", "Answer on page 3"],
    ["12.2: Hotlinking research", "Answer on page 4"],
]
table = Table(requirements, colWidths=[2.45 * inch, 4.5 * inch], repeatRows=1)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0d6efd")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 8.3),
    ("LEADING", (0, 0), (-1, -1), 11),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#cfd8e3")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f8fc")]),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))

story = [
    Spacer(1, 0.35 * inch),
    Paragraph("FIT5032 Assessed Lab 12", styles["TitleCenter"]),
    Paragraph("GitHub Actions, GitHub Pages and web-performance research", styles["SubtitleCenter"]),
    Spacer(1, 0.12 * inch),
    Paragraph("Student: Yuhan Pei (36667528)", styles["SubtitleCenter"]),
    Paragraph("Repository: Friligun/Friligun-FIT5032_2026_Yuhan_Pei_36667528_lab12", styles["SubtitleCenter"]),
    Spacer(1, 0.28 * inch),
    Paragraph("Submission requirements checklist", styles["Section"]),
    table,
    Spacer(1, 0.18 * inch),
    Paragraph(f"Repository: <b>{repo_url}</b>", styles["BodySmall"]),
    Paragraph(f"GitHub Pages target: <b>{pages_url}</b>", styles["BodySmall"]),
    Paragraph(f"Successful Actions run: <b>{actions_url}</b>", styles["BodySmall"]),
    Paragraph("The workflow builds the Vite application, creates the SPA fallback and deploys dist to gh-pages. GitHub Pages is configured to publish gh-pages from the repository root, and the public Pages URL was verified with HTTP 200.", styles["BodySmall"]),
    PageBreak(),
    Paragraph("12.1 Evidence: GitHub Actions deployment", styles["Section"]),
    Paragraph("The run was triggered by a push to main and completed successfully. The run summary shows the build-and-deploy job, commit 4bdf0ab and the deploy.yml workflow.", styles["BodySmall"]),
    Spacer(1, 0.1 * inch),
    Image(str(ACTION_IMAGE), width=7.05 * inch, height=6.8 * inch),
    PageBreak(),
    Paragraph("12.1 Evidence: GitHub Pages publication", styles["Section"]),
    Paragraph("GitHub repository Settings confirms that the site is live at the required GitHub Pages URL. The publishing source is gh-pages and the root folder.", styles["BodySmall"]),
    Spacer(1, 0.1 * inch),
    Image(str(PAGES_IMAGE), width=7.05 * inch, height=5.22 * inch),
    PageBreak(),
    Paragraph("12.2 Research: TTBF", styles["Section"]),
    Paragraph("Time to First Byte (TTFB) is the elapsed time from a browser request until the first response byte arrives. It reflects connection setup, server processing and waiting time before the response begins.", styles["BodySmall"]),
    Paragraph("Ways to reduce TTFB: use a CDN or edge cache; cache HTML and API responses with suitable Cache-Control policies; optimise database queries and middleware; keep connections warm and use HTTP/2 or HTTP/3; reduce redirects and configure DNS, TLS and hosting regions appropriately; and measure changes with DevTools, Lighthouse, WebPageTest or the Resource Timing API.", styles["BodySmall"]),
    Spacer(1, 0.08 * inch),
    Paragraph("Sources: web.dev/articles/ttfb; developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming", styles["BodySmall"]),
    PageBreak(),
    Paragraph("12.2 Research: Hotlinking", styles["Section"]),
    Paragraph("Hotlinking occurs when another website embeds an asset directly from your server. Visitors to that site consume your bandwidth and the asset may be shown outside its intended context.", styles["BodySmall"]),
    Paragraph("Ways to prevent it: enable CDN or object-storage hotlink protection; use signed, short-lived URLs for private or expensive assets; apply CDN access rules, rate limits and trusted-origin allowlists; keep sensitive files private behind authenticated endpoints; and use thumbnails, watermarks and monitoring for public images. CORS alone is not reliable hotlink prevention because it controls browser reads, not server downloads.", styles["BodySmall"]),
    Paragraph("For GitHub Pages, there is no server-side .htaccess or application middleware. Keep private assets off Pages and use a CDN or object store when signed URLs or referer-based protection are required.", styles["BodySmall"]),
    Spacer(1, 0.08 * inch),
    Paragraph("Sources: developers.cloudflare.com/waf/tools/hotlink-protection; docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html", styles["BodySmall"]),
]

doc = SimpleDocTemplate(str(OUT), pagesize=A4, rightMargin=0.6 * inch, leftMargin=0.6 * inch, topMargin=0.55 * inch, bottomMargin=0.72 * inch, title="FIT5032 Assessed Lab 12 Submission")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
