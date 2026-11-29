import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

F = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("Body", F + "segoeui.ttf"))
pdfmetrics.registerFont(TTFont("BodyB", F + "segoeuib.ttf"))
pdfmetrics.registerFont(TTFont("BodyL", F + "segoeuil.ttf"))
pdfmetrics.registerFont(TTFont("Serif", F + "georgia.ttf"))
pdfmetrics.registerFont(TTFont("SerifB", F + "georgiab.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("Body", normal="Body", bold="BodyB", italic="Body", boldItalic="BodyB")

INK = colors.HexColor("#1F2420")
MUTED = colors.HexColor("#5E655F")
GREEN = colors.HexColor("#2F5D3A")
LINE = colors.HexColor("#D9D6CE")
TINT = colors.HexColor("#F4F2EC")

title = ParagraphStyle("t", fontName="SerifB", fontSize=26, leading=31, textColor=INK)
sub = ParagraphStyle("s", fontName="Body", fontSize=11.5, leading=16, textColor=MUTED)
h1 = ParagraphStyle("h1", fontName="SerifB", fontSize=16, leading=21, textColor=INK, spaceBefore=18, spaceAfter=8, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="BodyB", fontSize=11, leading=15, textColor=GREEN, spaceBefore=10, spaceAfter=4, keepWithNext=1)
body = ParagraphStyle("b", fontName="Body", fontSize=10, leading=14.5, textColor=INK, spaceAfter=6)
small = ParagraphStyle("sm", fontName="Body", fontSize=8.8, leading=12.5, textColor=MUTED)
cell = ParagraphStyle("c", fontName="Body", fontSize=9.3, leading=13, textColor=INK)
cellb = ParagraphStyle("cb", parent=cell, fontName="BodyB")
cellh = ParagraphStyle("ch", parent=cell, fontName="BodyB", textColor=MUTED, fontSize=8.6)
cellr = ParagraphStyle("cr", parent=cell, alignment=2)
cellrb = ParagraphStyle("crb", parent=cellb, alignment=2)
bullet = ParagraphStyle("bl", parent=body, leftIndent=12, bulletIndent=0, spaceAfter=3)
big = ParagraphStyle("big", fontName="SerifB", fontSize=20, leading=24, textColor=INK)
label = ParagraphStyle("lab", fontName="Body", fontSize=8.8, leading=12, textColor=MUTED)

W = letter[0] - 1.5 * inch


def P(t, s=cell):
    return Paragraph(t, s)


def table(rows, widths, header=True, total_last=False):
    data = []
    for i, r in enumerate(rows):
        st = cellh if (header and i == 0) else cell
        data.append([c if not isinstance(c, str) else P(c, st) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE),
    ]
    if header:
        style += [("LINEBELOW", (0, 0), (-1, 0), 0.9, INK)]
    if total_last:
        style += [("LINEABOVE", (0, -1), (-1, -1), 0.9, INK), ("BACKGROUND", (0, -1), (-1, -1), TINT)]
    t.setStyle(TableStyle(style))
    return t


def bullets(items):
    return [Paragraph(i, bullet, bulletText="\u2022") for i in items]


def footer(c, d):
    c.saveState()
    c.setFont("Body", 8)
    c.setFillColor(MUTED)
    c.drawString(0.75 * inch, 0.5 * inch, "LifeTwin  |  UX and UI redesign proposal  |  26 November 2026")
    c.drawRightString(letter[0] - 0.75 * inch, 0.5 * inch, f"Page {d.page}")
    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.line(0.75 * inch, 0.65 * inch, letter[0] - 0.75 * inch, 0.65 * inch)
    c.restoreState()


s = []
s.append(Paragraph("LifeTwin", ParagraphStyle("k", fontName="BodyB", fontSize=10, textColor=GREEN, spaceAfter=6)))
s.append(Paragraph("UX and UI redesign proposal", title))
s.append(Spacer(1, 6))
s.append(Paragraph("Mobile app: scope, modules, timeline and pricing", sub))
s.append(Spacer(1, 14))

meta = Table([
    [P("Prepared for", label), P("Prepared by", label), P("Date", label), P("Valid until", label)],
    [P("LifeTwin", cellb), P("Rohit Kaushal", cellb), P("26 Nov 2026", cellb), P("10 Dec 2026", cellb)],
], colWidths=[W / 4] * 4)
meta.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, 0), 0.9, INK), ("LINEBELOW", (0, 1), (-1, 1), 0.5, LINE),
                          ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 5)]))
s.append(meta)
s.append(Spacer(1, 18))

summ = Table([
    [P("Total price", label), P("Timeline", label), P("Screens", label)],
    [P("$2,000", big), P("2 weeks", big), P("15 + 5", big)],
    [P("UX $800 + UI $1,200, fixed", small), P("10 working days", small), P("Key screens + key states", small)],
], colWidths=[W / 3] * 3)
summ.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TINT), ("LEFTPADDING", (0, 0), (-1, -1), 12),
                          ("TOPPADDING", (0, 0), (0, 0), 10), ("TOPPADDING", (0, 0), (-1, 0), 10),
                          ("BOTTOMPADDING", (0, -1), (-1, -1), 12),
                          ("LINEAFTER", (0, 0), (1, -1), 0.5, LINE)]))
s.append(summ)

s.append(Paragraph("1. Goal", h1))
s.append(Paragraph(
    "LifeTwin has a rich feature set. This project makes the core of the app feel simple, honest and safe for a busy "
    "family: a clear Home, a shorter path to value in onboarding, visible links between lab results and advice, "
    "consistent navigation and naming, and a calm visual style built for parents and adults managing their health.", body))
s.append(Paragraph(
    "The work covers the 15 screens that matter most, plus a design system, so your team can build the remaining "
    "screens in the same style.", body))

s.append(Paragraph("2. Modules and screens included", ParagraphStyle("h1n", parent=h1, keepWithNext=0)))
mods = [
    ["Module", "Screens included", "Count"],
    ["Entry and onboarding", "Welcome, Onboarding: name and goals, Onboarding: body and activity, Onboarding: food allergies, Your plan is ready, Create account", "6"],
    ["Home", "Home dashboard (daily view, family switcher, up next)", "1"],
    ["Plan and cook", "Weekly plan, Meal detail and recipe", "2"],
    ["Shopping", "Shopping list", "1"],
    ["Food intelligence", "Scan (product, fridge, restaurant modes in one screen), Joyful Bites (cravings)", "2"],
    ["Health data", "Lab report upload and confirm values", "1"],
    ["Insights", "Progress", "1"],
    ["Ask LifeTwin", "Ask LifeTwin answer view (allergy first, sources, evidence grade)", "1"],
    [P("Total", cellb), "", P("15", cellb)],
]
s.append(table(mods, [1.55 * inch, W - 1.55 * inch - 0.6 * inch, 0.6 * inch], total_last=True))

s.append(Paragraph("Key states included", h2))
states = [
    ["State", "Why it matters"],
    ["Home on day one (no data yet)", "No score is shown until real data exists"],
    ["Empty weekly plan", "Clear first step to plan the week"],
    ["No lab report yet", "Advice falls back to goals and allergies, with a prompt to upload"],
    ["Allergies not answered", "Shown as unknown, never as \"no allergies\""],
    ["AI or integration unavailable", "Plain-language fallback with a way forward"],
]
s.append(table(states, [2.4 * inch, W - 2.4 * inch]))

s.append(Paragraph("3. What is included in UX and UI", h1))

s.append(Paragraph("UX: $800", h2))
s += bullets([
    "Review of the current build against the product brief, with findings",
    "User flows for the 4 main journeys: onboarding, Home, weekly plan, shopping",
    "Navigation model: one tab bar on every screen, one name per feature",
    "Home hierarchy: one clear \"what now\" for a busy parent",
    "Multi-person clarity: whose view you are in, on every screen",
    "UX writing for all 15 screens and 5 states",
    "Logic for the 5 key states listed above",
])
s.append(Paragraph("UI: $1,200", h2))
s += bullets([
    "One visual direction, shown on the Home screen for approval",
    "Design system: colours, typography, icons, buttons, cards, inputs, list items, tab bar",
    "High-fidelity design of the 15 screens and 5 states (iPhone)",
    "Accessible contrast and text sizes suited to all adult ages",
    "Figma handoff: organised file, reusable components and spacing specs",
])

s.append(Paragraph("Price", h2))
price = [
    ["Item", "Price (USD)"],
    ["UX design", P("$800", cellr)],
    ["UI design", P("$1,200", cellr)],
    [P("Total, fixed price", cellb), P("$2,000", cellrb)],
]
s.append(table(price, [W - 1.4 * inch, 1.4 * inch], total_last=True))

s.append(Paragraph("4. Timeline: 2 weeks", h1))
tl = [
    ["Days", "Work", "Your part"],
    ["1 to 2", "Review of the build, user flows, navigation and Home structure", "Approve flows by day 3"],
    ["3", "Visual direction on the Home screen", "Approve within 24 hours"],
    ["4 to 5", "Design system", ""],
    ["6 to 8", "First 8 screens: Welcome, onboarding (3), plan ready, create account, Home, weekly plan", "Review round 1 within 24 hours"],
    ["9", "Remaining 7 screens, plus fixes from round 1", "Review round 2 within 24 hours"],
    ["10", "5 key states, final fixes, Figma handoff", "Project closed"],
]
s.append(table(tl, [0.75 * inch, W - 0.75 * inch - 1.9 * inch, 1.9 * inch]))

s.append(Paragraph("5. Payment", h1))
pay = [
    ["Milestone", "Share", "Amount (USD)"],
    ["Advance, before work starts", "25%", P("$500", cellr)],
    ["At final handoff (day 10)", "75%", P("$1,500", cellr)],
    [P("Total", cellb), "", P("$2,000", cellrb)],
]
s.append(table(pay, [W - 2.4 * inch, 1.0 * inch, 1.4 * inch], total_last=True))
s.append(Spacer(1, 4))
s.append(Paragraph("Payment in USD by Wise, Payoneer or bank wire. Work starts once the advance is received.", small))

s.append(Paragraph("6. Additional work", h1))
extra = [
    ["Item", "Price (USD)"],
    ["Each additional screen in the same style", P("$120 per screen", cellr)],
    ["Extra review rounds, new features or changes after approval", P("$40 per hour", cellr)],
]
s.append(table(extra, [W - 1.8 * inch, 1.8 * inch]))
s.append(Spacer(1, 4))
s.append(Paragraph(
    "Screens available as additional work include: Family and member profile, Profile edit, Quick setup, Food style, "
    "Health context, Notifications, Cook mode, Meal prep, Suggestions, Inventory (Stock), Dine (menu match), Log meal, "
    "Scan result, Trends, Weekly assessment, Health Copilot, Experiments, Health Memory, Connect devices, Urgent, "
    "Sources, Privacy and data, Settings, Invite, Sign in.", small))

s.append(Paragraph("7. Not included", h1))
s += bullets([
    "Screens not listed in section 2 (available at $120 per screen)",
    "Tablet and desktop layouts",
    "Marketing website",
    "App icon, illustrations and photography",
    "Clickable prototype",
    "Development and testing of the app",
    "Clinical or legal review of health wording (your clinical reviewer signs off before launch)",
])

s.append(Paragraph("8. What I need from you", h1))
s += bullets([
    "Build access (TestFlight) and a demo account on day 1",
    "Screenshots or access to screens not shown in the recording",
    "Logo files and any brand guidelines",
    "One person who gives final approval",
    "Feedback within 24 hours at each review step",
])

terms = [Paragraph("9. Terms", h1)] + bullets([
    "Fixed price for the scope in section 2. Two review rounds in total.",
    "The visual direction is fixed once approved on day 3. A change of style later is billed as additional work.",
    "If feedback takes longer than 24 hours, delivery moves by the same number of days.",
    "Design files and rights transfer to LifeTwin after full payment.",
    "This proposal is valid until 10 December 2026.",
])
s.append(KeepTogether(terms))

s.append(Spacer(1, 20))
sig = Table([
    [P("Accepted for LifeTwin", label), "", P("Rohit Kaushal", label)],
    ["", "", ""],
    [P("Name, signature and date", small), "", P("Signature and date", small)],
], colWidths=[W * 0.45, W * 0.1, W * 0.45], rowHeights=[14, 26, 14])
sig.setStyle(TableStyle([("LINEBELOW", (0, 1), (0, 1), 0.7, INK), ("LINEBELOW", (2, 1), (2, 1), 0.7, INK),
                         ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
s.append(KeepTogether(sig))

out = sys.argv[1]
doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=0.75 * inch, rightMargin=0.75 * inch,
                        topMargin=0.75 * inch, bottomMargin=0.9 * inch,
                        title="LifeTwin UX and UI redesign proposal", author="Rohit Kaushal")
doc.build(s, onFirstPage=footer, onLaterPages=footer)
print("ok", out)
