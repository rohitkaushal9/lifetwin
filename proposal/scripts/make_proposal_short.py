import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("Body", F + "segoeui.ttf"))
pdfmetrics.registerFont(TTFont("BodyB", F + "segoeuib.ttf"))
pdfmetrics.registerFont(TTFont("SerifB", F + "georgiab.ttf"))

INK = colors.HexColor("#1F2420")
MUTED = colors.HexColor("#5E655F")
GREEN = colors.HexColor("#2F5D3A")
LINE = colors.HexColor("#D9D6CE")
TINT = colors.HexColor("#F4F2EC")

title = ParagraphStyle("t", fontName="SerifB", fontSize=24, leading=29, textColor=INK)
sub = ParagraphStyle("s", fontName="Body", fontSize=11, leading=15, textColor=MUTED)
h1 = ParagraphStyle("h1", fontName="SerifB", fontSize=14, leading=19, textColor=INK, spaceBefore=16, spaceAfter=6, keepWithNext=1)
body = ParagraphStyle("b", fontName="Body", fontSize=10, leading=14.5, textColor=INK, spaceAfter=5)
small = ParagraphStyle("sm", fontName="Body", fontSize=8.8, leading=12.5, textColor=MUTED)
cell = ParagraphStyle("c", fontName="Body", fontSize=9.6, leading=13.5, textColor=INK)
cellb = ParagraphStyle("cb", parent=cell, fontName="BodyB")
cellh = ParagraphStyle("ch", parent=cell, fontName="BodyB", textColor=MUTED, fontSize=8.6)
cellr = ParagraphStyle("cr", parent=cell, alignment=2)
cellrb = ParagraphStyle("crb", parent=cellb, alignment=2)
bullet = ParagraphStyle("bl", parent=body, leftIndent=12, spaceAfter=2.5)
big = ParagraphStyle("big", fontName="SerifB", fontSize=20, leading=24, textColor=INK)
label = ParagraphStyle("lab", fontName="Body", fontSize=8.8, leading=12, textColor=MUTED)

W = letter[0] - 1.5 * inch
P = lambda t, st=cell: Paragraph(t, st)


def table(rows, widths, total_last=False):
    data = [[c if not isinstance(c, str) else P(c, cellh if i == 0 else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 6),
          ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE),
          ("LINEBELOW", (0, 0), (-1, 0), 0.9, INK)]
    if total_last:
        st += [("LINEABOVE", (0, -1), (-1, -1), 0.9, INK), ("BACKGROUND", (0, -1), (-1, -1), TINT)]
    t.setStyle(TableStyle(st))
    return t


def bullets(items):
    return [Paragraph(i, bullet, bulletText="\u2022") for i in items]


def footer(c, d):
    c.saveState()
    c.setFont("Body", 8)
    c.setFillColor(MUTED)
    c.drawString(0.75 * inch, 0.5 * inch, "LifeTwin  |  UX and UI design pricing  |  26 November 2026")
    c.drawRightString(letter[0] - 0.75 * inch, 0.5 * inch, f"Page {d.page}")
    c.restoreState()


s = []
s.append(Paragraph("LifeTwin", ParagraphStyle("k", fontName="BodyB", fontSize=10, textColor=GREEN, spaceAfter=6)))
s.append(Paragraph("UX and UI design: pricing", title))
s.append(Spacer(1, 4))
s.append(Paragraph("Mobile app", sub))
s.append(Spacer(1, 12))

meta = Table([
    [P("Prepared for", label), P("Prepared by", label), P("Date", label)],
    [P("LifeTwin", cellb), P("Rohit Kaushal", cellb), P("26 Nov 2026", cellb)],
], colWidths=[W / 3] * 3)
meta.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, 0), 0.9, INK), ("LINEBELOW", (0, 1), (-1, 1), 0.5, LINE),
                          ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 5)]))
s.append(meta)
s.append(Spacer(1, 14))

summ = Table([
    [P("Total price", label), P("Timeline", label)],
    [P("$2,000", big), P("2 to 3 weeks", big)],
    [P("Fixed price, UX and UI", small), P("From the start of work", small)],
], colWidths=[W / 2] * 2)
summ.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TINT), ("LEFTPADDING", (0, 0), (-1, -1), 12),
                          ("TOPPADDING", (0, 0), (-1, 0), 10), ("BOTTOMPADDING", (0, -1), (-1, -1), 12),
                          ("LINEAFTER", (0, 0), (0, -1), 0.5, LINE)]))
s.append(summ)

s.append(Paragraph("Modules and screens included", ParagraphStyle("h1n", parent=h1, keepWithNext=0)))
def L(*items):
    return "<br/>".join("•&nbsp;&nbsp;" + i for i in items)

mods = [
    ["Module", "Screens"],
    ["Onboarding and sign up", L("Welcome", "Your name", "Your goals", "Birthday", "Sex at birth", "Height and weight",
                                 "Activity level", "Background", "Eating style", "Food allergies",
                                 "Your plan is ready", "Create account", "Sign in", "Email confirmation",
                                 "Join a household (invite)")],
    ["Setup", L("Who's at your table (family setup)", "Add a family member", "Food style", "Health context")],
    ["Home", L("Home dashboard", "Family member switcher", "Up next and suggestions", "Notifications")],
    ["Meal plan and cooking", L("Weekly plan", "Swap a meal", "Replace a meal", "Meal detail and recipe", "Cook mode",
                                "Weekend meal prep", "Suggestions", "My meals", "Log a meal")],
    ["Shopping and kitchen", L("Shopping list", "Send to Instacart", "Kitchen inventory", "Fridge view")],
    ["Scan and food", L("Scan: product barcode", "Scan: fridge photo", "Scan: restaurant menu", "Product result",
                        "Fridge result", "Restaurant best picks", "Dine (menu match)", "Joyful Bites search",
                        "Joyful Bites result")],
    ["Ask and insights", L("Ask sheet with suggested questions", "Ask full screen and answer", "Progress", "Trends",
                           "Weekly assessment", "Health Copilot weekly brief", "Experiments", "Experiment check-in",
                           "Health Memory", "Add a moment", "Log a reading")],
    ["Family and health data", L("Family", "Member health profile", "Edit profile", "Profile summary",
                                 "Connect devices", "Lab report upload", "Confirm lab values")],
    ["Safety and trust", L("Urgent (call 911)", "Sources", "Privacy and data")],
    ["Settings", L("Settings", "Notification settings", "Delete account")],
    ["States", L("Empty, loading, error, camera permission and fallback states across all modules",
                 "First day with no data", "No lab report yet", "Allergies not answered")],
    ["Play Store listing", L("App icon", "Feature graphic", "Phone screenshots for the store listing")],
]
s.append(table(mods, [1.9 * inch, W - 1.9 * inch]))
s.append(Spacer(1, 5))
s.append(Paragraph("Around 110 screens in total, including key states and the Play Store listing.", ParagraphStyle("tot", parent=body, fontName="BodyB")))

s.append(Paragraph("What is included in UX and UI", h1))
sub_h = ParagraphStyle("sh", fontName="BodyB", fontSize=10.5, leading=14, textColor=GREEN, spaceBefore=4, spaceAfter=3, keepWithNext=1)
s.append(Paragraph("UX", sub_h))
s += bullets([
    "Review of the current app against the product brief",
    "Information architecture for the whole app",
    "Improved user flows for onboarding, Home, meal plan, shopping, scan and Ask LifeTwin",
    "Shorter onboarding that shows value sooner",
    "Clear navigation and one name per feature",
    "Clear Home: what to do now, at a glance",
    "Family clarity: always clear whose view you are in",
    "Lab report flow: upload, confirm values and see how the plan changes",
    "Progressive profile forms: edit one section at a time",
    "Empty, loading, error and fallback states for every module",
    "Allergy and safety rules built into every flow",
    "Child-friendly experience with kid-safe wording and no calorie numbers",
    "Trust: sources, evidence grades and a clear Urgent screen",
    "UX writing: simple, human wording across the app",
    "Accessibility: screen-reader order, dynamic text size and no colour-only status",
])
s.append(Paragraph("UI", sub_h))
s += bullets([
    "Visual direction, approved before final design",
    "Colour palette, typography and spacing system",
    "Consistent icon set",
    "Food photography and illustration direction",
    "Design system: buttons, cards, inputs, lists, tabs, sheets and alerts, with all their states",
    "Final high-fidelity mobile design (iPhone and Android)",
    "Layouts that adapt to small and large phone sizes",
    "Loading and transition patterns",
    "Readable text sizes and accessible contrast",
    "Clickable prototype of the main flows",
    "Play Store listing graphics: app icon, feature graphic and screenshots",
    "Figma handoff with reusable components for your developers",
])

s.append(Paragraph("Payment", h1))
pay = [
    ["Milestone", "Amount (USD)"],
    ["Advance, before work starts", P("$500", cellr)],
    ["At final handoff", P("$1,500", cellr)],
    [P("Total", cellb), P("$2,000", cellrb)],
]
s.append(table(pay, [W - 1.6 * inch, 1.6 * inch], total_last=True))
s.append(Spacer(1, 4))
s.append(Paragraph("Payment in USD by Wise, Payoneer or bank wire.", small))

doc = SimpleDocTemplate(sys.argv[1], pagesize=letter, leftMargin=0.75 * inch, rightMargin=0.75 * inch,
                        topMargin=0.7 * inch, bottomMargin=0.85 * inch,
                        title="LifeTwin UX and UI design pricing", author="Rohit Kaushal")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("ok")
