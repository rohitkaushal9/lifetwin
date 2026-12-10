# Figma file and design decisions

File: **Demo Life** — https://www.figma.com/design/qvH53SF8CMtOV3EklOPoGp
Team: "Demo" (Starter plan → max 3 pages, Figma MCP call limit hit once; upgrade to Professional recommended). Login is the Antier-email Figma account.

## Pages
| Page | Id | Contents |
|---|---|---|
| 01 UX: flows and structure | 0:1 | 1 App map (6:19), 2 Navigation (4:2), 3 Home structure (7:2), 4 User flows (4:134), 5 Brief and video coverage (8:2) |
| 02 UI: visual direction and design system | 2:4 | Logo board (6:2, mark component 6:10, lockup 6:17), Direction A board (11:322, screen 11:5), Direction B board (12:327, screen 12:5), Direction C screens: Home 16:5, Scan result 17:5, Cook mode 18:5, Meal detail 20:57, concept column 18:67; Direction C2: Home 24:5, Scan result 33:5, Cook mode 34:5, Meal detail 35:5 |
| 03 Screens, states and Play Store | 2:5 | empty |

Screenshots of every board: `design/screenshots/`. Photos (Figma AI generated, full size): `design/photos/`.

Image hashes in the file: dal 3b6d7458c9621a74e7530d89ebb12e58c73b5ba4, poha d5e7d62d6744b662b15e3eafd916bd85f3515b41, chicken 074577203c557e1250fb2c8a076505f58a9dda20, granola bf54308ee108da6a5ed974e21078b9b8c68e0088, rice 7e8463d2d43e9528abd1e5e6e694298761f0278a.

## Rules we follow
- Follow BOTH the brief and the recording; skip nothing; every decision has a "why" with its source.
- No client name in Figma (sample family: Alex (you), Jordan, Maya 8 with tree-nut allergy, Ray with lab report 12 Nov).
- No pill chips, no 3D clip-art, no sparkles, no gradients/glass, no eyebrows everywhere, no em dashes.
- Fonts: SF Pro in the app; Figma uses Inter (SF Pro does not render for the client on Windows). Headlines in B/C: Newsreader.

## Structure decisions (page 01)
Tabs: Home, Plan, Scan (raised centre), Progress, Shop. Ask LifeTwin in the header. Whose-view switcher always in the header. Family / health / settings from the avatar. Joyful Bites from Plan and a Home row. Home order: header, week strip, next meal, today's plan + suggested, shopping + this week, score only after 3 days, family, cravings. 68 screens in the app map.

## Directions (page 02)
- **A Refined green**: white, #2F7A27 (logo sprout), system font. Safe.
- **B Warm, food-first**: #FAF6EF, herb #2E5A3A, tomato #B5472F, Newsreader headlines.
- **C The Family Table (recommended, signature)**: paper #F6F1E8, surface #FFFDF8, herb #234A33, tomato #B8452C, saffron #9A5B00; seats A #234A33, J #8A5A2B, M #3E6A8A, R #7A4E6E.
  Signature moves: Tonight card with the family seated (each person's adjustment), lab-report thread ("From his lab report, 12 Nov"), plate that fills instead of a score, week of plates, "Who can eat this?" scan verdicts (allergy first), cook mode with per-person step notes, hands-free, timers.
  Home was restructured (user feedback 30 Nov: full-bleed hero did not read as Home) → greeting + week + Tonight card; full-bleed moved to Meal detail.

## Next (from R&D, not yet applied)
1 Floating Liquid Glass tab bar (iOS 26). 2 Plate/meal states with icons + labels (Differentiate Without Color). 3 Large-text Home variant. 4 Privacy lines on lab upload. 5 "Screen stays on" in cook mode. 6 Seasonal dish (cabbage dumplings) + imperfect home-cooking photo style. 7 Research board.

## Direction C2: original LifeTwin system (30 Nov 2026), Home = node 24:5 on page 02
Why: C's look matched the 2026 AI default (cream + serif + forest green). C2 keeps C's concept and builds the look from LifeTwin's own world.
- Colour = people: Alex #1F7A45 (also brand), Jordan #2B4FB8, Maya #8E3A8C, Ray #B8731A. UI chrome neutral: bg #F4F4F0, surface #FFFFFF, table #E6E3DA, ink #121412, ink2 #5C605A, line #DCDCD4. Primary buttons ink black.
- Type: Familjen Grotesk (UI, headlines) + IBM Plex Mono (dates, quantities, lab values, like a lab report). No serif.
- The table (top view): tonight's dish as an overhead photo on a round table, the family seated around it with their colour and a status badge.
- Status by shape, not colour: filled + check = fits, half-filled = adjusted, slash = not for them (Differentiate Without Color).
- Plates everywhere: week of plates (4 meal segments each), today's plate (eaten solid, next dashed, planned light).
- Lab report block set in mono with the values in use; "Not a diagnosis".
- Floating Liquid Glass tab bar (iOS 26).
Headline is the job ("Dinner for four at 7:00"); greeting kept small in mono (brief 6.2 still satisfied).

### C2 applied to Scan, Cook, Meal detail (4 Dec 2026)
- **Scan result (33:5)**: the scanned item sits on the same round family table as Home; each seat shows its verdict by shape (Maya slash, Ray half, Alex/Jordan check). Verdict rows ordered allergy first, each with the person's colour bar and a mono reason ("Tree-nut allergy, from her profile", Ray's sodium target from the 12 Nov lab report). Key reads "fits / sometimes / not for them". Better nut-free option fits all 4. Source line with evidence grade + "Not a diagnosis". Why: brief scan + safety rules (allergy first, cite source, never diagnose); video issue of a single-person verdict.
- **Cook mode (34:5)**: ink background for the kitchen, large Familjen step text, mono quantities, 7-step progress, Ray's upcoming step note in his colour with the lab-report reason, mono timer, voice "next/back" and "Screen stays on while you cook" (R&D item 5, done).
- **Meal detail (35:5)**: full-bleed overhead photo on top, plain sheet below (no gradient over the photo); "Made for everyone at the table" reuses Home's seat rows, status key and Start cooking / Swap.
- Home: dashed "next" segments (today plate 24:197, day 15 plate 24:128) lightened to ink at 35%.

## Logo directions (4 Dec 2026), board 38:5 on page 02 (above everything, y -1027)
Client asked Rohit for a new logo. Logo design is NOT in the signed agreement: quote it separately in writing before delivering (suggested $150-250 for 10 directions, 1 refined final, app icon sizes).
Marks hand-drawn as vectors (no Figma AI, nothing to disclose under 9.4). Each card: app icon at 112/56/32 + horizontal lockup in Familjen Grotesk Bold.
Keywords used (from the brief): family at one table; twin / pair; the loop (Plan, Shop, Cook, Track, Learn, Adjust); calm, warm, not a diet; grounded in your results. Avoid: heart + leaf, apple, scale, tape, DNA, sparkles, gradients.
01 Two leaves (green) · 02 The table (ink + 4 seat colours, ties to C2) · 03 One loop (tomato; six plates, reads a little like a life ring) · 04 Side by side (cobalt; also reads as "Hi") · 05 Two spoons (plum) · 06 Parent and sprout (saffron) · 07 Overlap (teal; check Mastercard-like resemblance) · 08 Lab to leaf (charcoal + lime) · 09 Family bowl (cranberry) · 10 Home plate (navy + coral; most generic).
Screenshot (round 1, removed): was 50-logo-directions-10.png

### Round 2 (4 Dec 2026), board 41:5 replaces 38:5
Rohit likes 01, 02, 04, 06; favourite 04. Dropped 03, 05, 07, 08, 09, 10.
- 04 Side by side: 04a original (reads "Hi"), 04b Twins (equal people, arm curves like a smile), 04c Family of three (person colours, light tile; also reads "Hi"), 04d Leaf people (04 + 01).
- 01 Two leaves: 01a original, 01b Open arms (head above leaves), 01c On the plate.
- 02 The table: 02a original, 02b Brand green (white table, green plate), 02c Light with big seats.
- 06 Parent and sprout: 06a original, 06b Green, 06c From the seed (ink tile).
Screenshot: design/screenshots/51-logo-directions-round2.png
Colour reasons are on each card (mono "Colour:" block). Logic: every logo colour is a colour the app already uses. Green #1F7A45 = current logo continuity + Alex ("you"), white passes AA 5.3:1. Cobalt #2B4FB8 = Jordan; trust and calm, differs from green/orange nutrition apps, white 7.2:1. Saffron #B8731A = Ray; warm cooking tone without terracotta. Ink #121412 = primary buttons / cook mode. #F4F4F0 = app background (needs border on white home screens). #E6E3DA = table colour. Lighter tint of the same hue = the twin / second person.

### Round 3 (4 Dec 2026), board 43:5 replaces 41:5
Rohit: keep the picks, no variations of old logos; wants new, more thoughtful ideas. Board = "Your picks" (04 Side by side, 01 Two leaves, 02 The table, 06 Parent and sprout, originals) + "New ideas":
N1 Peas in a pod (pea green; idiom = alike = twin, pod = family) · N2 Mirror plate (cobalt; solid half you, outline half your data twin) · N3 Shared bite (saffron; cookie with big + small bite, Joyful Bites) · N4 Report to leaf (ink + green; lab report dog-ear is a leaf; reads like a generic file icon when small) · N5 Avocado halves (natural colours; one meal, each person; avoids nuts) · N6 Twin loop (plum; two people on one infinity loop, habits not diet) · N7 Two chairs (ink on white; adult chair + high chair; too busy at small sizes).
Every card carries a colour reason. Screenshot: design/screenshots/52-logo-picks-and-new-ideas.png

### Round 4 (4 Dec 2026), board 45:5 replaces 43:5
Rohit: of the new ideas only N6 Twin loop; no food/fruit/veg. What he loves in 04: health (H) + two people + LifeTwin in one simple shape. Research: "two people forming a plus" already exists (Dribbble, Vitality Healthcare); Twin Health (digital twin competitor) uses colourful heart shapes; health logos are moving away from crosses toward human figures, circles (wholeness), upward movement. So: no plus of people, no hearts, no food.
Your picks: 04, N6, 01, 02, 06. New: N8 Smiling ü (cobalt; the two i's of LifeTwin join into a smile) · N9 W for Twin (saffron; two people arms up; reads more as "YY") · N10 Twin pulse (ink + green; heartbeat peaks are a tall and a small person) · N11 Reflection (teal; person + mirror image; weak, reads like a divide sign) · N12 Circle of two (green; arms make one circle) · N13 Half data (ink + cobalt dots; half solid you, half data twin; dots vanish at 32 px).
Screenshot: design/screenshots/53-logo-round4-people-health-twin.png

### Colourways (4 Dec 2026), board 46:5 replaces 45:5
Kept: 04 Side by side, N8 Smiling ü, N6 Twin loop, N10 Twin pulse, N12 Circle of two, N11 Reflection, 02 The table, 06 Parent and sprout (Rohit said "04, zero and 6": both 06 and N6 kept until he confirms). Erased: 01, N9, N13.
Each logo shown in 5 brand colourways (tile, small tile, mark on white). Colour tests: (1) white text passes WCAG AA 4.5:1 so it can be the app's button colour, (2) distinct in the App Store (nutrition apps are green/orange; Twin Health multicolour hearts), (3) fits "colour = people" (brand colour that equals a person colour forces that person to change colour).
- Cobalt #2B4FB8 (tint #BFD0FF) 7.2:1: trust/calm, distinct; trade-off Jordan needs a new colour.
- Green #1F7A45 (#A8D5B5) 5.3:1: continuity with current app; trade-off most common in category, Alex's colour.
- Teal #0F6E6E (#8FCFC6) 6.0:1: between health green and trust blue, rare, no person conflict; trade-off cooler.
- Plum #8E3A8C (#E7C3E6) 6.7:1: most ownable; trade-off Maya's colour, can read as beauty.
- Ink #121412 (#C9CCC4) 18.9:1: lets people colours/photos lead; trade-off weak on home screen.
- Saffron excluded as brand colour: white on it 3.8:1 fails AA; stays Ray's accent.
To fix in refinement: pale tint second person is faint on white; use a mid tone for on-white marks.
Screenshot: design/screenshots/54-logo-colourways.png

Update (4 Dec): Rohit removed 06 Parent and sprout and 02 The table. Remaining 6: 04 Side by side, N8 Smiling ü, N6 Twin loop, N10 Twin pulse, N12 Circle of two, N11 Reflection.

### Client presentation (4 Dec 2026), artboard 48:5 "LifeTwin logo concepts" replaces 46:5
Rohit: each logo its own colour (not one synced colour), presented one by one like a website, all on one artboard, to send to the client. 1440 wide: cover (headline "Six ways to draw one idea.", intro, six icons) then one section per logo (hero tile, Why this shape, Why <colour>, palette main/mid/tint, WCAG ratio, app icons 120/76/48/32, logo on white, logo on colour), then "All six together" on ink.
01 Side by side = Cobalt #2B4FB8 (7.2:1) · 02 Smiling ü = Tomato red #C2412D (5.1:1) · 03 Twin loop = Plum #8E3A8C (6.7:1) · 04 Twin pulse = Green #1F7A45 (5.3:1) · 05 Circle of two = Teal #0F6E6E (6.0:1) · 06 Reflection = Ink #121412 (18.9:1). On-white logos use the mid tone for the second person (fixes faint tint).
Export: design/logo/LifeTwin_Logo_Concepts.png (copy in Downloads).

### Client presentation v2 (4 Dec 2026), artboard 49:5 "LifeTwin logo options" replaces 48:5
Rohit's feedback on v1: too many big boxes filling space, irrelevant specs (hex, WCAG ratios), logos repeated at top and bottom, looked machine-made; show the logo where it is really used. v2: short title + one line, then one row per logo: 64 px icon, name, one meaning line, one colour line; three phones: home screen (icon among neutral apps), opening screen (brand colour + white mark + wordmark), lock-screen notification ("Dinner for four at 7:00"). Export: design/logo/LifeTwin_Logo_Options.png (copy in Downloads).
Update (4 Dec): "Side by side" renamed "Hand in hand" (line kept). Twin loop recoloured Aqua #0E7490 (tint #A5E3EF; water, hydration, clean health; white 5.4:1). Reflection recoloured Sunrise amber #B45309 (tint #FDD9A8; morning light, energy, vitamin D; white 5.0:1). Kept: Hand in hand cobalt, Smiling ü tomato red, Twin pulse green, Circle of two teal.
Update (4 Dec): Rohit disliked amber; Reflection now Leaf green #4D7C0F (tint #D9F99D; freshness and vitality; white 5.0:1; yellower than Twin pulse green).
Update (4 Dec): no green for Circle of two or Reflection (Rohit). Circle of two = Rose #BE185D (tint #FBCFE2; heart health and care; white 6.0:1). Reflection = Violet #6B3FA0 (tint #DCCBF5; calm, sleep, rested mind; white 7.4:1). Current set: Hand in hand cobalt, Smiling ü tomato red, Twin loop aqua, Twin pulse green, Circle of two rose, Reflection violet.
Update (4 Dec): Rohit disliked rose. Circle of two now Sunshine gold #A16207 (tint #FDE68A; warmth, energy, vitamin D; white 4.9:1). Internal side board 56:5 shows 3 options (gold, carrot orange #C2410C, deep navy #1E3A8A) for him to pick; not for the client.

### Client presentation v3 (4 Dec 2026), artboard 57:5 replaces 49:5
More attractive layout: each logo gets a light band in its own colour; three phones per logo, staggered and with shadows (home screen with a LifeTwin widget and the dock icon, opening screen with "Healthy eating, made personal.", lock screen with a notification).
Rohit picked deep navy for Circle of two: #1E3A8A, tint #BFDBFE, "Deep navy, for steady care and trust." (white text contrast is about 10:1). Note: it sits close to cobalt (Hand in hand); fine while they are separate options.
Export: design/logo/LifeTwin_Logo_Options.png (1280 x 4442), copied to Downloads.

### Logo chosen + colour options (4 Dec 2026), artboard 61:5
Client poll: Logo 2 "Smiling ü" won (5 votes; Logo 6 got 1). Client said colours can be decided later.
Colour board 61:5 "LifeTwin colour options (Smiling ü)", to the right of 57:5. Four colours, each with a business reason and three phones (home screen, opening, inside the app with a Start cooking button):
01 Tomato red #C2412D / #FFD2C7 (appetite, family table, stands out from green health apps)
02 Basil green #1F7A45 / #A8D5B5 (fresh food) - same as person colour Alex; reassign Alex if chosen
03 Ocean teal #0F766E / #99E6DA (clinic trust: lab results, goals)
04 Cobalt blue #2B4FB8 / #BFD0FF (trust, privacy of family health data) - same as person colour Jordan; reassign if chosen
Export: design/logo/LifeTwin_Colour_Options.png (copy in Downloads).

Update (4 Dec): logo boards 57:5 and 61:5 moved to their own page "04 Logo and colours" (62:5). Page 02 now holds only UI directions and screens.

Update (4 Dec): colour board 61:5 now has 6 options: added 05 Sunshine gold #A16207 / #FDE68A (cheerful morning kitchen, energy, vitamin D) and 06 Charcoal and lime #1F2421 / #C5F06B (calm, premium, food photos stand out, lime for freshness).

Update (4 Dec): Rohit leans to 02 Basil green #1F7A45 (tint #A8D5B5) as the working theme while the client decides. C2 screens are ink-led; green is used there only as Alex's person colour, so if basil green is confirmed, Alex needs a new person colour before the brand green goes on buttons, tabs and the icon.

## Style guide (4 Dec 2026, night), page "05 Style guide and components" (66:5), board 67:5
Order agreed with Rohit: style guide first, then components, then screens.
- Old screens removed from page 02 at Rohit's request (old logo, A, B, C, C2). They survive only as screenshots 10-43 in design/screenshots/ and in Figma version history. Page 02 is empty, ready for the new screens.
- Variables, collection "LifeTwin colour" (mode Light): brand/green #1F7A45, brand/green-tint #A8D5B5, brand/green-soft #E6F2EA; ink/primary #121412, ink/secondary #5C605A, ink/tertiary #8A8E87; surface/background #F4F4F0, surface/card #FFFFFF, surface/table #E6E3DA; line/default #DCDCD4; person/alex #0E7490 (changed from green so it does not clash with the brand), person/jordan #2B4FB8, person/maya #8E3A8C, person/ray #B8731A; status/fits #1F7A45, status/caution #B54708 (+soft #FEF3E6), status/allergy #B42318 (+soft #FDECEA).
- Collection "LifeTwin size": space 4-40, radius small 8, control 14, card 20, sheet 28. Buttons use radius 14, not full pills.
- Text styles: Display 34, Title 1 28, Title 2 22, Title 3 18, Body 16, Body strong 16, Callout 15, Subhead 14, Footnote 13, Caption 12, Button 16 (Familjen Grotesk); Mono / Data 13, Mono / Small 11 (IBM Plex Mono). Build uses SF Pro / Roboto with the same scale.
- Status shapes: Fits (filled + check), Adjusted (half), Not for them (slash), Not answered (dashed ring).
- Screenshot: design/screenshots/60-style-guide.png. Next: components on the same page.

Decision (4 Dec): fonts are free Google Fonts only. Familjen Grotesk (words) + IBM Plex Mono (numbers), both Open Font License, bundled in the app (replaces the earlier SF Pro / Roboto note). Fallback if the client asks for more accessibility: Atkinson Hyperlegible Next for body text.

## Onboarding screens (4 Dec 2026), page 03 "Screens, states and Play Store" (2:5)
Each category is a Figma section. Screens are 390 x 844, built from components on page 05.
- Section "Onboarding / A. Entry" (74:435): A1 Welcome 1 One plan for the table (72:2, real dish photo on the family table, seats with status shapes), Welcome 2 Lab report (72:59, Ray LDL above range, so dinners use less saturated fat), Welcome 3 Allergy check (72:110, Maya tree-nut verdict first). Buttons: Get started, See how it works (demo), Sign in. No fake live data.
- Section "Onboarding / B. The 9 questions" (74:436): B1 Name, B2 Goals (multi, any number, green only on the name), B3 Birthday (3 fields, no wheel), B4 Sex at birth, B5 Height and weight (ft/in/lb, stored metric, switch to cm/kg), B6 Activity (with plain descriptions), B7 Background (says it never decides food), B8 Eating style (multi), B9 Allergies (2-column grid + full-width "No food allergies"; skip = not answered). Every question has Skip; progress bar per step.
- Components added on page 05 (board "Components / Onboarding base"): Status bar 71:4, Button set 71:25 (Primary, Secondary, Text, Disabled), Top bar / Onboarding set 74:493 (Step=1..9, Show skip), Choice card set 71:53 (Single/Multi x On/Off), Text field set 71:72 (Empty, Focus, Filled, Error). Caption text style raised to 13.
- Screenshots: design/screenshots/70-onboarding-B-questions.png, 71-onboarding-A-entry.png.
Still to build: A3 demo mode + banner, C value before sign-up, D account, E invite, F setup.

### Onboarding restyle (4 Dec): Rohit disliked the first onboarding look and shared a reference (soft onboarding app with round buttons, layered cards). Samples for approval in section 75:493 on page 03: NEW A1 Welcome 75:355 (green-soft hero with rounded bottom, three layered cards: lab, allergy, tonight with photo; round badges; centred heading; pill buttons) and NEW B2 Goals 75:417 (round back button, centred heading, 2-column rounded goal tiles with line icons, selected = solid green). Kept: our fonts, flat colours (no gradient, no serif). Pill buttons now approved by Rohit (overrides the old no-pill rule for buttons only; tags still no pills). Screenshot 72-onboarding-new-style-samples.png.

### Onboarding v2 (4 Dec 2026, night): restyled after Rohit's reference + "award-winning" request
Replaces the first onboarding screens and the samples. Comparison with the reference (it had calmer focus, less text on cards and a character; ours had real meaning, contrast and no AI look) led to these rules:
- One centred card stack per Welcome slide (front card = the message, two cards peek behind), very little text on cards.
- The Smiling ü is our character (mascot in a green-soft circle on B1; will smile wider on "Your plan is ready").
- One black pill button + quiet text link; Sign in moved to the top right.
- Selected state is light: green-soft fill, 2 px green border, green tick (no heavy solid green blocks).
- Plate progress: the top bar shows a 9-slice plate that fills per question + "3 of 9" (ties to the plates progress language).
- Inputs per question: name with "Your seat at the table" preview, goal tiles with line icons, birthday fields + age note, choice cards, height/weight steppers with units switch, activity slider with a big selected-level card, 2-column tiles for background, eating style and allergies ("No food allergies" full width).
- Photos: home-cooked food only (Rohit, 4 Dec), see design/photos/CREDITS.md. Welcome dinner is now "Beef and pepper stew" (blue pot photo); casserole photo peeks behind.
Nodes: section A 77:628 (Welcome 77:458, 77:512, 77:562), section B 79:960 (B1 79:458 ... B9 79:902). Components updated: Button pill radius 28 h56, Choice card soft, Text field radius 20 h60, Top bar Step=1..9 with plate progress, new Tile set 76:145.
Screenshots: 70-onboarding-A-entry.png, 71-onboarding-B-questions.png.

Fix (4 Dec): Welcome 2 update line shortened to one line: "Less saturated fat at dinner" (Rohit spotted the 2-line wrap).

Variation (4 Dec): Rohit found Welcome too light. Copy made as section "Onboarding / A. Entry (variation B: bold green)" 81:341 (screens 81:342, 81:383, 81:420), above the original A section: solid brand-green hero, white logo/status bar/Sign in, white page, white badge with green tick, deeper card shadows. Screenshot 73-onboarding-A-entry-variation-bold.png. Original light version kept for comparison.

### B2. Questions with live plan (4 Dec, recommended): Rohit asked "why hire us if the 9 questions look like the client's app?"
Section "Onboarding / B2. Questions with live plan (recommended)" 82:828 on page 03. The same 9 brief questions in the brief's wording, grouped into 5 screens, with a "Live plan card" at the top that changes after every answer (solves brief gap 3: value before sign-up).
- L1 About you 82:380: name, birthday (3 fields), sex at birth (segmented), "Your background" optional row opening sheet L1b 82:447 (says it never decides food).
- L2 Your body 82:487: ft/lb or cm/kg, steppers, activity card + slider.
- L3 What matters most 82:569: 8 goal tiles, any number, green only on the name.
- L4 Any way you like to eat 82:652: 8 tiles.
- L5 Any food allergies 82:712: 9 allergens + "No food allergies"; skip = "not answered", never "no allergies"; button "See my plan".
- L6 Your plan is ready 82:776: wide-smile ü, real first day (breakfast, lunch, dinner, snack, each with photo + reason), targets protein/fiber/veg (no calories), "Save my plan", "Edit my answers". Covers checklist C2 and the C3 entry.
Every step has Skip and a 5-slice plate progress. Answers stay on the phone until saved. Section B (79:960, one question per screen) is kept as the safe fallback.
Screenshot 74-onboarding-B2-live-plan.png.

### UX writing pass (4 Dec): no AI-sounding lines
Applied across sections 77:628, 81:341, 82:828, 79:960:
- "One lab report in, a better plan out" -> "Meals that follow your lab results"
- "Upload a report, confirm the values, and the meals adjust." -> "Upload a report and confirm the numbers. Meals change to match."
- "Allergies checked before every bite" -> "Allergies come first"; subtitle "Every meal, scan and answer checks everyone's allergies before anything else."
- "respect" -> "fit"; "Shellfish removed from 214 recipes" -> "No shellfish in any meal, scan or answer"; "Alex, the one who plans the meals" -> "You plan the meals for your home".
Photos: new home-cooked Freepik photos (porridge, chickpea salad, yogurt with berries) in design/photos, credits in CREDITS.md.

Review fixes (4 Dec, Rohit: "some mistakes"): L1 "Prefer not to say" touched the segment edge (widths now 92/92/158); L1b sheet now shows the dimmed L1 behind it and says "Pick any that fit" (background is multi-select); L2 units switch overlapped the height card (content moved down 16); L3 two-line goal tiles centred, strip now "Slow-carb breakfasts for more energy" (matches the selected goal); L5 subtitle shortened, no orphan word; L6 lunch/dinner swapped so tonight's dinner matches the live card (Chickpea salad with olive oil), "low salt" -> "less salt" everywhere, fiber 30 -> 38 g (men under 51), subtitle on two clean lines; Tile component selected label no longer shifts 2 px.

## Colour theme: Cobalt blue (4 Dec, client decision)
- brand/primary #2B4FB8 (white text 7.2:1), brand/primary-tint #BFD0FF (second logo dot, soft fills on dark), brand/primary-soft #E9EEFB (selected backgrounds, plan-change strip).
- status/fits stays green #1F7A45: "Fits all 4", "In range", fits ticks. Meal reasons on L6 now use brand blue (they are reasons, not fit status).
- person/jordan #2B4FB8 -> Rose #BE185D (white 6.0:1) so no person shares the brand colour.
- 181 hard-coded greens bound to the brand variables, so a future colour change is one variable edit.
- Style guide labels updated. Screenshots 60, 70, 71, 73, 74 refreshed. Logo boards on page 04 left as the record of options.

## Colour theme correction: Ocean teal (4 Dec, final client choice)
Cobalt was a mix-up; the client's pick is Ocean teal. brand/primary #0F766E (white 5.5:1), brand/primary-tint #99E6DA, brand/primary-soft #E3F2EF. person/alex Aqua #0E7490 -> Rose #BE185D (aqua sat too close to teal), person/jordan back to Cobalt #2B4FB8. status/fits green #1F7A45 unchanged (always with tick shape + "Fits" word, since it is near teal in hue). Style guide labels and screenshots 60, 70, 71, 73, 74 refreshed.

### A0. Opening and first look (5 Dec), section 88:525 on page 03, next to section A
- A0 Opening the app 88:526: full teal, white Smiling ü with mint second dot, "LifeTwin", "Healthy eating, made personal." (copy from the colour board).
- Inside the app / Tonight 88:546: "Tonight", "Greek chicken", "7:00 pm, serves 4", card "Fits everyone today" (one bar per person, person colour dot before each name), note "Less salt for Ray, extra protein for Maya.", button "Start cooking".
- Decision (Rohit, 5 Dec): primary buttons stay BLACK (ink/primary) with the teal theme; he likes the bold Welcome with black buttons. Bold section renamed "variation B: bold brand colour".
Screenshot 69-opening-and-first-look.png.

### B3. Questions with plan dock (5 Dec), section 89:236 on page 03 (y 3500)
Rohit: B2 solves the UX but looks congested. Cause: the 138 px plan card at the top competed with the question; 18 px headings; 10 px gaps.
Fix: same 5 steps and brief wording, but the live plan moves to a bottom "Plan dock" (white sheet, top radius 28) with a round plate photo (80 px, white rim) rising above its edge, "TONIGHT FOR ALEX", the dish and the latest change; the black button sits in the dock. Top of screen = one big question (Title 1, 28 px), subtitle 15 px, 12 px gaps, 72 px tiles.
Screens: N1 About you 89:237, N2 Your body 89:289, N3 What matters most 89:365, N4 Any way you like to eat 89:442, N5 Any food allergies 89:485.
Tile component fix: check mark is now vertically centred on the right (absolute, constraints right + centre), padding right 34 on both states so labels wrap the same.
QA rule (Rohit, 5 Dec): screenshot every screen one by one before reporting; check margins, padding, overlaps, blank space, one-word second lines.
B3 update (5 Dec): added N1b Your background sheet 93:98 (one-column list, 52 px rows, so long options fit on one line) and N6 Your plan is ready 93:149. Dock: bullet dot removed; change lines rewritten in plain words: N1 "Your answers shape tonight's dinner", N2 "Serving sizes now fit a lightly active day", N3 "Breakfasts now give slow, steady energy". Tile: padding right 34 only on the selected state; 40 instance padding overrides reset. Old L1b sheet also switched to the one-column list. Note: section "B. The 9 questions" (79:960) is no longer in the file (removed in Figma, not by script).
B3 update 2 (5 Dec): Rohit asked why the dock shows a dinner on About you / Your body. Decision: no dock on N1, N1b, N2 (those answers change amounts, not dishes); the dock first appears on N3 where answers change food. N3 Lemon salmon in the pan ("Salmon tonight, for heart health"), N4 Chickpea salad, N5 Lemon chicken with potatoes. N6: lunch Quinoa and vegetable bowl, dinner Lemon chicken with potatoes (different photo of the same dish), targets box adds "Amounts set for your age, body and activity." Rule: every photo used once per flow (hash audit done: 7 photos, 7 uses).
B3 update 3 (5 Dec): Rohit: no card while the user is filling in details. Plan dock removed from N3, N4, N5; every question screen now has one focus, the same black Continue at y 754, and the brief's on-device line ("Your answers stay on this phone until you create an account.", brief §6.1). Value is shown once, on N6 Your plan is ready (brief §6.1, §10.3), where every meal says which answer it came from. N3/N4 tiles 84 px to remove dead space. N1 background row gap fixed to 24 px. N6 photos replaced with home-table shots (oatmeal, vegetables in olive oil, roast chicken passed at a family table, yogurt with raspberries); 4 photos, 4 uses. Screenshot 76.
N6 v2 (5 Dec): Rohit said N6 looked basic. Rebuilt as a scrolling screen (390x1146) with a sticky save bar: small ü + "Edit answers" top right, left-aligned heading, hero card for tonight's dinner (roast chicken passed at a family table, 350x196 photo), "The rest of your day" grouped card (breakfast, lunch, snack, hairline dividers), "Your daily targets" block with 3 columns (Protein 90 g, Fiber 38 g, Veg servings 5). Each photo used once. Screenshot 77.
Progress (5 Dec): Rohit disliked the centred ring + "1 of 5" and then a full-width segmented bar. Chosen: a progress ring around the Back button (52 px ring, 3 px, teal arc grows 1/5 per question over a grey track; Back moved to x 24 so the ring edge sits on the 20 px margin). No visible step text; screen readers get "Question N of 5" on the Back button.
N6 v3 (5 Dec): Rohit: no scrolling, all data on one 390x844 screen; and the logo's second dot merged with its background. Logo badge now teal with white ü and mint second dot (as on the splash). Removed the subtitle (privacy line is on every question) and the "The rest of your day" title (row labels already say it). Hero photo 132 px, rows 74 px, targets in one strip ("90 g protein, 38 g fiber, 5 veg servings" under "Daily targets, set for your age, body and activity."), Save my plan at y 754 like Continue. Sticky bar removed.
N6 audit fixes (5 Dec): snack reason changed to "Better sleep: light, no added sugar" (Alex never picked More protein); added "Every meal checked for your shellfish allergy" with a green check under the heading (brief §7: allergy check first); 11 px mono labels on N6 and N2 units raised to 13 px (brief §10.13); hero photo 120 px to keep one screen.
### N6 variations (5 Dec), section 101:14 on page 03
Rohit asked for 3-4 more directions for Your plan is ready. Same data in all (heading, shellfish allergy check, 4 meals with reasons, targets with "set for your age, body and activity", black Save my plan, Edit answers), all one 390x844 screen.
- V1 Photo first (101:15): dinner photo across the top under the status bar, white sheet (radius 28) with heading and the 4 meals in time order.
- V2 Gallery (101:73): 2x2 photo tiles, names and reasons broken into even two-line pairs.
- V3 Bold teal (101:129): teal header like Welcome variation B, dinner card overlapping it, rest of day card below.
- V4 Day timeline (101:186): round photos joined by a mint line, dinner ringed in teal ("Dinner, tonight"), targets as 3 large number tiles.
Screenshot 78.
N6 v4 (5 Dec): Rohit asked why dinner was highlighted as a hero card. Now all four meals are equal rows in one "Your day" card in time order (Breakfast, Lunch, Dinner, Snack): 64 px photos, 96 px rows, label, name, reason. Targets below as 3 number tiles (90 g Protein, 38 g Fiber, 5 Veg servings) under "Daily targets, set for your age, body and activity."
N6 (5 Dec): target tiles now white (surface/card) with the same soft shadow as the day card.
### Entry variations C, D, E (5 Dec), page 03 below B3
Rohit asked for 3 more Entry (Welcome) directions, totally different from A and B. Same copy and the same three stories in each (one plan for the table, lab results, allergies first); black Get started, See how it works, Sign in.
- C Kitchen table (section 111:235): inset home photo (366x396, radius 32) with the logo badge and a white Sign in button on it; one real app moment card overlaps the photo edge (stew fits all 4; Ray's LDL 128 above range; who can eat the granola bar). Left-aligned headline.
- D Numbers that matter (111:380): no photos, white Swiss layout under a hairline; data is the hero (four 112 px family circles, a 104 px "128 mg/dL" on a range bar, a large "Who can eat this?" list); 40 px three-line headline.
- E Round table (111:533): full teal; a round top-down photo is the table, the four family members sit around it as seats; badges change per slide (all fit; only Ray active with his lab card; Maya no, Ray sometimes, Alex and Jordan fit).
Photos: stew pot, red lentil soup, granola bar in hand, family table from above (last two are 626 px previews; download full size before handoff). Screenshots 79, 80, 81.
Note: a first build landed on page 02 at y = -1e9 (empty page, "below everything" math) and was deleted; always resolve page 03 from a known node before placing sections.

## Entry variations F and G (5 Dec 2026)

Rohit rejected C, D and E (he later deleted them) and asked for 2 directions "according to latest trends". Both live on page 03 below B3, same copy, buttons and Sign in as the approved Welcome.

- F Bento grid (section 116:235): light surface, rounded tiles. Each slide tells its story in 4 tiles. 1: family table photo, teal "Fits all 4" tile with the 4 avatars, Maya "More protein", Ray "Heart health" (goals from brief section 2). 2: Ray's LDL 128 mg/dL with a range bar, skillet photo, "Less saturated fat at dinner", "Numbers confirmed". 3: granola bar photo, "Almonds / Not for Maya" allergy tile, "Who can eat this?" with a status for each person.
- G Cut-out dish and giant type (section 120:274): full teal, giant tint numbers behind a circular top-down dish with a soft shadow, plus one white app moment card. 1: "4" + beef and potato stew, Fits all 4. 2: "128" + lentil soup, Ray above range, less saturated fat at dinner. 3: "1st" + granola yogurt bowl, avatars with status badges, Not for Maya: almonds. Black Get started, white See how it works.
- QA: every screen checked one by one. Fixed: photo crop overflow, orphans ("dinner", "almonds"), a check icon touching its text, the "4" hidden behind the bowl (numbers now one size, 228, and the bowls are smaller and lower).
- Photos: 740 px CDN previews (wider ones carry a watermark). Fine on screen at 1x; get licensed full-size files before final use.
- Screenshots: 82-entry-F-bento-grid.png, 83-entry-G-cutout-dish-giant-type.png.

## Entry variation H, from Rohit's references (5 Dec 2026)

Rohit shared 4 references (an AI meal tracking app, a recipe app store set, GreenBite healthy meals) and asked for food images like theirs: the dish cut out from its background, bright and fresh, no table.
- Section 123:235 on page 03. Soft brand tint background (primary-soft), a big top-down plate cut-out (372 px) that bleeds off the right edge with a soft teal shadow, one solid white moment card overlapping the plate, left-aligned Display 34 headline with one word in brand teal (everyone / lab results / Allergies), black Get started.
- Slides: grilled chicken salad + "Tonight 7:00 PM, Fits all 4"; grilled cod with vegetables + "Ray's LDL 128 mg/dL, Above range"; pumpkin salad with walnuts + "Not for Maya, Contains walnuts" (tree nut, matches Maya's allergy).
- Photos: one "isolated on white" series from a single photographer so the set looks consistent; plates cut out with an exact circle at native size (no upscaling).
- Not taken from the references: serif type, glass cards, pill tags.
- QA: every screen checked one by one; fixed the "results." orphan and the gap above the buttons.
- Screenshot: 84-entry-H-reference-cutout-plate.png.

## Entry variation I, from the GreenBite reference (5 Dec 2026)

- Section 124:274 on page 03. White screen, a flat brand-soft circle at the top right, a big top-down bowl cut-out (326 px) at the top with a soft shadow, then the logo row (badge + LifeTwin), a left-aligned Display 34 headline whose second line is brand teal, the body, centred page dots, black Get started and See how it works. Sign in stays top right.
- Taken from the reference: the hero bowl, the logo under the food, the two-tone headline, the calm white page. Not taken: green buttons (ours stay black), the "Already have an account?" line (not our copy), leaf decorations.
- Dishes: chickpea salad (one plan for everyone), chickpea vegetable soup (legumes for heart health, lab results), yogurt with muesli and nuts (allergies; Maya has a tree-nut allergy). Same isolated-on-white photo series as H; none repeat H.
- QA: every screen checked; fixed the salad looking small inside a wide rim (tighter crop) and the gap above the dots.
- Screenshot: 85-entry-I-greenbite-reference.png.

## Entry variation J, from the Cocotte reference (5 Dec 2026)

- Section 125:313 on page 03. Built like app store panels: big Bold 40 headlines, cut-out dishes (two bleed off the right edge) and floating white app cards with soft shadows; panel 1 bold teal, panels 2 and 3 warm cream (surface/background).
- 1: left headline on teal, chicken curry and rice bowl, big card "Tonight's dinner / 4 of 4 fit" with the four avatars and check badges (the reference's "509 kcal" card, in our terms).
- 2: lentil salad bleeding top right, cards "Ray's LDL 128 mg/dL, Above range" and "Tonight for Ray / Less saturated fat at dinner", centred headline below.
- 3: centred headline on top, apple and walnut salad on a dark plate, cards "Apple and walnut salad / Not for Maya: walnuts" and "Swap for Maya / Same salad with seeds" (swaps are a brief feature).
- Not taken: serif type, pill macro tags, glass. Buttons stay black.
- QA: every screen checked; moved the content blocks down so headlines and the bowl breathe under the logo row.
- Screenshot: 86-entry-J-cocotte-reference.png.

### J v2: rebuilt after "check the reference again" (5 Dec 2026)

Rohit said J was a good start but needed more, then asked me to check the reference again. The first J copied Cocotte's colours and cards but not its structure. v2 follows the structure:
- 1 (teal): huge left headline over the plate; a phone mockup showing the app (Tonight, chicken curry with rice, a row per person with a check); a big centred number card overlapping the phone, "TONIGHT'S DINNER / 4 of 4 fit", with a plain-text targets row (Protein 32 g, Fiber 9 g, Sodium 640 mg; targets from brief section 13) in place of Cocotte's macro pills.
- 2 (cream): a conversation like Cocotte's cook panel, mapped to Ask: question bubble "Ray's LDL came back at 128. What changes?", a report row (Lab report, Ray, Confirmed today, LDL 128) like the voice-note player, small round buttons (Ray, send), LifeTwin answer "Dinners this week use less saturated fat.", centred headline at the bottom.
- 3 (cream): scan viewfinder corners around the dish (the brief's "scan"), stacked result cards: "Apple and walnut salad / Not for Maya: walnuts" with a 3/4 fit ring (Cocotte's "92 suitable"), and "Swap for Maya / Same salad with seeds" behind.
- Kept off: serif on cream (banned AI look), pill tags, glass. Buttons black.
- Screenshot: 87-entry-J-v2-cocotte-structure.png (86 is the first J).

### J1 refined: Cocotte panel 1 structure (5 Dec)
Rohit: "this screen need to improve check the reference again"; he allowed removing the body text on screen 1.
- Headline 52/52 Familjen Grotesk Bold, its last line overlaps the cut-out bowl (290 px, bleeds right).
- Light phone mockup (white, pale 5 px frame, rotated 4°) sits behind the bowl, showing Tonight with a real photo of the same dinner (different photo: home-butter-chicken-bowl-table.jpg) and the per-person rows.
- Wide number card (342 x 150) across the phone: TONIGHT'S DINNER / 4 of 4 (76 px) fit / Protein, Fiber, Sodium in plain text (no macro pills). Ray's row peeks out under the card.
- Body text removed on this screen only. Screenshot 88.
- Round 2 ("check again and match the reference"): proportions matched to the reference panel. Headline 58/56; bowl 246 px overlapping "your table"; phone 222 x 360 with a camera notch, sans time and a large dish photo (194 x 134); the phone now ends behind the card. Card 300 x 182, warm off-white (bg colour), letterspaced caps label.
- Rohit questioned highlighting "4 of 4"; agreed, it reads like a score. The big number was replaced with the four family avatars (56 px, each with a check, names under). Nutrients stay as plain text.
- Round 3 (Rohit marked the headline/bowl/notch area): bowl moved below the headline (no text over food), camera notch removed, phone lowered for air under the headline.
- J2: removed the round send-arrow button next to the answer bubble (Rohit asked why it was there; it was a copied reference device with no function).
- N5 Any food allergies (89:485): "No food allergies" moved out of the allergen grid, below a hairline, as an outlined tile (no fill, no shadow), so it reads as the opposite answer, not a tenth allergen. Selecting it clears the allergens and vice versa.

### Questions with icons (variation, 5 Dec)
Rohit asked for an icon variation of the original question screens. New section "Onboarding / B3. Questions with icons (variation)" to the right of B3; originals untouched.
- N4 Any way you like to eat / icons (139:275): icon badge on top, label below (tiles are 84 tall, so long labels like Mediterranean stay on one line).
- N5 Any food allergies / icons (139:388): icon badge left of the label.
- Badge matches the goal tiles: soft brand circle, 1.6-2 px teal line icon; white circle on selected tiles. Selected state = border + tint (no extra check).
- Halal and Kosher share one "certified" icon on purpose (no religious symbols).
- Note: the original N5 has "No food allergies" back inside the grid (the separation was undone in Figma), so the copy follows that.
- N5 Any food allergies / photos (140:298): third version, real food cut-outs (46 px) instead of line icons; "No food allergies" keeps the check icon (no food to show). Selected tile keeps the cut-out on the tint (true transparency, not white boxes).
- Photo version polish: tiles 64 tall, photo slot 64 x 52; every food scaled by its visible area (optical sizing) so wide, flat foods (bread, sesame, almonds) no longer look smaller than tall ones (milk, shrimp). Source slots: design/photos/allergens/slot-*.png.
- "No food allergies" shortened to "No allergies" on both variations (Rohit asked for one line). Brief wording is "No food allergies"; flag to client if they want the long form.
- Rohit kept the photo allergies screen in the main flow (140:298 moved into B3) and deleted the icon copies. Original N4 Any way you like to eat (89:442) now has the icons: badge left (36 px, soft circle, white when selected), label right, tiles 64 tall like the allergies screen, no extra check on selection.
- N4 Any way you like to eat (89:442) switched from icons to real photos (Rohit: "not icons real png images"). Tiles 169 x 108, cut-out photo on top (70 x 57), label below so Mediterranean fits on one line. Halal and Kosher keep the certified badge icon: a food photo there would stereotype a cuisine, and the choice is about certification, not a dish. Sources: design/photos/eating/eat-*.png.
- All allergen and eating-style cut-outs re-exported at 3x (192 x 156 for a 64 x 52 slot) so they stay sharp on phones (Rohit: "use high quality images"). Sources are 740 px Freepik previews; download licensed full-size files before launch. Screenshots 90 and 92.
- Halal and Kosher badges enlarged to 56 px (icon 30 px) so they carry the same weight as the photos and sit at the same height; the 36 px badge left the tiles looking empty.
- Rohit asked for photos on Halal and Kosher too (replacing the badges). Halal: grilled chicken skewers; Kosher: a braided challah loaf. Chosen as everyday foods, not a stereotyped national dish; client should confirm they are happy with both.
- N3 What matters most (89:365): icons replaced by cut-out food photos (Rohit: "replace these icons as well"). Photo 60 x 48 on top, label below, tiles 169 x 110 (Weight balance keeps its "Not a diet" line). Each food is a common link to the goal: bananas (energy), salad (weight balance), walnuts (heart), lentils (blood sugar), yogurt (gut), chamomile tea (sleep), eggs (protein), water with lemon (fewer sugary drinks). Screenshot 93.
- N3 fix: the first tea photo cut the saucer off at the bottom (Rohit: "some image are cut"); replaced with a chamomile tea shot where the full saucer is in frame.
- N3 icon variation rebuilt for side-by-side review (Rohit: "make the old icons variations as well, i will show both"): "N3 What matters most / icons" (150:2), placed under the photo version in section B3. Same layout as the original (badge left, tiles 84 tall). Icons: Lucide zap, scale, heart, droplet, moon, egg; custom gut S-curve and crossed-out glass in design/icons/custom/. Screenshots 93 (photos) and 94 (icons).
- Icon variations for N4 and N5 rebuilt for side-by-side review (Rohit: "all these 2 screen for icons"): "N4 Any way you like to eat / icons" (151:2) and "N5 Any food allergies / icons" (151:101), each under its photo version in B3, next to "N3 / icons". Badge left (36 px soft circle, white when selected), label right, tiles 64 tall; mapping in design/icons/README.md. Screenshots 95 and 96.
- N2 Your body (89:289): Rohit flagged empty space at the bottom. Spacing redistributed: segmented control y 188, height/weight cards y 256 and 152 tall (more air around the numbers), activity title y 448, level card y 487, slider and labels moved down 62 px. Bottom gap above the on-device note went from about 150 px to 86 px. Screenshot 97.
- N1 About you (89:237): same spacing pass as N2. Title to name field 24 px, 32 px between sections (was 24); name field y 216, birthday y 308, sex at birth y 463, background row y 578. Bottom gap above the on-device note went from 110 px to 78 px. Screenshot 98.
- A0 Opening the app: 2 variations added in section 88:525 (Rohit asked for 2), same copy and mark, no added text.
  - v2 light (154:286): off-white background, mark inside a teal app-icon tile (96 px, radius 28), "LifeTwin" ink, tagline right under it (17 px, ink secondary). Calm, matches the light question screens that follow. Screenshot 99.
  - v3 bold (154:318): teal, small mark + "LifeTwin" top left, the tagline as a 52 px left-aligned headline at the bottom, the smile mark scaled 6x behind it as a flat 10% white tint (no gradient). Screenshot 100.
- A1-J Welcome 1 variations (Rohit asked for 3-4): new section "Onboarding / A1-J Welcome 1 variations" (157:2) under the J section. Same copy, family, dish and black Get started; headline line breaks change only.
  - v1 Light table (157:14): off-white, ink headline 58, dish 320 bleeding right, white family card overlapping it. Screenshot 101.
  - v2 Dish first (157:120): teal, dish 300 as hero under the logo, family card on its base, headline 36 above the buttons. Screenshot 102.
  - v3 Seats at the table (158:15): teal, dish in the middle, Alex, Jordan, Maya, Ray placed around it like seats, each with a check; nutrients line under. Screenshot 103.
  - v4 Split (158:109): warm table panel on top (surface/table, rounded bottom) with the phone and dish, teal lower half with headline and buttons. Phone list without checks (the dish hid three of them). Screenshot 104.
- Rohit removed the four J1 variations (157:2 section gone). New: light theme of the original J1 layout, "A1-J Welcome 1 / One plan for the table / light" (160:3) in section "Onboarding / A1-J Welcome 1 light" (160:2) under the J section. Off-white background, dark status bar, teal mark, ink headline, white phone and family card with a hairline, black Get started, ink "See how it works". Screenshot 105 (101-104 are of the removed variations).
- Pickers (Rohit: "add arrows ... how it works", then "same for this" on height/weight):
  - N1 and N1b: Month, Day, Year fields detached from the Text field component and given a chevron-down at the right (18 px, ink tertiary). Tap any of the three opens one bottom sheet with three wheels lined up under the fields; the tapped field gets a 2 px teal outline; middle row sits in a brand-soft band; Done closes and fills all three. Screen "N1 About you / birthday picker" (161:83). Screenshots 106, 107.
  - N2: chevron next to 5' 9" and 165. +/- stay for small changes; tapping the number opens a wheel sheet for big jumps. "N2 Your body / height picker" (161:167, FT and IN wheels) and "/ weight picker" (161:257, one LB wheel; cm or kg when the unit switch is on cm, kg). Screenshots 108-110.
  - New frames sit in section B3 at y 1060, under N1, N1b and N2.
- Picker UX pass (Rohit agreed to my review, points 1, 3, 5 built; 2, 4, 6 are handoff notes below):
  - Day and Year are typed fields now (number keypad), no chevron. Month keeps a list: "N1 About you / month picker" (161:83) is a month-only wheel. Same on N1b. Screens 116, and "N1 About you / typing year" (164:55): Year field focused with teal outline and caret, system number keypad with Done. Screenshot 112.
  - Birthday states, new row in B3 at y 2000:
    - Empty (164:2): placeholders Select, DD, YYYY in ink tertiary; Continue disabled at 30%. Screenshot 111.
    - No such date (164:137): February 30; Day outlined in status/allergy, message under the row "February has 28 or 29 days. Check the day." Screenshot 113.
    - Under 18 (164:192): year 2012; Year outlined, message "You need to be 18 or older to set up the household. Add children after you sign up." Screenshot 114.
    - Error copy is my draft, not from the brief: client to confirm wording and the adult age rule.
  - N2: chevrons gone; the number itself is the tap target, shown by an underline (ink line). Weight is typed: "N2 Your body / typing weight" (161:257, was the weight wheel) with the card outlined in teal, caret, underline in teal, number keypad. Height keeps its FT/IN wheel (161:167). +/- stay for small changes. Units moved 4 px down to clear the underline. Screenshots 115, 117, 118.
- Developer handoff notes for pickers and typed fields:
  - Accessibility: wheels are hard with screen readers and for people with motor issues. Every wheel needs a typed alternative (Day, Year, Weight are typed already; Month and Height wheels must expose adjustable values to VoiceOver/TalkBack and accept typed input).
  - Dismissing a sheet: tapping the scrim or swiping the sheet down cancels and keeps the old value; only Done commits.
  - Focus: the teal outline follows the field or wheel being edited; errors use status/allergy and replace the teal outline until fixed. Validate on blur and on Continue, not on every keystroke.
- B3 layout tidied (Rohit: "manage the screens accordingly"). Row 1 y 120: main flow N1, N1b, N2, N3, N4, N5, N6 (icon variations of N3, N4, N5 sit after N6 on the same row, moved there in Figma). Row 2 y 1060: N1 states in the order a user meets them: birthday empty, month picker, typing year, error no such date, error under 18. Row 3 y 2000: N2 states: height picker, typing weight. Layers panel sorted in the same reading order. Screenshot 119.
- Rohit: "No need this screen". Removed "N1 About you / typing year" (164:55), "birthday error: no such date" (164:137) and "birthday error: under 18" (164:192). Screenshots 112-114 kept as a record only. The validation rules stay as handoff text: impossible dates (e.g. February 30) and under-18 show a red outline on the field and a one-line message under the birthday row; message copy still to be confirmed by the client.
- Birthday is one popup again (Rohit: "solve DOB in one popup"). Replaces the typed Day/Year idea above. Tapping Month, Day or Year opens "N1 About you / birthday picker" (161:83): one sheet titled with the brief's question, three wheels lined up under the three fields, all three fields outlined in teal while it is open, Done fills all three. Chevrons back on Day and Year (N1, N1b, empty state). Handoff: the Day wheel only offers days that exist for the chosen month and year, so no "no such date" error is possible; the under-18 check runs on Done. Wheels need screen-reader adjustable values. Fields stay empty (Select, DD, YYYY) until Done, so no default date is saved by accident. Screenshots 120-122.
- Birthday is one field now (Rohit: "three arrows and one popup?"). Month, Day and Year fields merged into one full-width field "March 14, 1989" with one chevron (empty state "Select"); the question above is its label, the separate Month/Day/Year labels are gone. Same on N1, N1b, empty state and the birthday picker (whole field outlined teal while the sheet is open). Content below moved up 28 px. Screenshots 120-123.
- Developer notes added in Figma as Dev Mode annotations (Rohit: "mention the developer note"): birthday picker sheet (161:83), birthday field on N1 (89:237), weight stepper on typing weight (161:257), height stepper on height picker (161:167). Open Dev Mode to read them. Open items for the client: under-18 message copy, weight and height allowed ranges.
- Section B3 split into one section per question screen (Rohit: "separate artboards screen by screen"), stacked from y 1178 at x -80, 160 px apart, each screen first then its states/variations to the right:
  - Onboarding / N1 About you (174:2): N1, N1b background sheet, birthday picker
  - Onboarding / N2 Your body (174:3): N2, height picker, typing weight
  - Onboarding / N3 What matters most (174:4): photos, icons
  - Onboarding / N4 Any way you like to eat (174:5): photos, icons
  - Onboarding / N5 Any food allergies (174:6): photos, icons
  - Onboarding / N6 Your plan is ready (174:7)
  The old B3 section (89:236) was empty afterwards and removed. Screenshots 124, 125.
- Rohit: "not like this", chose "one long row". The six question sections now sit side by side at y 1178 from x -80, 80 px apart, in flow order N1 to N6. Inside each section the main screen is on top and its popups or icon version are stacked below it (940 px apart). Sections are 550 wide.
- Rohit: one artboard, screens marked by section. All six question sections now sit inside one parent section "Onboarding / B. Questions" (176:2) at x -80, y 1178, 3860 x 3124. Inner sections renamed N1 About you ... N6 Your plan is ready, side by side 80 px apart; main screen on top, popups and icon versions stacked below. Screenshot 126.
- Flow made readable (Rohit: "difficult to understand the flow"). In "Onboarding / B. Questions" (176:2): inner sections numbered "1 About you" to "6 Your plan is ready"; teal "Continue" arrows between steps; grey down arrows to each popup with what opens it ("From step 1: tap Choose on Your background", "From step 1 (not from the popup above): tap the birthday field", same for height and weight on step 2); icon versions labelled "Option: icon cards instead of photos" with no arrow; under step 6 where its buttons go (Create account, Edit my answers, both not designed yet). All marks are canvas notes outside the phone frames, layer names start with "Flow /". Screenshot 127.
- Rohit didn't like the flow arrows (too much space): all 23 "Flow /" arrows and labels removed; spacing back to compact (screens 96 px apart vertically, sections 80 px apart). Step numbers stay in the section names. Artboard 3860 x 3124. Screenshot 128.
- Rohit: don't stack screens line by line inside a section. All 13 screens now in one horizontal row inside "Onboarding / B. Questions" (176:2, 6870 x 1244): each step section holds its main screen then its popups or icon version to the right (40 px apart), sections 80 px apart, steps 1 to 6 left to right. Screenshot 129.
- D1 Create account (181:3) in new section "7 Create account" (181:2) at the right end of "Onboarding / B. Questions". Copy taken from the current app recording (audit sheet_001), name swapped to Alex: "Save your plan, Alex" (name teal), "Create an account to keep your answers and targets. You'll be the household admin.", Apple / Google, "or with email", Email, Password, "At least 8 characters", consent "I agree to the Terms and Privacy Policy. My health details stay private and are never sold." (checked), black "Create account", "Already have an account? Sign in". Dropped from the old screen: the "CREATE ACCOUNT" eyebrow, the "Your personalized plan is ready" banner (N6 already says it) and the "Your name" field (name comes from step 1, per checklist B1). Back ring without progress arc. Open for client: Apple's guidelines expect "Continue with Apple"/"Sign up with Apple" wording. Screenshot 130.
- D1 Create account variations (Rohit asked), in section 7 next to D1, same copy, no new text:
  - B social first (182:13): Apple and Google as full-width stacked buttons above the email form; fields 52 tall. Screenshot 131.
  - C sheet over plan (182:65): the form as a bottom sheet over the dimmed N6 "Your plan is ready", so the plan stays in view; title 24. Screenshot 132.
  - D teal header (182:166): brand-teal top panel (rounded bottom 28) with light status bar, white back ring, white title and subtitle; form on the light background below. Screenshot 133.
- Rohit picked the original "D1 Create account" (181:3) as the design to keep. Variations B, C, D stay beside it in section 7 for reference.
- Section "7b Sign in" (183:17) after section 7: D2 Sign in (183:18), D3 Forgot password (183:70), D3 email sent (183:118). Built from D1 parts. Copy is DRAFT for client (not in brief or recording): "Sign in", "Forgot password?", "Don't have an account? Create account", "Reset your password", "Enter your email and we'll send you a link to reset it.", "Send link", "Back to sign in", "Check your email", "We sent a reset link to alex@example.com.", "Open mail app", "Didn't get it? Resend link". Screenshot 134.
- Section "8 Who's at your table" (184:2) after 7b, brief 6.1 Quick setup on one scrolling screen (as in the current app):
  - F1 Who's at your table (184:3, 390 x 1060, scrolls): copy from the recording: "Who's at your table?", "Add everyone now. Health details can wait.", person row Alex / "Profile started" / "You" (plain text, no pill), "Add a person", "Foods you love" with American, Tex-Mex, Southern, Mediterranean, Italian, Asian as tiles (Mediterranean and Italian selected), "Explore all cuisines", "Anything to avoid?" with the same allergy list as step 5 (Gluten, not the old "Wheat") plus "+ Other" and "None"; Shellfish carried over from step 5, nothing else pre-selected; "Start using LifeTwin". Dropped: "QUICK SETUP · ONE PAGE" eyebrow, "0 cuisines selected", chips (tiles instead), "· you, 36". Screenshot 135.
  - F2 Add a person sheet (184:84): "Add a person" title + close, Name field (Jordan, focused), role control Adult / Child / Dependent (brief roles), "Add a person" button. Role control is my addition from the brief's data model; client to confirm, plus whether to add birthday and email invite here. Screenshot 136.
  - Open: per-person avoid list once more people are added (brief: foods to avoid per person).
- Sign in redesigned (Rohit: didn't like the first version; "award winning, sign in is the main screen"). Section 7b (183:17) now holds 4 frames, the old 3 were deleted:
  - D2 Sign in (185:2): grilled cod plate cut-out (cutouts/plate-grilled-cod-vegetables.png, Freepik 22192593) bleeding off the top right, a soft white card layered over it "Dinner / Grilled cod with vegetables", "Welcome back" (34 Bold), "Sign in to see this week's plan.", Apple / Google, "or with email", Email, black Continue, "Don't have an account? Create account". Email first, password on the next step. Screenshot 138.
  - D2 password (185:66): "Enter your password", account card (avatar A, alex@example.com, Change), password field focused with show/hide eye, "Forgot password?", Sign in button right under the field (keyboard takes the lower half). Screenshot 139.
  - D3 Reset password sheet (185:101) over the password step: email prefilled, Send link. Screenshot 140.
  - D3 email sent sheet (185:133): mail badge, "Check your email", "We sent a reset link to alex@example.com.", Open mail app, "Didn't get it? Resend link". Screenshot 141.
  - All sign-in copy is DRAFT for client. Hero photo is a 380 px cut-out from a 740 px preview: licensed download needed for launch.
- Sign in redone again (Rohit called the hero-card version bad). Problems owned: fake plan card shown to a signed-out user, plate crowding the back button, ten competing parts, a bare form with a loud avatar, nothing in common with the Welcome screen. Now in the J1 Welcome language, section 7b (183:17):
  - D2 Sign in (188:18): LifeTwin logo top left and close X (sign in is a modal from Welcome), "Welcome / back" in the J1 headline style (58 Bold, -3%), "Sign in to see this week's plan.", grilled cod plate cut-out bleeding off the right edge, no overlay card, three full-width buttons in thumb reach: black "Continue with Apple", white "Continue with Google", white "Continue with email", then "Don't have an account? Create account".
  - D2 Sign in / email (188:83): "Sign in with email", Email and Password together (password focused, show/hide eye), "Forgot password?", Sign in button above the system keyboard.
  - D3 Reset password sheet and email-sent sheet rebuilt on the email screen.
  - Copy DRAFT for client, Apple/Google wording follows Apple's sign-in guidelines. Screenshots 138, 139, 140 (whole section).
- D2 Sign in (190:24) rebuilt from Rohit's references (Webflow create-account card, Plopp "Ready for focus?"). Mapping: coloured header with big centred white title -> brand-teal header, "Welcome / back" 48 Bold centred; corner blobs / peeking character -> two real dish cut-outs peeking in from the edges (pumpkin walnut salad left, grilled cod right) cut off by the card; white card rising over the header (radius 32) holding everything; social buttons side by side -> black Apple + outlined Google; "or"; filled pill fields with placeholder inside (Email, Password) and the eye in its own small pill; underlined "Forgot password?"; black Sign in; "Don't have an account? Create account" with the link underlined. Light status bar and white close X. Previous version deleted. The "Sign in with email" screen (188:83) is now redundant (fields are on D2); kept until Rohit decides. Screenshot 138.
- Section "Onboarding / D2 Sign in variations" (192:46), below the artboard: 7 directions, each light (top row) and dark (bottom row), 14 frames. Same draft copy on all. V1 Editorial (76 px headline, underline fields, Sign in low in thumb reach). V2 Plate stage (cod plate on a disc, three stacked Continue with Apple / Google / email; no form until email is chosen). V3 Photo top (family table photo, form below). V4 Card stack (teal field, white form card with a tilted card behind). V5 Big mark (LifeTwin mark huge and faint behind the headline, round icon-only Apple/Google). V6 Photo and sheet (roast chicken photo, form on a rising sheet with grabber). V7 Minimal (app-icon tile, email field with arrow button, passwordless first step). Dark uses raw colours (bg .067/.078/.075, card .106/.122/.114, ink .95/.95/.93, accent .36/.76/.69); dark tokens are not variables yet. Primary button in dark is off-white with a dark label. Screenshot 141.
- Sign in variations narrowed to Rohit's picks: V1 Editorial, V4 Card stack, V7 Minimal (light top row, dark bottom row; section 192:46 now 3 columns). V2, V3, V5, V6 deleted in both modes.
  - V1 Editorial enhanced: hairline rule under the logo row (masthead), headline 88 Bold lh 80 -4.5% with "back" in brand teal (accent in dark), stronger underline fields, actions anchored to the bottom (Sign in, hairline "or" divider, Apple + Google, Create account).
  - V4 Card stack enhanced: LifeTwin logo in the header (white mark on teal), headline 54, subtitle at 78% white, the two cards behind made translucent white (28% / 14%) instead of mint, soft teal drop shadow on the form card, card trimmed to its content. Dark: stacked cards in two greys, 1 px card outline, no shadow.
  - V7 Minimal enhanced: app-icon tile 92 px radius 26 with soft shadow, headline 44, email field outlined in ink (1.5 px) as the one focal input, hairline "or" divider.
  - Copy unchanged and still DRAFT. Screenshot 142.
- Sign in, second polish pass (Rohit: "go with these 3 enhance more"):
  - V1 Editorial: field labels set as small uppercase (12 Bold, +8% tracking) above a long input rule, form moved down to fill the old gap, arrow added after "Sign in".
  - V4 Card stack: headline in two lines (64, lh 60); the grilled cod plate peeks in from the right edge behind the form card, the same device as the Plopp reference and the Welcome screen; one translucent card left behind the form.
  - V7 Minimal: email field 64 tall with a 48 px arrow button; "Continue with Apple" is now the filled black button (off-white in dark) and Google stays outlined.
  - Screenshot 143.
- Rohit trimmed the variations himself: kept "V4 Card stack / light" (without the cod plate) and "V7 Minimal / light", and deleted the rest, including the variations section and the dark versions. He asked to add these two so the client can pick either one. They are now in section "7b Sign in" (183:17), which grows to 2270 wide:
  - "D2 Sign in / option A (Card stack)" at x 80
  - "D2 Sign in / option B (Minimal)" at x 510
  - Both have a Dev Mode annotation: the client chooses one; build only that one; copy is DRAFT.
  - The old D2 Sign in (190:24) was removed.
  - Email screen and D3 reset sheets follow at 940 / 1370 / 1800.
  - Section 8 and the parent section shift right by 430.
  - Screenshot 144.
- Sign in option B (Minimal): password input added under email. Both fields white with a 1 px line outline. The black arrow submit button moved into the password field, next to the eye icon. "Forgot password?" added under it, right aligned. Layout moved up (icon at y 160) so Apple, Google and Create account still fit above the home indicator. Dev Mode notes removed from options A and B at Rohit's request. Screenshot 145.
- Option B (Minimal) worked on, then deleted at Rohit's request:
  - First, its close X was swapped for the round back button from the email screen, and its groups were re-spaced with even 38 px gaps.
  - Then Rohit asked for it to be deleted.
  - Option A (Card stack) is renamed "D2 Sign in" and is the only sign-in screen.
  - Section 7b shrinks back to 1840 wide; section 8 and the parent section shift left by 430.
  - Screenshot 146.
- 7b Sign in brought in line with the Card stack D2:
  - "D2 Sign in / email" deleted. It repeated the fields that are now on the D2 card.
  - New "D2 Sign in / typing" (x 510) is a clone of D2 with the keyboard up:
    - Content scrolled 261 up so the card sits at y 70 under a teal status bar backing.
    - Email is filled (alex@example.com).
    - The password field is focused: 1.5 ink outline, dots and a teal caret.
    - The system keyboard is at y 553.
  - D3 Reset password sheet and email-sent sheet rebuilt over the new D2 (scrim + sheet):
    - Sheet is now white with radius 32.
    - The email field is the D2 filled grey pill with no label.
    - Sheet heights are trimmed to their content.
    - "Resend link" is black, bold and underlined, like "Create account" on D2 (was teal).
  - Screenshot 147.
- "D2 Sign in / typing" (202:24) redone as a focus state after Rohit disliked the scrolled version.
  - The header stays but shrinks: logo row, "Welcome back" in one line at 34, and the subtitle at 15.
  - Card at y 210 holds only email (filled), password (focused, ink outline, teal caret), Forgot password? and Sign in.
  - Apple/Google, "or" and "Don't have an account?" fold away while a field is focused (dev: animate the collapse when a field gains focus, restore on blur).
  - The card ends at 488, well clear of the keyboard at 553.
  - Screenshot 148.
- "D2 Sign in / light theme" (203:46) added at x 1800 in 7b for Rohit to compare with the teal D2.
  - Cream bg (66:13), dark status bar (from 89:238), original teal LifeTwin mark (from 160:38).
  - Ink headline and close X, ink2 subtitle.
  - The card behind is primary-soft (66:9).
  - The white card gets a 1 px line outline and a soft neutral shadow.
  - Section 7b widens by 430; section 8 and the parent section shift right.
  - Screenshot 149.
- Rohit kept the teal D2. "D2 Sign in / light theme" was deleted and section 7b went back to 1840 wide (D2, typing, reset sheet, email sent).
- Option B (Minimal) rebuilt at Rohit's request ("i need back") as "D2 Sign in / option B (Minimal)" (208:434), x 510 in 7b.
  - Same as its final state before deletion: back button (from N1), teal app-icon tile with white mark, "Welcome back" 44, email field, password field with eye and black arrow submit, Forgot password?, "or" hairlines, black Continue with Apple, outlined Continue with Google, Create account, even 38 px gaps.
  - The typing and reset frames shift right by 430; section 7b, section 8 and the parent section adjust.
  - Export: exports/sign-in/1b. Screenshot 150.
- Rohit chose option B (Minimal). Enhanced:
  - Email and password now sit in one grouped white card ("Fields / Email + Password", 350x128, radius 24, 1 px line outline) with an inset hairline between the rows.
  - Leading Lucide mail and lock icons in ink3.
  - The eye and the black arrow submit sit in the password row.
  - Groups re-spaced with even 40 px gaps.
  - Export 1b updated. Screenshot 151.
- Option B: the arrow submit button was removed (Rohit).
  - Eye moved to the row end.
  - A full-width black "Sign in" (54) sits under Forgot password?.
  - Continue with Apple is now outlined like Google, so Sign in is the only black button (Apple's guidelines allow the outlined style).
  - App icon is 80 px; even gaps are 26 px so the footer still ends at 809.
  - Export 1b updated. Screenshot 152.
- Option B: Apple and Google side by side in one row (Rohit).
  - Each button is 170x54, outlined, labelled "Apple" / "Google" as on D2 (the full "Continue with ..." label does not fit at half width).
  - Even gaps grow to 42.
  - Export 1b updated. Screenshot 153.
- "D2 Sign in / option B (Minimal) / recommended" (213:13) added at x 940 in 7b, next to Rohit's one-row version (208:434).
  - Same screen with stacked full-width outlined "Continue with Apple" / "Continue with Google". These labels follow Apple's and Google's sign-in button guidelines; plain "Apple" / "Google" do not.
  - Even gaps of 26.
  - The frames after it shift right by 430.
  - Export 1c. Screenshot 154.
- Sign in final (Rohit chose option B Minimal, one-row Apple/Google):
  - "recommended" copy (213:13) deleted.
  - Then the teal card-stack D2 (167:857) deleted at his request.
  - Option B (208:434) renamed "D2 Sign in".
  - The flow after it was rebuilt on B:
    - "D2 Sign in / typing" (214:35): compact header (Welcome back 34, subtitle 15, back button), grouped field card with a 1.5 ink focus outline, email filled, password dots and teal caret, Forgot password?, black Sign in at 456, system keyboard at 553. Icon tile, social row and footer fold away while typing.
    - "D3 Reset password (sheet)" (214:91) and "D3 Reset password / email sent (sheet)" (214:160) sit over the new D2. The reset field is a single white row with a mail icon and a 1 px line outline, like the grouped card.
  - Section 7b is back to 1840 wide.
  - Exports in exports/sign-in refreshed (1 to 4).
  - Screenshot 156.
- QA pass on all onboarding + sign-in screens before client review.
  - Automatic scan (text outside frames, clipped text, dashes, empty text, repeated photos) found nothing real; the flagged overlaps are sheets, pickers and keyboards.
  - Fixed: "Skip" on F1 / F2 aligned with every other screen (33 px from the right edge, was 20).
  - Fixed: "Sign in" link on D1 Create account is now black and underlined like "Create account" on D2 (was teal).
  - Noted, not changed:
    - N4 photo version: "No preference" and "Low carb" photos are different files but look alike (grilled meat and vegetables).
    - D1 Create account still uses the older white labelled fields, while D2 uses the grouped card.
  - Screenshot 157.
- Round 2 after the client feedback of 6 Dec:
  - What the client asked for:
    - "do better"
    - references: Noom, Zoe, Nourish, Lifesum, Superpower
    - colour references: orange glass, pastel iridescent glass, Lifesum lime
    - glassmorphism
    - a Superpower-style video Get started screen
    - logo deferred, keep the Smiling U
  - New top-level section "Onboarding / Round 2 glass directions" (222:13) sits below the onboarding artboard. Old screens untouched.
  - Three rows, one per direction:
    - A Warm glass: peach gradient with orange glow, orange primary.
    - B Pastel glass: lavender, pink, mint and peach glow; ink primary; lavender accent.
    - C Fresh lime glass: lime gradient; dark green primary; lime Get started button.
  - Each row has three screens:
    1. Get started (video): full-bleed still standing in for a background video loop, soft-light colour grade + bottom shade, white Smiling U + LifeTwin, J1 headline "One plan for everyone at your table", frosted glass panel with "Get started" (DRAFT copy) and "Sign in".
    2. What matters most: N3 copy and cut-outs in glass tiles (white fill, background blur, white hairline) with a progress ring around a glass back button; selected tiles tinted with a check badge.
    3. Your plan is ready: N6 copy; daily targets as a glass hero card with big numbers; the four meals in one glass list with photos.
  - Glass recipe: white fill 16 to 55%, BACKGROUND_BLUR 20 to 28, 1 px white stroke at 38 to 90%, soft 5% drop shadow. Glows are blurred ellipses (layer blur 90).
  - Screenshot 158.

## 2026-12-07 Round 2: opening + welcome screens added to A, B, C
- Section 222:13 (page 02). Each row now starts with 4 new frames, and the earlier 3 frames move right by 1720.
  - A: 227:162 Opening, 227:187 Welcome 1, 227:285 Welcome 2, 227:336 Welcome 3
  - B: 227:395, 227:421, 227:520, 227:572
  - C: 227:632, 227:657, 227:755, 227:806
- Built from A0 v2 light (154:286) and the A1-J welcome screens (160:3, 130:342, 130:392). Old frames untouched.
- Row gradient and glow copied in. The white cards are now glass (white 55%, blur 24, white stroke). Teal changed to the row accent. Primary buttons use the row button colour. The Opening tile is a glossy accent gradient with a glass halo.
- Family avatar colours and the green check and red allergy colours are kept on purpose.
- The Smiling U dot tint now follows the row. The middle page dot on Welcome 2 was hidden in the J source; it is visible in the new copies.

## 2026-12-07 Round 2: HD photos on Get started (A1 222:15, B1 222:30, C1 222:47)
- Photo layers 222:16, 222:31 and 222:48 now hold full-resolution free Freepik photos at 1170×2532: A family cooking vegetables, B healthy bowls at the table, C couple preparing healthy food. See CREDITS.md.
- Added a "Top shade" gradient (220 px, row ink at 55% fading to 0) so the white logo and status bar stay readable on bright kitchens.
- These are still stills. The background video loop remains open.

## 2026-12-07 Round 2: cinematic video Get started, from the client's Superpower video
- New frame in each row at x 1800, after Welcome 3. The later frames move right by 430.
  - A 230:262, B 230:290, C 230:318
- Layout follows the reference: full-screen video, Smiling U wordmark at the top centre, no headline, white "Get started" pill, glass "Sign in", legal links.
- The poster layer holds a still from the video. The real loops are in design/video/{A,B,C}-get-started-cinematic.mp4: 888×1920 (H.264 Main 4.0 + silent audio, so phones and WhatsApp play it), 16 s, four clips with dips to black, and a row-tint overlay grade (A #E8641E, B #6E56CF, C #2E7D4F at 55%) plus a vignette.
- DRAFT copy: "Privacy Policy / Terms of Service" (needs the real links) and "Get started".

## 2026-12-07 Opening screens: smaller logo
- A 227:162, B 227:395, C 227:632. The logo tile is reduced from 96 to 79 px and the glass halo from 176 to 144 px, both kept centred. "LifeTwin" and the tagline move up to keep the same gap.

## 2026-12-07 QA pass before sharing Round 2
- Fixed a black strip on the right edge of the cinematic videos and posters. The cause was the ffmpeg blend filter at 1080 px wide; it now blends at 1088 px and crops to 1080. Re-encoded all three and replaced the posters (230:263, 230:291, 230:319).
- The Welcome 1 header logo (A 227:187, B 227:421, C 227:657) now uses the same tiled Smiling U as Welcome 2 and 3; it was a bare U.
- Checked and OK: Opening, Welcome 1-3, cinematic and photo Get started, What matters most, and Your plan is ready in all three rows.

## 2026-12-07 Round 2: card-stack welcome screens (from A1 77:458/512/562) in A, B, C
- Inserted after Welcome 3 at x 1800. The later frames move right by 1290.
  - A: 243:334, 243:398, 243:458
  - B: 243:534, 243:599, 243:660
  - C: 243:737, 243:801, 243:861
- The Hero panel is now a glass sheet (white 28%, blur, 36 px bottom corners). The cards are glass, and the front card is more opaque for legibility. The tiled Smiling U logo, the row accent, buttons and gradient and glow follow each row. Copy is unchanged from A1.
- Welcome 2 front card: removed the empty gap above the update box.

## 2026-12-07 Orange chosen: work moves to page 03
- Client team: orange (A). New variable collection "LifeTwin glass theme" (VariableCollectionId:260:412).
  - Modes: A Orange, B Lavender, C Lime.
  - Variables: glass/accent, glass/button, glass/ink, glass/ink2, glass/accent soft.
  - New screens bind to these, so a colour swap is a mode change.
  - glass/button is #CC4E0E, chosen so white text reaches 4.5:1. The older A screens use #F26A21 buttons (3.1:1); move them to the variable when they are finalised.
- Page 03, section 268:932 "Orange (final) / Onboarding: opening, welcome, get started, questions, plan": a copy of Round 2 row A. The original stays on page 02.
- Page 03, section 260:418 "Orange (final) / Onboarding: remaining screens", with 3 options each. Pick one later.
  - C1 Building your plan:
    - v1: progress list
    - v2: meals arrive around the logo, plus a progress bar
    - v3: full photo with a glass progress card
  - C3 Edit my answers:
    - v1: single list
    - v2: grouped (About you, Food, Allergies)
    - v3: tiles; "Not answered" is a dashed tile with "Add"
  - C4 Plan could not be made:
    - v1: starter plan list
    - v2: calm photo message
    - v3: inline notice on a starter day with photos
- DRAFT copy on C1, C3 and C4: progress lines, fallback wording, the starter meals and their reasons.

## 7 Dec: orange onboarding on page 03, same structure as the teal set
- Orange is chosen, so page 03 (2:5) now has the orange onboarding laid out like the teal one. The teal sections are untouched.
- 269:1065 Orange / Onboarding / A0. Opening
- 269:1066 Orange / Onboarding / A. Entry: Welcome 1-3 (headline), Welcome 1-3 (cards), Get started cinematic video (chosen), Get started photo
- 270:1065 Orange / Onboarding / B. Questions: a clone of teal 176:2, recoloured to orange glass. Subsections 1 About you, 2 Your body, 3 What matters most, 4 Any way you like to eat, 5 Any food allergies, 6 Your plan is ready, 7 Create account, 7b Sign in, 8 Who's at your table. N3 and N6 were swapped for the Round 2 designs (268:952, 268:1001).
- 260:418 Orange / Onboarding / C. Building your plan, answers, fallback (C1/C3/C4 v1-v3) now sits under B at x -80.
- Recolour rules: teal accent → glass/accent, buttons → glass/button #CC4E0E, ink and ink2 → glass ink, sheets #FFF8F3, focus strokes and keypad Done → accent. System keyboards, Google colours, scrims and person colours are kept.
- N3 Continue and N6 Save my plan buttons now bound to glass/button (#CC4E0E, 4.5:1 with white text).

## 7 Dec: C variants picked
- Rohit picked C1 v2 (meals arrive around the logo) and C4 v2 (calm starter-plan message).
- Section 260:418 is now "Orange / Onboarding / C. Building your plan, fallback" with only these two frames: 267:866 "C1 Building your plan" and 267:1060 "C4 Plan could not be made (starter plan)".
- The other 7 (C1 v1/v3, C3 v1-v3, C4 v1/v3) were deleted at Rohit's request; screenshots 162-165 still show them.
- C3 Edit my answers was not picked: the "Edit answers" link on N6 has no target screen yet.
- Later 7 Dec: the 7 unpicked variants were deleted. C1 (267:866) and C4 (267:1060) moved into B. Questions as subsection 276:412 "5b Building your plan", between 5 Any food allergies and 6 Your plan is ready. Subsections 6-8 shifted right by 1060. Section C (260:418) removed because it was empty.
- Flow check 7 Dec: N5 "No allergies" changed to the brief's "No food allergies" (both N5 frames; two lines, centred). Open flow gaps: question order differs from brief §6.1 (goals is Q2 in the brief); N6 "Edit answers" has no target; no email confirm after Create account; F1 avoid list is not per person; F2 has no email invite or birthday; weekly spend, what to connect, invite and demo mode not designed yet.
- 7 Dec: the 4 dev annotations on the orange screens were removed at Rohit's request; text kept in design/dev-notes-onboarding.md for handoff.

## 7 Dec: pending onboarding screens built (orange, page 03)
Brief §3, §5, §6.1. Kept to the fewest new screens.
- 283:460 "D4 Check your email (sheet)" in 7 Create account (brief "Auth callback"). Sheet reused from the reset-password sheet.
- F1 Who's at your table (270:2096): avoid label is now per person ("Anything Alex should avoid?"), new "Weekly food spend" row (Under $150 / $150 to $300 / Over $300), button now "Continue" (goes to F3).
- F2 Add a person sheet (270:2211): "Add by hand / Invite by email" switch, Role label, "Anything Jordan should avoid?" with the 9 allergens, nothing pre-selected.
- 284:412 "F3 Connect your health data" in 8 (brief "Health context"): lab report first (upload, confirm values, privacy line), then Apple Health, WHOOP, Health Records "Coming soon" (brief §6.9 device list). Button "Start using LifeTwin".
- 284:518 "E1 You're invited" in new subsection 284:517 "9 Invite (join household)": share meals and goals on, share lab details off by default.
- 284:596 "A3 See how it works / sample family" in A. Entry (brief §3 demo mode): "This is a sample family" banner, the Carter family (Alex, Jordan, Maya 9, Ray), "Explore the sample" and "Make it yours".
- D3 reset-password sheets recoloured to the warm sheet colour #FFF8F3.
- Subsections in B re-spaced left to right.
- DRAFT copy (not from the brief): email sheet sentence, spend ranges, F3 title/subtitle/descriptions, invite title/subtitle/descriptions, demo subtitle and member lines.
- F3 icons unified: 36 px badges like the other screens, stroke 2, similar-size glyphs (test tube, heart, pulse, folder), centred; Health Records no longer faded. A3 subtitle break fixed (check-ins kept together).

## 7 Dec: Home module started (orange glass, page 03)
- New section 292:462 "Orange / Home" below B. Questions. Frame 292:463 "H1 Home / Alex".
- Brief §6.2 items on the first view, in priority order (§10.1 "one thing now"):
  - Header: family avatars as the view switcher (Alex ringed = whose view), bell with unread dot, "Good evening, Alex", "Your view · Tuesday, December 8".
  - Tonight card (the one thing now): photo, TONIGHT 7:00 PM, Beef and pepper stew, "Fits all 4", Start cooking.
  - Week strip: 7 days, today filled, planned days dotted.
  - This week status: Food / Activity / Sleep rings with plain values, "Mostly on plan" (no judgmental score, §10.10).
  - Up next (max 3): snack + "Suggested for you" with Add; continues under the bar (scroll).
  - Tab bar Home · Plan · [Scan raised] · Progress · Shop; Ask ✦ floating bottom-right above the bar (§5).
- Not on the first view (go in H6 scrolled): family cards, quick actions, shopping summary, This week plan summary.
- DRAFT copy: "Mostly on plan", pillar values, "Your view".
- Mono eyebrows at 13 px (the welcome cards use 11 px; below the 13 px rule).
- 296:412 "H1 Home / Alex (full page)" (1876 tall) beside the first-view frame: Up next with 3 items (snack, suggested + Add, tomorrow breakfast), "Your table today" family cards (one metric each; Maya shows meals, no calories), Quick actions (Scan, Joyful Bites, Devices with not-connected dot, Progress), Shopping list summary, This week's plan summary (5 of 7 days, next 3 dinners). Tab bar pinned at the bottom, Ask above it.
- Suggestion renamed "Sautéed vegetables" (no wrap). DRAFT: family metrics, "14 items for this week", dinner names.

## 7 Dec: H1 v2 (fixes after review), beside v1 for comparison
- 298:664 "H1 v2 Home / Alex" and 298:412 "H1 v2 Home / Alex (full page)". v1 frames (292:463, 296:412) kept unchanged.
- Order in section 292:462: v1 first view, v1 full page, v2 first view, v2 full page.
- Fixes: check-in row in the Tonight card (Breakfast, Lunch, Snack ticked; Dinner dashed, not yet) = brief "day card ... and check-in"; Profile button next to the bell (brief header "profile"); bell shows a count "2" instead of a colour-only dot; Devices tile reads "Connect" with the dot; Up next starts after dinner (tomorrow breakfast, suggested, tomorrow snack); status "On plan so far", Food 2 of 2 days (full ring), Activity 6,200 of 8,000, Sleep 7 h 10 m of 8 h; "Open list" / "See plan" in #CC4E0E (4.5:1).
- Layout tightened (photo 84, week strip 64, status card 126) so the Ask button no longer covers the status card.
- Open for client: no numeric score (brief §6.2 says "score"); kept pillars only per §10.10.
- 300:412 "H1 v3 Home / Alex (full page)" at x 1800: no repeats (Rohit: "we dont repeat the things"). Quick actions removed: Scan and Progress are in the tab bar. Joyful Bites moved up as one row under Up next ("Craving something?" + brief mantra "Satisfy it, don't fight it."). Connect prompt not shown for Alex (devices connected; steps and sleep are on screen); it belongs on H2 first day / no device. First view is the same as v2 (changes are below the fold).
- Brief §6.2 lists the 4 quick actions: deviation to confirm with the client.
- Rohit chose v3. v1 and v2 frames deleted. Section 292:462 now holds 301:412 "H1 Home / Alex" (first view, made from v3) at x 80 and 300:412 "H1 Home / Alex (full page)" at x 510. Screenshots 176-179 still show v1/v2.
- Home reordered by priority (Rohit): 1 header, 2 Tonight + check-in, 3 Up next, 4 Joyful Bites row, 5 Your table today, 6 This week (Food/Activity/Sleep), 7 This week's plan with the week strip inside (strip and "5 of 7 days planned" were a repeat as separate blocks), 8 Shopping list. First view rebuilt from the full page: 302:424 "H1 Home / Alex"; full page 300:412 (1840 tall).

## 7 Dec: Home premium variations (section 303:412 "Orange / Home variations (premium)", right of Home)
- Same content and priority as H1, light orange glass only (Rohit: no dark theme, no full-bleed top photo; V1 Editorial and V2 Evening were made and deleted at his request).
- 305:412 "V3 Home / Cut-out plate (full page)": stacked hero card with a cut-out plate (chicken curry with rice) breaking out of the card, check-in as 4 progress segments with labels, Up next as a photo carousel (Add on the suggestion), then Joyful Bites, Your table today, This week, This week's plan, Shopping. Tab bar: thin orange line above the active tab, Scan as a dark rounded square.
- 306:412 "V4 Home / Bento (full page)": Tonight tile (photo + text side by side), then two tiles: Today check-in list and This week bars (Food / Activity / Sleep) - status moves onto the first screen; then Up next, Joyful Bites, Your table today, This week's plan, Shopping. Tab bar: floating glass capsule, active tab expands to icon + "Home", Scan dark circle inside.
- 8 Dec: Rohit picked H1 Home / Alex (full page) (300:412) as the Home design. V3 and V4 variations stay in 303:412 for reference only.
- 8 Dec: variations section 303:412 (V3, V4) deleted at Rohit's request; screenshots 182-183 keep them.
- 8 Dec: Tonight photo enlarged to 168 px in both H1 frames (302:424, 300:412) so the dish reads clearly.
- 8 Dec: "This week" status card redesigned: the 3 rings became 3 rows (36 px icon badge, label, value on the right, 6 px progress bar), matching the plan card's badge style. Card is 208 tall; the full page is now 2002 tall. "6,200 of 8,000 steps": "steps" is DRAFT copy.
- 8 Dec: First view (302:424) gets a 90 px scroll fade above the tab bar, so the content under the Ask button reads as scrolling, not as an overlap.
- 8 Dec: Covered the last gaps against the current-app Home. The This week card gets a tip line: "TIP FOR ALEX" plus "A 10-minute walk after dinner will help your meal settle." (copy from the current app). The Plan tab gets an 8 px accent dot for unplanned days (5 of 7 planned). Card is 296 tall; the full page is 2090. Health Connect goes to H2 (first day). Day arrows were dropped; that's a client question.
- 8 Dec: "H1 Home / Alex (short)" (312:412) placed next to the full page for comparison, 1685 tall vs 2090. Changes: the week strip moved under the greeting (View line now just "Your view"); the This week's plan card and the Shopping list card were removed (both live in their tabs); the 4 family cards became one "Family row" card (avatar, name, metric, value); the Shop tab got a "14" count badge. Order: header + week strip, Tonight, Up next, Joyful Bites, Your table today, This week + tip.
- 8 Dec: Short H1 (312:412): the week strip now sits on a glass card, using the same fill, stroke, shadow and 24 radius as the other cards. It is 80 tall and the frame is 1701.
- 8 Dec: "H1 Home / Alex (no device linked)" state added next to the short H1. In the This week card, the Activity and Sleep rows drop their bars and show "No device linked yet" (DRAFT) with a "Connect" action on the right. This is where Health Connect lives on Home, and it disappears once a device is linked.
- 8 Dec (brief re-check, §6.9 "make that link visible"): the Tonight card in the short H1 and the no-device state now ends with a test-tube icon and "Based on your lab results from Nov 12" (DRAFT). New state "H1 Home / Alex (no lab report)" (317:444): the line reads "Based on your goals and allergies" with an "Add lab report" link (DRAFT). This is the §6.9 no-lab prompt, with no extra card.
- 8 Dec (§6.2 "pick any day, back up to 120 days"): the short H1 and its states get "‹ December ›" on the "Your view" row, to page between weeks. New state "H1 Home / Alex (past day, Mon Dec 7)" (318:460): the pill moves to Mon 7, today's date turns orange, the Day card shows Monday's dinner (roast chicken photo) with all 4 check-ins ticked, and the button becomes "Back to today" (DRAFT).
- 8 Dec (§6.2 profile items): "H1b Profile menu (sheet)" (320:412) is a bottom sheet over the short Home, opened from the profile button. It has an Alex header ("Household admin") and 6 rows with icon badges: My health profile, Edit details, Health connect, Notifications, Privacy & data, Settings.
- 8 Dec: Removed the old long H1 frames (300:412 full page, 302:424 first view). The short version (312:412) is now "H1 Home / Alex". The Home section holds H1 plus 3 states (no device linked, no lab report, past day) and H1b Profile menu, re-spaced from x 80.
- 8 Dec: "H1 Home / Alex (compact)" (322:412) placed next to H1 for comparison; 1562 tall vs 1727.
  - Tonight card is 298 tall (was 390). The photo is 150 px, with the eyebrow and dish name in white over a dark bottom gradient. Below it: "Fits all 4" + Start cooking, then the lab line. The check-in is one inline row (18 px ticks, labels beside them, spaced evenly).
  - This week card is 223 tall (was 296), restyled as 3 editorial columns split by hairlines: a mono label (FOOD / ACTIVITY / SLEEP), a 26 Bold number (2/2, 6,200, 7h 10m), the unit (DRAFT "days on plan", "of 8,000 steps", "of 8 h") and a 4 px bar. The tip is a lightbulb icon + 2 lines, with no eyebrow.
- 8 Dec: The editorial This week columns were rejected ("dont like this"). Compact H1 (322:412) now uses 3 nested rings (100 px, 9 px strokes; Food #CC4E0E, Activity #F26A21, Sleep #F7A26A, tracks at 18%) with a key on the right (colour dot, label, value on the right) and the tip below. Card is 235 tall; frame is 1574.
- 8 Dec: The nested rings were rejected too. Frame "This week options" (325:423) puts 3 directions side by side:
  - A: three glass tiles (icon, label, bold value, unit) + a tip card. About 238 tall including the title.
  - B: a statement card, "THIS WEEK / On plan so far" in 24 Bold, with 3 mini rings + values and the tip. 206 tall.
  - C: a week-dots card, M–S columns with today highlighted, Food/Activity/Sleep rows (filled = met, ring = today in progress, faint = upcoming), and the tip. 274 tall.
- 8 Dec: Option B (statement card) chosen for This week. It is now in H1 (322:412, the compact build, now named "H1 Home / Alex") and in 3 states rebuilt from it: no device linked (326:450, Activity/Sleep rings empty with "Connect"), no lab report (326:660), past day (326:871). Ring ends rounded with 4 px caps. The old H1, the old states and the options frame were deleted. Headline variants to write (DRAFT): "On plan so far" / "A little behind on sleep" / "Great week".
- 8 Dec spacing pass (all 4 Home frames):
  - Card padding is 16 everywhere. Up next: photo 16, text 78, dividers end 16 from the right, Add button 16 from the right. Joyful row: badge 16, text 64. Tonight: "Fits all 4" and the lab line at 16, the check-in spread edge to edge.
  - The week strip is centred (27/27).
  - Vertical rhythm: 24 between sections, 10 from a title to its card, 12 between cards.
  - Frames are 1539 tall.
- 8 Dec: 3 tab bar variations on first-view copies of H1, each with a 170 px bottom scroll fade and the bar fill at 90% with a 24 blur:
  - TB1 Floating glass (328:423): inset 16, radius 36, 72 tall, Scan raised -22.
  - TB2 Flat minimal (328:633): full width, 90 tall, top hairline, a 3 px orange line above the active tab, Scan an inline 44 rounded square (r16).
  - TB3 Floating glass with active highlight (328:845): inset 16, radius 38, a 40 soft-orange circle behind the active icon, Scan an inline 48 circle.
- 8 Dec: TB1 floating glass tab bar chosen. It is now in H1, the 3 states and H1b Profile menu, with the bottom scroll fade, the home indicator outside the bar and Ask 16 above the bar. The TB1/TB2/TB3 variation frames were deleted and the section re-spaced.
- 8 Dec: The Tonight card has one action again. The lab line was removed from all Home frames (card now 270, frames 1511); the lab reason moves to Meal detail ("why this meal", §6.9). The no-lab state (326:660) now has a full-width row in the This week card instead of the tip: badge with test tube, "Add a lab report" + "Plans use your goals and allergies until then" (DRAFT), and a chevron. Missing-data prompts (devices, lab) now all live in the This week card.
- 8 Dec UX review fixes (all Home frames):
  - This week labels are now weekly: "Food days", "Avg steps", "Avg sleep" (DRAFT).
  - Family values show goals: 62 of 90 g, 8,100 of 10k, 3 of 4 eaten, 1.4 of 2.3 g.
  - The past-day state says "Your table on Monday" with Monday's values: 88 of 90 g, 9,400 of 10k, 4 of 4 eaten, 1.9 of 2.3 g (sample data).
  - The Shop "14" count was removed (keep only the Plan dot).
  - Profile menu "Notifications" was renamed "Notification settings" (the bell is the feed).
  - Tap areas and the Ask overlap are in design/handoff-notes-home.md.
- 8 Dec: The "Fits all 4" avatar stack (4 colour circles with no letters, repeating the family switcher) was replaced by an 18 px check-circle icon + "Fits all 4" in all Home frames.
- 8 Dec:
  - "Fits all 4" avatar stack restored with initials: 26 px circles, 13 SemiBold white letters A/J/M/R, 2 px white outline, 23 px step.
  - No-lab row icon changed from a test tube to file-plus (a report you add).
  - This week rings were congested: each column is now stacked and centred (36 ring, value 15 SemiBold, label 13). The card is 242 tall (238 in the no-lab state); frames are 1547.
- 8 Dec:
  - The tip row gets the same 36 badge + 20 icon as the lab row, with text at 64.
  - This week rings: the stacked 36 px version was rejected ("not looks good"). Rings are now 60 px with a 6 px stroke, the value inside (16 SemiBold: 2/2, 6.2k, 7.2 h; DRAFT units) and the label below.
  - No-device state: "–" inside the empty rings and the labels read "Connect steps" / "Connect sleep" in button orange.
  - The card is 248 tall.
- 8 Dec: The This week ring row is aligned to the card content edges: ring 1 left at 16, ring 3 right at 334, ring 2 centred between (centres 46/175/304; the no-device state uses 46/170/294 so "Connect sleep" fits).
- 8 Dec: No-lab state: desc shortened to "Plans use goals and allergies until then" (DRAFT), card padded to 248 so the frame is 1553 like the others and the tab bar/Ask line up across all 4 frames.
- 8 Dec: "H1 Home / Alex (week line)" (341:412) placed next to H1 for comparison; 1329 tall vs 1553.
  - The This week card was removed.
  - Under the greeting there is now a 40 px "Week line": check-circle icon, "On plan this week" (15 SemiBold), "Food 2/2 · 6.2k steps · 7.2 h sleep" (13 ink2) and a chevron. Tapping it opens Progress.
  - The tip moves to the Ask sheet as a suggested question. Missing-data prompts would take the line's place ("Connect a device for steps and sleep ›").
- 8 Dec: Week-line copy (341:412): the week line is now a glass row card like the Joyful row (36 badge + check icon, title, pillars line, chevron), 64 tall. The header is back to greeting → "Your view ‹ December ›" → week strip. Priority order: Tonight → Up next → Your table today → On plan this week → Joyful Bites (optional, last). Frame is 1357 tall.
- 8 Dec: The This week card stays on the dashboard (the week-line copy 341:412 was deleted).
  - Compact layout: "THIS WEEK / On plan / so far" (22 Bold, 2 lines) on the left, three 52 px rings (5 px stroke, value inside) on the right. The ring group's right edge sits on the 334 content line, and the headline baseline aligns with the label baseline.
  - The card is 174 tall (172 in the no-lab state).
  - No-device state: "+" in the empty rings, orange labels.
  - Priority order: Tonight → Up next → Your table today → This week → Joyful Bites. Frames are ~1467 tall.
- 8 Dec icons/colours pass:
  - Every badge icon (tip, lab, Joyful) uses glass/button #CC4E0E; Joyful was #F26A21.
  - Tab bar active = button, inactive = ink2, all bound to variables.
  - Check-in ticks are stroke 2.
  - Chevrons are ink2; the week arrows are ink.
  - Bound paints are re-set with explicit base colours (paints created with a black base rendered black in some frames).
- 8 Dec, family switcher (§6.2, §10.5):
  - All Home frames: "Your view" gets a 14 px chevron-down (ink2), so the line reads as the switch label.
  - H3 "Home / Maya (child view)" (346:464) and H4 "Home / Jordan (switched view)" (346:677) added. Avatar order stays A·J·M·R; the selected person gets the 44 px size + orange ring. The view line turns orange SemiBold ("Maya's view ▾" / "Jordan's view ▾"). Up next shows "SUGGESTED FOR MAYA/JORDAN". This week values: Maya 2/2, 9.1k, 9.5 h; Jordan 2/2, 8.4k, 6.8 h. Tips (DRAFT): "A glass of milk with dinner helps Maya build strong bones." / "Lights out by 10:30 gets Jordan closer to 8 hours of sleep." Maya's view shows no calories anywhere.
  - Interactions for the handoff: tap another avatar to switch the whole Home; tap the active avatar to open Family; "<name>'s view ▾" opens the same switch.
- 8 Dec: The view chevron and the ‹ › month arrows are optically aligned to the text x-height (centre at 58% of the text box) instead of the box centre. The chevron gap is now 2 px. Applied to all 6 Home frames.

## 8 Dec: profile menu is now a right-side drawer (H1b, 350:423)
- The profile button is top-right, so the menu slides in from the right: 320 px panel, full height, rounded left corners, scrim over Home, close button top-right in the same spot as the profile button.
- Rebuilt on a fresh H1 background (old bottom-sheet frame 320:412 deleted).
- Rows, grouped by hairlines (no group labels):
  1. My health profile, Edit details
  2. Family & sharing (new: add member, invites, per-person sharing), Health connect
  3. Notifications, Privacy & data, Sources (new, brief §5/§7), Account (was "Settings")
  4. Sign out (muted, no chevron)
- "Settings" renamed "Account": the brief's Settings holds notifications, privacy, sources and delete account; three of those are already rows, so Account keeps only email, password and Delete account (no repeated items). Flag to client.
- Video check: the current app's profile "G ▾" button never opens in the recording; Health Connect is a Home tile there, here it lives in the drawer + the Status card no-device / no-lab prompts.

## 8 Dec: profile drawer made premium (350:423)
- Warm gradient panel with a soft orange glow top-right, left shadow over Home.
- Header: 64 px avatar with white ring + soft shadow, "Alex" 24 Bold, "Household admin · 4 at your table" (DRAFT copy).
- "Health profile | Edit details" merged into one glass card with two actions (orange icons = the only accent).
- Rows moved into two glass cards (iOS inset-grouped): Family & sharing (4 people), Health connect (Apple Health) / Notifications (On), Privacy & data, Sources, Account. Ink line icons, no badges, light chevrons, trailing status values (DRAFT).
- No group labels; spacing does the grouping. Sign out anchored at the bottom, muted.

## 8 Dec: setup + invite redesigned premium (section 8b, 355:1364)
F1 355:1365, F2 446:479, F3 356:593, E1 356:660. Same language as the approved profile drawer. Background = the original orange gradient + Glow frame (matched to the other screens on request).
- Shared: 2-step progress bar at top (F1 → F3), 30 Bold titles, glass cards, selected tiles = white + orange border + corner check badge (state not by colour alone), one filled button per screen.
- F1: people as a "table" row (Alex avatar + dashed Add circle, hint "Partner, kids, anyone you cook for" DRAFT); allergy note "Allergies come first in every plan." DRAFT; white thumb on the spend segmented control.
- F2: avatar preview that takes the typed initial; NEW Relationship + Birthday fields (checklist F2 required them); role as 3 icon cards; "+ Other" moved to the heading row; button "Add Jordan".
- F3: lab report as the hero card with a soft Upload button (keeps one filled button on screen); devices in one glass list with outline Connect buttons.
- E1: Alex in front of Maya and Ray (the table you join); sharing rows with icon tiles and toggles; note now points to Privacy & data (the drawer has no Settings row).
- Old versions kept in sections 8 / 9 until the user approves, then delete.

## 8 Dec: old setup + invite frames replaced
- Deleted old F1 270:2096, F2 270:2153, F3 284:412, E1 284:518.
- Premium versions moved into their places: section 8 "Who's at your table" now holds F1 355:1365, F2 446:479, F3 356:593; section 9 "Invite" holds E1 356:660. Temp section 8b removed.

## 8 Dec: sign-in field icons removed
- Removed the mail and lock icons from the email/password fields in D2 Sign in, D2 typing, D3 Reset password and D3 email sent (both the earlier and the glass sets). Text, divider and caret moved left by 32 so the text starts 22 px in. Eye (show password) icon kept: it is an action.

## 8 Dec: D3 Reset, D3 email sent, D4 Check your email sheets improved
Frames 270:1983, 270:2039, 283:460 (glass set). Same sheet language as F2: warm gradient top, 28 px corners, top shadow, grabber + close button (sheets had no visible close before).
- D3 Reset: 24 Bold title, subtitle broken over two lines, "Email" label above the field, field in focused state (orange border + soft ring + caret), Send link.
- D3 sent + D4: centred layout. Envelope hero (white disc in two soft-orange rings) with an orange check badge = "sent". 26 Bold title, email address in SemiBold ink. Open mail app, then two text links: "Didn't get it? Resend link" and NEW "Wrong email? Change it" (DRAFT; covers a mistyped address, checklist D6). Sheet height fits content.
- Earlier non-glass D3 set (214:*) left as is.

## 8 Dec: Home urgent alert + premium Home proposal
- 362:412 "H1 Home / Alex (urgent alert)": red-bordered alert card under the view line, above the week strip (safety first, brief §7). "URGENT · RAY", "Ray's blood pressure is 182/121", "Measured 6:42 PM. If Ray has chest pain, trouble breathing or a severe headache, call 911 now." (DRAFT, needs the client's clinical review), Call 911 (filled red) + Call clinician (outline). Red is a fixed danger colour, not a theme variable.
- 363:412 "H1 Home / Alex (premium proposal)": Tonight as a full-bleed photo hero (frosted time label, 28 Bold white title, detail line DRAFT "Ready in 45 min · uses peppers from your fridge", avatars + white Start cooking button floating on the photo, check-in band under it); Up next as a swipeable row of photo cards with the third peeking; family avatars wrapped in progress rings (Alex protein 69%, Jordan steps 81%, Maya meals 75%, Ray sodium 61% of limit).
- Both placed in the top row of section "Orange / Home" (user: all screens in one row).
- Waiting for approval before applying the proposal to the other Home states.

## 8 Dec: premium proposal declined, ring avatars kept
- User: keep the previous Home design, but likes the ringed avatars. Deleted 363:412 (proposal).
- "Your table today" avatars now have 52 px progress rings (3.5 px, accent, round caps, soft track) on all Home frames: H1, no device, no lab, past day (Monday values: 98 / 94 / 100 / 83%), Maya view, Jordan view, urgent alert, drawer background. Fill = value ÷ goal from each frame's own text.
- Urgent alert body: manual line breaks to avoid the "911 now." orphan.

## 8 Dec: urgent alert shortened + dismiss
- Card 196 → 151 px. Body is one line: "Chest pain or hard to breathe? Call 911." (DRAFT, clinical review). Buttons 40 px.
- New × dismiss (32 px, top-right). Dev note: dismissing hides the card on Home only; the alert stays in Notifications and Ray's record, and it comes back if a new urgent reading arrives.

## 8 Dec: Home states: no dinner planned, first day, loading
All in the top row of "Orange / Home".
- 369:412 "H1 Home / Alex (no dinner planned)": Tonight card without photo: cooking-pot tile, "TONIGHT", "No dinner planned yet", "Pick one that fits all 4, or let LifeTwin choose." (DRAFT), button "Plan tonight"; check-in kept. Card 46 px shorter.
- 370:428 "H2 Home / Alex (first day)": "Welcome, Alex"; Monday before the account greyed with no dot; all four meals not ticked; family values "Not yet" with empty ring tracks; This week "Day 1 of your week", rings empty with "–", tip "Tick meals as you eat them. Your week fills in from here." (DRAFT). Tonight's dinner shown because onboarding already made the plan.
- 370:658 "H1 Home / Alex (loading plan)": skeleton pattern for AI loading (brief §10.8): soft-orange photo block with a spinner + "Picking dinners the table will enjoy…", grey skeleton bars for avatars, button and Up next rows. Check-in, family and This week stay live (not AI data).

## 8 Dec: Home module complete
All in the top row of "Orange / Home" (292:462).
- H6 Health connect, three states (opened from the drawer row and the Status card prompts):
  - 373:424 nothing linked: family switcher top-right (labs and devices are per person), lab report card with the only filled button "Upload report", devices list, "No wearable? Log sleep, steps and mood in the daily check-in." card, privacy footer.
  - 374:423 connected: subtitle "Plans use your lab results and Apple Health.", lab "✓ Nov 12 · values confirmed" + soft "Add new report", Apple Health "Connected · synced 2 h ago" + grey "Disconnect", no No-wearable card.
  - 374:506 WHOOP error: soft red banner above the devices list "WHOOP didn't connect / Sign-in was cancelled or timed out." + "Try again" (from the current-app video's error banner, brief §10.9).
- 375:412 H5 Notifications (bell): "Mark all as read"; New (2, orange dot, soft-orange icon tiles): weekly brief ready, Jordan joined; Earlier: tonight's dinner, Ray's lipid test due (test reminder), Ray's lab values saved. Copy DRAFT.
- 375:496 H7 Notification settings (drawer > Notifications): Daily nudges, Weekly brief, Test reminders as toggles; Health alerts "Always on" (no toggle); lock-screen note "Lock-screen messages never show health values." (brief §6.11).
- 375:558 drawer, nothing linked: Health connect row shows an orange dot + "Not linked" (brief §6.2 "dot if nothing is connected").

## 8 Dec: Home tap audit, fixes and missing destinations
- Audit (every Home frame): text ≥13 px OK, no black-paint bugs. Fixed: "Nov 12 · values confirmed" overflowed its card (fixed-width box); bell showed 2 on the first day (hidden: no notifications yet); urgent state bell now 3.
- All toggles in the file resized to 40 × 24 (knob 20) on request, one size for the whole app.
- New destinations so every Home tap leads somewhere designed (map: design/home-tap-map.md):
  - 377:412 H8 Pick a day: calendar sheet, Dec 2026, today pill, planned dots (orange) and checked-in dots (grey), "You can look back 120 days."
  - 378:423 future day (Wed Dec 9): pill on W, today's 8 in orange, day plan card with 4 meals (DRAFT meals) + "Back to today"; Up next and Your table today hidden (no data for a future day).
  - 379:412 H9 Dinner check-in: Ate it / Ate part of it / Ate something else / Skipped, "Who ate?" avatars, Save.
  - 379:699 H6b Disconnect Apple Health: keep vs delete synced data (the H6 footer promise), red Disconnect, Cancel.
  - 379:806 H10 Whose view menu (from "Your view ▾"): names + roles (Maya "Child · no calorie numbers"), check on current, "Manage family".

## Future day: meal photos + button (8 Dec)
- Future day (378:423), Day plan card: each of the 4 meal rows now has a 52×52 photo (radius 14, hairline) on the left; text moved to x 80; row pitch 72; dividers start under the text.
- Photos (new, used nowhere else): scrambled eggs on toast, red lentil soup with bread, hummus with carrot sticks, salmon on rice. 3x thumbs in design/photos/thumbs, credits in CREDITS.md.
- "Back to today" is now a full-width soft button (318×48, radius 24, label centred), same as the other soft buttons. Card 412 tall; Status card, Joyful Bites and chrome reflowed; frame 1147 tall. Screenshot 259.
- Fix: "Back to today" blended into the card (soft peach on peach). Now a white outline button: white 85%, 1.5 px orange border, soft orange shadow, SemiBold orange label. Screenshot 260.

## Plan and cook module (started 8 Dec)
New section "Orange / Plan and cook" (383:423) below Home. All copy is DRAFT.
- P1 Plan week (383:424), Plan tab active. Title "This week", "Dec 7 – 13 · planned for 4", the Home week strip (today Tue 8). "Today, Tuesday · 3 of 4 eaten". The next meal is the hero: same dinner and photo as Home Tonight (Beef and pepper stew), why-this-meal line with Ray's Nov 12 lab, portions for each person, and three actions: Swap, Replace, Eaten (brief §6.3). "Eaten today" card: breakfast, lunch and snack with photos and an orange tick. "Weekend meal prep" entry card. Shopping is not repeated (it's in the tab bar). Screenshot 261.
- P2 Meal detail (384:434): full-bleed photo, glass Back, warm sheet panel. Why this meal + "Based on Ray's lab report, Nov 12" (brief §6.9 link made visible), Compared with your usual stew (salt, fiber, oil; no calories), Portions for each of you (Maya: no numbers beyond bowl size), Prep ahead / Pair with, Ingredients (serves 4), Method (5 steps), Family twist / Storage, fixed "Start cooking" button. Screenshot 262.
- Next: P3 Swap sheet (3 alternatives + Undo toast), P4 Replace / Your pick, P5 Cook mode, P6 Weekend meal prep, loading "Writing the recipe…" / "Replacing…", no-plan empty state.
- Fix: the "Orange / Plan and cook" section had been created on page 02 by mistake. It is now on page 03 "Screens, states and Play Store", under Orange / Home (y 8941).
- P3 Swap sheet (385:434): 3 alternatives with photo, time and reason, "Show 3 more". Screenshot 263.
- P4 Swapped (385:608): dinner now Lemon chicken with potatoes, dark toast "Dinner swapped · Undo" above the tab bar, left of Ask. Screenshot 264.
- P5 Replace / Your pick (390:456): search "chicken soup", one match from our recipes, "Use "chicken soup"" as your own (checked for allergies first), note: one pick of your own per day, the rest of the day adjusts. Screenshot 265.
- P6 Replacing (390:630): dinner card as skeletons with the single progress line "Replacing… checking it works for all 4 of you"; Eaten today stays (not AI). Screenshot 266.
- P7 Cook mode (392:423): close, dish name, ingredients list button, 5-part progress, "Step 2 of 5" in 30 Bold, For this step ingredients, 5:00 step timer, tip, "Screen stays on while you cook", Back + Next step. Screenshot 267.
- P8 Weekend meal prep (392:499): Sunday Dec 13 · about 2 hours; Lunches (Quinoa vegetable bowl ×4), Dinners (Turkey chili Mon/Wed, Chicken and green bean bake Tue) = the 4 lunches and 3 dinners on P1; Order of work timeline; "Stock & Shop" adds the 14 missing items to the list. Screenshot 268.
- P9 Writing the recipe (392:552): hero, title and meta are known, the rest is skeleton with "Writing the recipe… portions for each of you"; Start cooking disabled. 
- P10 No plan yet (392:680): week strip without planned dots, card "Let's plan this week", Make my plan, Add a meal myself. Screenshot 269 (whole row).

## Home audit (8 Dec, evening)
- Mistake fixed: Future day (Wed Dec 9) breakfast and snack did not match Home Up next ("Tomorrow 8:00 AM Oatmeal with orange", "3:30 PM Yogurt with raspberries"). Future day now uses those meals and the same photos. Screenshot 271.
- Missing state built: H11 Home / Alex (offline) (393:654). Tonight card becomes "You're offline", check-ins saved on the phone, last updated time, outline "Try again"; Up next "Add" disabled; the rest shows saved data. Brief §7 graceful degradation, §10.9. Screenshot 270.
- Tap map: Tonight, Start cooking, Up next and Plan tonight now point to P2 / P7 / P5 (Done).
- Still open for the client (deliberate deviations, not misses): no quick-action grid (Scan, Progress are in the tab bar, Joyful Bites has its row, Devices lives in the profile drawer with a dot) and no shopping summary on Home (Shop tab). Listed in next-screens-plan.md question 4.
- H11 offline: kept your side-by-side icon + text layout; button now 20 px under the text, card 208 tall, everything below moved up 62 px (frame 1405).

## Home full audit (8 Dec, night): every tappable item, every screen, vs brief
- Fixed H5 Notifications: the weekly brief said "6:30 PM" today, but H7 says it comes every Sunday. Now "Sun" with last week's numbers, listed under Jordan's newer item. Monday's dinner reminder said "Beef and pepper stew" (that's tonight); now "Roast chicken" like the past-day screen. Screenshot 275.
- Built H12 Urgent (Ray) (396:423): the brief's dedicated Urgent screen, opened from the urgent card. 182/121 reading with source, "Call 911 now if Ray has any of these" (chest pain, trouble breathing, back pain, numbness or weakness, change in vision, trouble speaking), "If Ray feels fine", "Checked on this phone, not by AI. Based on American Heart Association guidance." + Sources, red Call 911, Call Ray's clinician, Measure again. Wording needs the client's clinical review (brief §7). Screenshot 272.
- Built H1 suggestion added (396:496): Add becomes "Added", toast "Added to Thursday lunch · Undo". Screenshot 273.
- Built H13 lock-screen notifications (396:728): shows the §6.11 rule, no health values on the lock screen ("Ray has a new reading · Open LifeTwin to see it"). Screenshot 274.
- Tap map updated: every Home tap now goes to a built screen, a system screen, or a later module (listed at the end of home-tap-map.md).
- H12 Urgent: bottom bar 214 tall so "Measure again" sits clear of the home indicator; the trust line is now a small glass card (shield in a soft circle, text, "See sources ›"), 24 px above the bar. Frame 1162.
- H13 lock screen: app icons now use the Smiling U tile (clone of 239:295 from Welcome 1), 38 px, radius 9.

## Joyful Bites (J1-J5), in section "Orange / Home" (8 Dec)
At the right end of the Home row (x 11260-12980), entry is the Home "Joyful Bites" row. Brief §6.6.
- J1 Pick a craving (404:423): "For Alex" person switch, tagline "Satisfy it, don't fight it.", search "Any dish, any cuisine", 6 moods as plain tiles, Popular dishes scroll (Pizza, Ice cream, Burger, Biryani, Tacos).
- J2 Picks, mood or search (404:572): one list screen for both a mood tap and typed search ("pho" shown). Each row: cuisine + why it fits today. "Search as typed" for anything not listed.
- J3 Checking your day (403:1680): loading, same pattern as P9.
- J4 Result, Alex (403:1709): how it fits your day, healthier twist (frozen yogurt with banana and almonds, "Log the twist instead"), nutrition per scoop (Calories 140, Protein 2 g, Sat. fat 4.5 g, Added sugar 14 g), where to get it (home / eating out), Log it.
- J5 Logged, Maya (403:1808): child, so no Nutrition section; "Logged for Maya · Undo" toast, outline "Done" button, twist link becomes "Swap for the twist".
Photos: design/photos/jb-*.jpg and thumbs/jb-*.jpg (credits in CREDITS.md).

Audit fixes (8 Dec): no "Lunch was light" (it is 9:41 AM), adult tip no longer says kids' cup, curly apostrophe, no repeated "Logged" on J5, J2 note removed (repeated the action), dish labels aligned, J1/J1b/J2 bottom glow softened, mood dead end fixed with J1b.
Audit 2 (8 Dec): J1b merged into J2 (same layout, fewer screens). J3 skeletons now match the J4 card sizes. J5 twist is nut-free (frozen yogurt with berries) because Maya has a tree-nut allergy; the almond photo was a safety mistake. Alex's twist photo cropped to the bowl (kiwis removed). "Where to get it" now says where (grocery store, ice cream shop), one line each.
Ice cream hero (J3-J5) and J1 thumb replaced 8 Dec with a warmer, premium shot (bowl on oak, peach linen, vanilla pod; AI-generated, see CREDITS). Large Freepik previews (?w=1380) carry a watermark: never use them.
J1 Popular row (pizza, burger, biryani, tacos) restyled 8 Dec to match the ice cream shot: one set-up (oak table, peach linen, soft window light), AI-generated.

## Family / Manage family (M1-M4), in section "Orange / Home" (8 Dec)
After J5 in the Home row (x 13410-14700). Brief §6.10. Entry: H10 "Manage family" and drawer "Family & sharing". Built on the H7 settings template (back, title, glass cards, 40x24 toggles). Prefix M because onboarding already uses F1-F10.
- M1 Family (417:412): 4 members with role and status (Alex admin, Jordan joined today, Maya child no calorie numbers, Ray joined Nov 2), "Add a person" opens the onboarding sheet F2 (446:479, add by hand or invite by email; not duplicated), privacy line.
- M2 Maya (417:539): allergies (tree nuts, checked in every plan, scan and treat), foods to avoid, child rules (no calorie numbers, bowl portions), Remove from family.
- M3 You / Alex (417:671): sharing toggles, "Share meals and goals" on, "Share lab details" off by default; your allergies, foods to avoid "Not answered". Jordan and Ray use this template; adults control their own sharing.
- M4 Invite sent (417:809): Sam row "invited, not joined yet" with Resend, toast "Invite sent to Sam · Undo".

## View switcher (8 Dec)
"Your view" replaced on all 18 Home screens by option B: auto-layout row "View switcher" (x 20, y 150, 44 tall) = 22 px avatar of the person in view + "[Name]’s view" 15 px SemiBold ink + chevron, centred on one line, aligned with the month row. Maya’s view (H3) and Jordan’s view (H4) show their own avatar. Variations section deleted.

## Orange / Home regrouped (8 Dec)
Same layout as "Orange / Onboarding / B. Questions": numbered sub-sections in one row (80 px apart, frames 40 apart, 80 padding, white). 1 Home (8), 2 Pick a day (3), 3 Whose view (3), 4 Dinner check-in (1), 5 Urgent alert (2), 6 Notifications (3), 7 Profile menu (2), 8 Health connect (4), 9 Joyful Bites (5), 10 Family (4). Frame x positions noted earlier in this file are now relative to these sub-sections.

- 8 Dec: H1 no device linked, status card: the "+" in the Avg steps / Avg sleep rings was a text glyph sitting low in its line box. Replaced with 14 px vector plus icons (stroke 2.25, round caps) centred on the ring centre (239,42 and 307,42). Screenshot 307.

- 8 Dec: J1 mood tiles now carry a cut-out PNG on the right (66 px, 6 px from the edge). Tiles 169x84, labels wrap at 78 px; rows 12 apart. Popular row moved down 84; J1 is now 890 tall and the Glow was stretched to match. Screenshot 308.

- 8 Dec: J1 spacing pass. 32 px between sections (search > By mood, tiles > Popular), 12 px from a section title to its content, 12 px tile gaps, 10 px photo > label. Tile photo 58 px, 16 px from the right edge to match the 16 px label inset, vertically centred. Screenshot 309.

- 8 Dec: J1 fits one 844 screen (no vertical scroll): tiles 169x72 with 54 px photos, Popular photos 128x112 so the third is cut by the edge (sideways scroll hint), content ends 800, 31 px above the home indicator. "For Alex" on J1 and J2 is now an auto-layout row (22 px A avatar + name + chevron, gap 8, 44 tall) matching the Home view switcher. Screenshot 310.

- 8 Dec: J1 and J2 header: "For Alex" dropdown replaced by a family avatar row (A selected 34 px with 2.5 px white ring + soft shadow; J M R 30 px; gap 8; right edge 370). Screenshot 311.

- 8 Dec: H12 Urgent (Ray) symptom list: red dots replaced with 20 px Lucide icons in the same red (heart-pulse, wind, person-standing, hand, eye, message-square-warning). Icon at x 16, text and dividers moved to x 48. Screenshot 312.

- 8 Dec: H8 Pick a day made premium. Scrim gets a 6 px background blur; sheet top radius 32, white top hairline, soft upward shadow. Month arrows are 36 px round glass buttons. Weekdays in IBM Plex Mono Medium 12. Days are 44 px circles: checked-in = white glass circle + hairline + grey dot; today = orange gradient with orange glow; planned = 10% orange tint + orange dot; rest of this week plain; future days ink2 60%. Footer under a hairline: legend left, "You can look back 120 days." right. Home indicator moved above the sheet. Gotcha: binding a colour variable with setBoundVariableForPaint drops paint opacity; set opacity again on the node paints afterwards. Screenshot 313.

- 8 Dec: audit of Orange / Onboarding / B. Questions (27 frames). Fixed: N3 photos, N6, C1, C4 used a 24 px side margin; now 20 like every other screen (cards 350 wide, N3 grid 169 + 12 + 169). N3 photos Back and Skip y aligned (56 / 72). Skip right edge now 370 on every question (was 357 on N1-N5, 366 on N3 photos). C4 Back ring was 60% though it comes after N5; now full. N6 meal labels 12 -> 13 px; meal text and dividers realigned at x 84. D2/D3 Back x 24 -> 20; F3 Back 40 -> 44. E1 Maya avatar was green; now purple like everywhere else. F1 "None" -> "No food allergies" (same words as N5). Screenshots 314-318.
- Open (need a design call): N2 shows "Lightly active" twice (card + slider label); F1 asks Alex's allergies again after N5; F2 avoid list has no "No food allergies"; N4 photo set reuses a near-identical salmon plate for No preference and Low carb, Halal shows shrimp skewers; N4 icons: Halal and Kosher share one icon; N3 icons: Gut health glyph unclear; sheets put Done at different heights (N1b 754 vs pickers 764).

- 8 Dec: section "Orange / Onboarding / B. Questions (proposed changes)" (437:412) is a full copy of B. Questions placed to its right (x 13350) for side-by-side review. Only the copy has: N2 activity card removed, slider moved up, description under it (all three N2 frames); F1 Alex allergy grid replaced by a "Shellfish · Edit" summary card, frame 1104 -> 942; F2 allergy tiles 40 tall + full-width "No food allergies", Add Jordan at 702; N4 photos new Low carb (zucchini noodles) and Halal (lamb kofta); N4 icons Halal = moon-star, Kosher = circled K; N3 icons Gut health = sprout; Done on N1b, birthday picker and height picker all at y 754. Screenshots 319-324. When approved: delete the original section and rename the copy.

- 8 Dec: the proposed copy (now 412:2625, moved by Rohit above the original) has blue dashed "Change highlight" boxes with numbered "Change note" labels (1-7) on every changed area. Delete all nodes named "Change highlight" / "Change note" before handoff. Screenshots 325-326.

- 8 Dec: Rohit approved changes 2-7 and kept N2 as it was (activity card + slider). Applied to the original "Orange / Onboarding / B. Questions" (270:1065) by swapping in the copy frames; the copy section and all highlights are deleted. New frame ids: F1 446:412, F2 446:479, N4 photos 446:643, N4 icons 446:703, N3 icons 446:807, N1b 446:889, birthday picker 446:968. Height picker (original id kept) Done moved to y 754. Subsection 8 is now 1182 tall (F1 942), section 1342. Screenshots 327-328.

## 8 Dec: Flat direction pilot (client feedback: not the same gradient on every screen)
- Section "Orange / Flat direction pilot" 451:1778. Entry screens (A0, A1 ×6, A2 ×2, A3) keep the full gradient.
- Same screen layouts as before; only the background and surfaces change: cream base (0.965, 0.945, 0.918), white solid cards, no background blur, lighter shadows.
- Soft top gradient: peach (1, 0.835, 0.70) fading into cream over the top ~420 px.
- D2 Sign in 451:1781, D1 Create account 451:1834, H1 Home / Alex 451:1890.
- Restructured Home test removed (user: don't change the screen designs).
- Screenshot 329.
- Premium copy below the flat pilot, same layouts: 3 Login (premium) 454:434 (D2 454:435, D1 454:473), 4 Dashboard (premium) 454:507 (H1 454:508).
  - Background: cream base + two soft radial glows (peach top-left, blush top-right) fading into cream by ~520 px.
  - White surfaces: 1 px hairline (ink 6%, inside) + layered shadow (0/1/2 at 4%, 0/10/28 spread -6 at 6%).
  - Orange actions (Sign in, Create account, Start cooking, Scan, selected day): top-light gradient #E66B24 → #C24509, 1 px white inner highlight, soft orange shadow.
  - Screenshots 330, 331, 332 (flat vs premium).
- 8 Dec: user likes "D2 Sign in (premium)" 454:435. Rule: gradient glow NOT on all screens, only on screens agreed one by one; the rest are flat cream with premium cards/buttons.
- 8 Dec: user also likes "H1 Home / Alex (premium)" 454:508. Both D2 and H1 keep the glow.

## 8 Dec: Rollout of the flat + premium look (approved)
- Scope: every Orange screen after the entry flow: B. Questions 270:1065 (N, C, D, F, E), Home 292:462 (H, J, M), Plan and cook 383:423 (P). Entry sections (269:1065, 269:1066) unchanged. H13 lock screen skipped (system UI).
- Layouts untouched. Old Glow layers removed; background blur removed; translucent glass cards made solid white.
- All screens: white cards with 1 px hairline (ink 6%) + layered soft shadow; orange actions get top-light gradient + inner highlight + warm shadow; tab bar white with hairline.
- Sheets and drawers: plain solid white, soft upward shadow, no gradient. Lab report card made white.
- Glow (two radial glows fading to cream) only on agreed screens: D1, D2 (+typing), D3/D4 sheets, N6 Plan ready, all H1/H2/H3/H4/H11 Home states, H8/H9/H10 sheets and H1b drawers over Home, J1 Pick a craving, J5 Logged. Everything else flat cream.
- Loading skeletons keep their peach shimmer.
- QA screenshots 333-343.
- 8 Dec: glow added to C1 Building your plan 267:866, C4 Plan could not be made 267:1060, E1 You are invited 356:660 (user request). Screenshots 344, 345.
- 8 Dec: A3 See how it works / sample family 284:596 moved from full entry gradient to the soft glow + premium cards/button (user request). Screenshot 346.

## 8 Dec: Plan and cook completed (P11-P16) + module backgrounds
- Gap check vs brief §6.3, screen inventory, gaps table and the app recording. New frames in Orange / Plan and cook 383:423 (section widened to 16 frames):
  - P11 Planning your week (loading) 467:412: after "Make my plan"; allergy/salt checks ticked, dinner picking in progress.
  - P12 Swap unavailable (AI off) 467:508: library recipes that already fit all 4, "Try new ideas again" (brief gap #9; recording showed dev text).
  - P13 Your pick added (day adjusted) 467:642: Your pick dinner, what changed for Jordan/Ray, toast with Undo.
  - P14 Your pick: allergy found 467:783: almond chicken blocked for Maya (tree nuts), "Use it without almonds", safe alternative.
  - P15 Cook mode: dinner is ready 467:935: per-person portions, leftovers note, Later / Mark as eaten.
  - P16 Sunday, nothing planned 467:999: one empty day inside a planned week, Plan this day / Add a meal myself.
- Backgrounds: glow on Plan tab screens and sheets over them (P1, P3-P6, P10-P14, P16) and P15 (done moment). Flat cream on P2, P9 (photo heroes), P7 cook mode, P8 meal prep.
- Left out on purpose: separate Suggestions screen (Home "Suggested for you" + Swap cover it), "My meals" history (belongs to Progress / Log meal), Shopping list (Shop module).
- Screenshots 347-353.
- 8 Dec fix: content panels over hero photos (P2 384:440, P9 392:558, J3 403:1686, J4 403:1715, J5 403:1814) lost their fill in the rollout; restored solid cream so the rounded top overlaps the photo again. Screenshots 354, 355.
- 8 Dec fix: P13 dinner photo replaced (was a chickpea cut-out on white, reused from P5) with a full-bleed home-cooked chicken soup photo, design/photos/plan-chicken-soup.jpg. Screenshot 356.
- 8 Dec fix: option rows in Plan sheets (P3, P5, P12, P14) were white-on-white (or cream); now white + 1 px hairline (ink 8%), no shadow. Recipe thumbnail in P5/P14 replaced (cut-out plate) with full-bleed photo design/photos/plan-chicken-veg-soup.jpg. P14 alert card re-laid out (icon/button positions). Screenshots 357-359.
- 8 Dec audit of Plan and cook vs brief + recording (screenshot 360). Removed the ingredients button from P15 (done state). Open with user: "Stock & Shop" button name on P8, Your-pick limit state, Replace when AI is off.
- 8 Dec: Plan and cook regrouped like Orange / Home: one row of sub-sections, 1 Plan week 475:412 (P10, P11, P1, P16), 2 Swap 475:413 (P3, P4, P12), 3 Replace and your pick 475:414 (P5, P5b, P6, P13, P14), 4 Meal detail 475:415 (P2, P9), 5 Cook mode 475:416 (P7, P15), 6 Weekend meal prep 475:417 (P8). Screenshot 361.
- 8 Dec: P8 button "Stock & Shop" -> "Add to shopping list", note "14 items you don't have yet." (one name for the feature). New P5b Replace (Your pick used today) 475:429: "Your own" row off, "You already chose lunch today". Replace-when-AI-off rule in design/handoff-notes-plan.md. Screenshots 362, 363. Module complete.
- 8 Dec: Cook mode now has every step: step 1 476:434 (no Back, full-width Next step), step 2 392:423 (P7), step 3 476:495 (no timer), step 4 476:556 (no ingredients, 30:00 timer), step 5 476:617 (Finish cooking), then P15 (label now "ALL 5 STEPS DONE"). Text and amounts follow the P2 method and ingredients. Progress bars set by position; tips kept to one line. Screenshot 364.
- 8 Dec: Cook mode cut from 5 steps to 3 (user: "decrease the steps"). Step 1 476:434 (beef + onion, peppers, garlic, 10:00), step 2 476:556 (paprika, tomatoes, broth, simmer 30 min, timer shown running 18:42 + Pause), step 3 476:617 (beans for the last 5 min, Finish cooking), P15 467:935 ("ALL 3 STEPS DONE"). "Next: ..." line replaces the screen-on note. New All steps sheet 479:504 over step 2 (done / current with time left / upcoming). Deleted old P7 392:423 and old step 3 476:495. P2 method now has the same 3 steps (80 px shorter). Handoff notes updated. Screenshots 365-367.
- 8 Dec audit of Plan and cook (screenshots 368-373). Fixed a recipe logic mistake: Maya's "peppers on the side" was impossible because the peppers cook into the stew in step 1. Now "½ bowl, beef cut small" (P2, P15); step 3 tip "cut Maya's beef small before serving"; P15 leftovers line "keep 3 days in the fridge or 3 months frozen". All steps sheet subtitle "Tap a step to jump to it" (it can also go forward). Edge cases (leave cook mode, timer done, AI off on P9, offline planning) added to handoff notes, no new screens. Screenshots 374, 375.
- 8 Dec: Plan headers: removed the "December" label (12 frames); the ‹ › week arrows stay together at the right. Home keeps "December" because it opens H8 Pick a day. P10 and P11 cards: photo removed (no meal exists yet), card shortened by 152. Stew photo replaced everywhere (28 nodes on pages 02 and 03) with a premium Magnific photo (dark bowl, steam, linen, stone); P8 Turkey chili has its own photo. Screenshots 376-380.
- 8 Dec: Shop module built, section "Orange / Shop" 487:412 (below Plan and cook), flat cream, sub-sections in one row: 1 Shopping list 487:413 (S1 Shopping list 487:418, S2 Empty list 488:412), 2 Item 487:414 (S3 Item sheet 488:554, S4 Add an item sheet 488:762), 3 In the store 487:415 (S5 Shopping in cart 489:423, S6 Shopping done sheet 489:575), 4 Send 487:416 (S7 Send your list 489:817), 5 Pantry 487:417 (S8 Pantry 489:1008). Notes in design/handoff-notes-shop.md. Screenshots 381, 384.
- 9 Dec: Shop made premium (user: "very basic"). Product photo tiles on every row (33 AI product shots, light grey, zoomed crop), hero summary card (meal photo stack, big $47 / "5 of 13", three stats with "9 at home ›", progress bar in store), round "Add an item" field, orange filled check with white tick, soft glow on tab screens (S1, S2, S5 and the sheets over them). S3 photo beside title, S4 rows with milk photos, S6 celebratory savings card + item stack, S7 icon circles, S8 rows with photos. Sheet frames re-created: S3 497:412, S4 497:585, S7 497:758, S6 497:931. Screenshots 385, 386.
- 9 Dec: Shop product photos re-cut (user: "some image are not fix"): each product detected and centred at ~72% of the tile on one grey (240,239,237), plain FILL (no zoom); carrots, butter, cooked rice, milk and bananas regenerated as single shots. Screenshot 387.
- 9 Dec: S1 tried as "premium v2" (orange gradient hero with spend split, safety card, 2-column product photo cards, screenshots 388, 389). User rejected it: orange card and product cards "not premium", UX problem, screen too long (2524 px). Rebuilt S1 487:418 as a checklist (1706 px): white Summary card ($47 estimated at Kroger, $1.50 saved with deals, shield line "No tree nuts for Maya, low salt for Ray", one button "Send your list" that opens S7; header Share icon removed so the action is not repeated), "Add an item" field, one white card per aisle with 64 px rows (check circle left, 44 px photo, name + amount · meal, price right; deal price orange with old price struck), aisle header with "N items · $subtotal". S5 rebuilt as 507:587 (5 of 13, orange progress bar, Produce ticked, "All in cart", button "Done shopping"); S6 background in the done state; S3, S4, S7 backgrounds swapped to the new S1. Section heights recomputed. Screenshots 390, 391.
- 9 Dec: S1 list rows: empty check circles removed (user disliked them). The whole row is the tap target; photo moves to the left edge. In the cart the photo dims, an orange tick badge sits on its top-right corner and the name is struck through (S5, S6 and the sheet backgrounds). Screenshots 392, 393.
- 9 Dec: user asked "how can I select the items" (row tap alone had no visible cue). Added a check button on the right of every row (30 px, soft peach fill, faint orange tick; in the cart: orange fill, white tick). Price sits left of it. Photo tick badge removed. Screenshots 394, 395.
- 9 Dec: check button fixed (user: can't see check vs uncheck; make it small). 24 px. Empty = cream fill + light hairline ring, no tick. In cart = solid orange + white tick. Tap area stays 44 px in build. Screenshot 396.
- 9 Dec: check moved to the left of each row and made 20 px (user request). Order: check, photo, name + note, price at the right edge. Screenshot 397.
- 9 Dec: Shop UX audit of S1-S8 (screenshots 398, 399). Fixed: (1) Pantry S8 had no way in: "Already at home · 13 items in your pantry, left off this list ›" row at the end of S1 and S5 (S1 now 1808 tall). (2) S4: "Add" on the unsafe almond milk is greyed, not orange. (3) S3 and S6: removed the ✕, "Done" is the one close (no repeated action). (4) S2: removed the eyebrow "NOTHING TO BUY YET" (repeated the title). Kept: checked items stay in aisle order (in-store walking order).
- 9 Dec: P2 Meal detail 384:434 shortened 2560 -> 1690 (user: too long, not premium). "Why this meal" and "Compared with your usual stew" merged into one card with three stat tiles (½ salt, +6 g fiber, 1 tbsp oil) and the lab-report source line. Portions kept. Ingredients: horizontal scroll of 9 photo tiles (name + amount, "at home" on pantry items) with "6 on your shopping list" beside the title. Method removed (cook mode shows the steps). Prep ahead, Pair with and Family twist in one "Good to know" card. Storage removed (P15 has it). Hero 360 -> 320. Screenshot 400.
- 9 Dec: P2 ingredient tiles made white (user request). New white-background copies of the 9 photos in design/photos/shop-white/ (grey background lifted to white, shadows kept); tiles use the white card hairline + soft shadow. Hashes: beef e47df31e, pepper e7844785, onions 791b959e, tomatoes 56bd44c7, beans e06a766c, broth 0f93cda5, garlic 415781ca, paprika 7586343f, olive oil 4a47041a. Shop keeps the grey tiles. Screenshot 401.
- 9 Dec: P2 bottom bar: white strip + top divider replaced with a cream fade (transparent -> cream), bar 140 tall, button floats. No other screen on the page has the white divided bar. Screenshot 402.
- 9 Dec: toasts moved to the top (user: "Dinner swapped" toast looked bad next to the Ask button). All 5 toasts (H1 suggestion added, J5 logged, M4 invite sent, P4 swapped, P13 your pick added) now full width 350 at y 58, just under the status bar, Undo right-aligned. Screenshot 403.
- 9 Dec: removed the monospace uppercase labels app-wide (user: "a sign of Claude"). 219 IBM Plex Mono texts converted to Familjen Grotesk Regular, sentence case, no letter-spacing, min 12 px; double-space separators became " · "; names, days, months, AM/PM, LDL, mg/dL kept; units lowercase (ft, in, lb); dates in US order ("Nov 12"); "Ray's lab report · Nov 12". Design-system documentation on pages 02 and 05 (hex codes, type specs) kept in mono. Screenshot 404.
- 9 Dec: "·" separators removed app-wide (user: no dots). 284 texts rewritten as plain English, each by hand: "Lunch at 12:30 PM", "Dinner on Tue, Dec 8 at 7:00 PM", "45 min, serves 4, easy", "1 lb for stew", "5 items, $12.47", "Mon and Wed", "13 items for 4, Dec 7 – 13", "Time left". Password dots kept. Cook mode "For this step" rows (P7 steps 1-3 and the all-steps sheet) got 32 px grey ingredient photos inside the existing 44 px rows (no layout shift). Screenshot 405.
- 9 Dec: photo audit (user: add images where UX needs them, check yourself). Added: J2 Joyful Bites picks, 48 px photos for Pho / Chicken pho / Vegetable pho (new Magnific photos design/photos/pho-*.jpg; sublines shortened to "A small bowl fits your lunch", "Fits your lunch as is", "Vegetarian. Fits any meal today"); H9 Dinner check-in, 56 px stew photo beside the title; P15 Dinner is ready, 350x160 plated stew photo above Portions ("Serve it like this"). Left as is: P14 (user-typed meal, no photo exists), H5 notifications (type icons, consistent list), steps lists, allergy chips.
- 9 Dec: icons thinned (user: icons look bold). Stroke = 1.5 at 24 px, scaled by size, min 1.25 (was 2 to 2.8). 1,849 vectors on pages 02, 03, 05. Check ticks inside orange circles kept bold. Screenshot 406.
- 9 Dec: UX-writing pass (user: remove generic copy and AI slop). 101 texts on all pages: taglines ("Healthy eating, made personal." -> "Meals that fit your whole family."; "Satisfy it, don't fight it." -> "See how it fits your day."), vague health filler made specific ("helps Maya build strong bones" -> "covers Maya's calcium for today"; "help your meal settle" -> "helps keep your blood sugar steady"; "slow carbs that last" -> "oats keep you full till lunch"), jargon (Daily nudges -> Meal reminders, Weekly brief -> Weekly summary, Health connect -> Health data, "New ideas are off" -> "We can't suggest new meals right now"), cute labels (A healthier twist -> Try this instead, Family twist -> For Maya, Good to know -> Tips), loading lines say what is checked ("Checking chicken soup for all 4 of you…"). Screenshot 407.
- 9 Dec: screens page made paste-safe (user copies screens into a personal Figma file; dividers turned dark and the search clear button turned into a black dot). Cause: fills/strokes bound to colour variables (ink at 8-12% paint opacity) that do not travel to another account. Detached every colour variable on page 03 (5,098 fills, 1,674 strokes, 6,663 nodes) and 727 text styles, keeping the exact values. Variables and styles still live on page 05 Style guide for developers.

- 9 Dec: icon strokes made uniform. Every stroked vector, line or boolean inside an icon frame up to 32 px set to 1.5 px on all pages (1,278 changed: were 1.25, 1.38, 2, 2.5, 3 and more). User: "stroke is not same for icons some bold or some less". QA screenshots 408 P1, 409 H1, 410 P7.

- 9 Dec: segmented controls had a white thumb on a white track, so the choice was invisible. Selected segment now soft orange tint (OR 12%) with orange SemiBold text, others muted Regular; track gets an 6% ink hairline. Fixed on N1 sex at birth (270:1086, 446:912, 446:991; segments 98/98/146 so "Prefer not to say" has room), N2 units (270:1204, 270:1261, 270:1336) and F1/F2 weekly spend (446:457, 446:542). QA 411-413.

- 9 Dec: toasts removed (user: "we use this in a web"). Confirmations now sit on the changed item with Undo in place: H1 396:496, P4 385:608, P13 467:642 (Swap action becomes Undo with an undo arrow), J5 403:1808 (Logged row, screen +36), M4 417:809. E1 and H5 body text unwrapped (no forced breaks). H1 no-dinner 369:412: Tonight card rebuilt as a clone of the planned card (photo header, avatars "For all 4", Plan tonight button); new photo design/photos/empty-plate.jpg (Magnific). QA 414-427.

- 9 Dec: pre-send audit. 0 toasts, 0 dot separators, 0 variable-bound paints. Fixed the last 4 uppercase tracked labels: "Tonight’s dinner" on A1 Welcome 1 (130:329, 160:47, 268:1114) and "Whose view" on H10 (379:1035).

- 9 Dec: Shop grown from 8 to 15 screens after a brief + recording check. New: S1b prices off (544:470), S4b unsafe item dialog (544:641), S5b items left dialog (544:840), S7b Instacart off (544:1026), S8b Add to pantry sheet (544:1233, new pencil/receipt/camera icons at 1.5), S8c swipe Used it (544:1365), S9 Use what you have (544:428, photos rice.jpg, home-porridge.jpg, home-quinoa-veg-bowl.jpg). Edits: S1 budget line, S5 pinned Done shopping bar (screen 1888), S6 estimate copy, S8 Use what you have row + Add to your pantry button. Groups re-laid out. QA 429-439.

- 9 Dec: S4b dialog fixed: body "Maya is allergic to tree nuts. If you add it, we’ll mark it on the list as not for her." (no orphan, no promise the list cannot keep); dialog moved below the sheet title so "Add an item" is not cut. QA 433.

- 9 Dec: S9 made a single screen (844, no scroll): ideas are compact rows (100px photo left, name, what it uses, meal + time, Add to plan). User asked why it scrolled. QA 438.

- 9 Dec: S9 back to large photo cards (user preferred them); scrolls, 1164 tall. QA 438.

- 9 Dec: S8b copy: subtitle "We leave these off your next shopping list.", option "Type an item". QA 436.

- 9 Dec: S8d Type an item sheet (551:412, parsley photo shop/parsley.jpg) and S8e Check what we found (551:565, receipt confirm, flagged broth row with Fix, pinned Add button). Pantry group re-laid out: S8, S8b, S8d, S8e, S8c, S9. Shop is 17 screens. QA 440-441.

- 9 Dec: S9 cards shorter (photo 118, tighter text), screen 1041. QA 438.

- 10 Dec: S1 summary rebuilt twice (user disliked the stacked-lines card, then asked for award-level): hero $47 + right savings + budget range meter + corner glow (507:424), copied to S3/S4/S4b/S7/S7b and adapted for S1b. S2 empty card: cut-out still life design/photos/empty-list-stilllife.png (made from shop/*.jpg with PIL), title "Nothing to buy yet". QA 442-449.

- 10 Dec: summary cards removed from all Shop list screens (user: "i dont like cards its AI slops"). Header info (plain text + allergy line) under the subtitle; "Pinned / Send" bar above the tab bar on S1, S1b, S3, S4, S4b, S7, S7b; in-store screens keep only the allergy line + their Done shopping bar. Bars lifted 26 above the tab bar so the Scan button clears them. QA 450-453.

- 10 Dec: Shop header trimmed to title + subtitle + allergy line (user: header text "not look good"); budget/savings moved into the pinned bar subline. Screens 55px shorter. QA 450, 452.

- 10 Dec: Shop premium pass. All 204 product photos in the Shop section (lists, sheets, pantry, found list) swapped from grey-boxed photos to transparent cut-outs (design/photos/shop-cutout/*.png, made from shop/*.jpg with an edge flood fill; butter and cooked rice clipped to a soft ellipse). No grey base fill. Provenance added: Bananas row "6 for snacks, added by Jordan" (brief §6.4: items come from plan, scans or a family member). QA 454-456.

- 10 Dec: S1 premium pass. List rows 64 -> 76 high, cut-outs 44 -> 56 with no box, text column moved to x 112, prices centred, section titles 20. Applied to S1, S1b, S5 (screens +156, now 1897) and behind the sheets on S3, S4, S4b, S7, S7b, S5b (fixed 844). Bananas cut-out cleaned; "2 cans, no salt, for stew and soup" -> "2 no-salt cans, stew and soup" so it clears the price. QA 457-459.

### Onboarding entry after client comments (10 Dec)
- Removed the splash (A0), all 6 welcome slides (A1 flat + cards) and the dark cinematic Get started. They are moved, not deleted, into section "Archive / removed after client review 10 Dec" (571:2075) on page 03.
- The bright photo Get started (268:933) is now "A1 Get started (starting screen)", the first screen of the app.
- The glass box around the buttons is removed (Anusha). The buttons sit on the image: orange Get started and a glass Sign in, both 358 x 56. The Privacy and Terms line comes from the old chosen screen.
- The sample family is now "A2 See how it works / sample family" (284:596).
- Open: the sample family has no entry point now, because "See how it works" was on the removed slides.

### Home v2 for client review (10 Dec)
- Section "Orange / Home v2 (for client review)" (577:2121), frame "H1 Home / Alex (v2)" (577:2122), 390 x 1788 scroll. Screenshot: design/screenshots/461-H1-home-v2-hub.png.
- New system on this screen only: Inter (Light 52 score, Semi Bold 20 to 22 titles, Regular 12 to 15 body), a pastel peach-to-lilac background with soft glows, white glass cards (60% fill, 24 blur), and pastel people (Alex peach, Jordan sky, Maya lilac, Ray mint) with dark initials.
- Order: greeting with a view switcher, notifications and Ask; date control (Today, arrows, calendar); Tonight photo hero with a glass panel; Today's score 72/100 with protein, fiber and veg bars; 6 module tiles (Meal plan, Shop, Scan, Health data, Progress, Joyful Bites); Your table today as a sideways carousel; Up next rows with photos and a + to add; glass tab bar with new outline icons, active tab tinted.
- New content to confirm: what the score measures, "6 more than Monday", fiber 21 of 38 g, and the tile status lines.
- Open: the tiles repeat Plan, Scan, Progress and Shop from the tab bar.

### Onboarding questions, account, family after client comments (10 Dec)
- N1b background sheet: description removed. N2 activity icon: footprints (1.5 px) on Your body, height picker, typing weight.
- "Your answers stay on this phone until you create an account." removed from all 13 onboarding screens.
- N3 and N4: icons versions kept (photo versions archived), colourful duotone icons; N4 has an "Add your own" tile (573:2085).
- C1 Building your plan: allergy row removed, content centred. C4 Plan taking longer and N6 Your plan is ready archived.
- D2 Sign in: brand Smiling ü icon, subtitle removed on 3 screens, Apple and Google first. New states: wrong password (575:2075), signing in (575:2123).
- F1 to F3 moved to new section "Profile / Family" (573:2094); new invite-by-email sheet (575:2173). New H7 Lab reports (575:2331) in "8 Health connect".

### Home rounds 2 to 4 (10 Dec)
- Round 2 (583:2134): concepts A The plate, B Your day, C Cinematic. Module links that repeated the tab bar removed. Superseded.
- Round 3 premium (591:2173): the 3 concepts rebuilt with one top-down photo set, morning and evening versions, orange-only soft gradients. Rejected by Rohit: it kept the old dashboard's structure and added an invented tick dial. Kept for reference only.
- Round 4 (602:2232), approved direction: one-screen hub built from the client's green hub reference. Evening 602:2233, morning 603:413. Inter. Header (avatar, "Hi, Alex", date, calendar button); hero card 342 x 236 with a food-burst photo (design/photos/gen-stew-splash-hero.png, gen-oatmeal-splash-hero.png), score ring 72/100 "Day on plan" (morning 84/100 "Yesterday on plan") and a glass row with the next meal and Start cooking; day dots (swipe the hero for other days); value row Protein, Fiber, Steps, Sleep; 2 x 3 tiles Meal plan, Shop, Scan, Health data, Progress, Joyful Bites; small glass bar Home, Ask, Me. Screenshots 480, 481.
- SF Pro is blocked in Figma until the Apple font licence is accepted; Inter is used in its place.
- Figma AI images made on 10 Dec: stew bowl, produce splash (lilac, then orange), oatmeal, yogurt, ice cream, vegetables, stew pot, morning oatmeal, stew splash hero, oatmeal splash hero. All saved in design/photos/gen-*.png. Contract 9.4 / 6.6: disclose these as AI-generated assets.

### Dashboard, 5 variations for Gowtham (10 Dec)
Section 606:2253 on page 03. V1 Hub 606:2254 (green hub ref), V2 Big score 606:2358 (blue score ref), V3 Macros and meals 606:2455 (Lifesum ref), V4 Food photo with glass 606:2588 (food analyzer ref), V5 Carousel 606:2675 (pastel font ref). Shared header, Home/Ask/Me glass bar, 6 modules on every screen, no repeats. QA fixes: V2 dish name clear of the button, V4 photo moved below the header with a fade, V5 peek card shows no cut text, module names written in full. Notes: design/dashboard-5-variations.md. Screenshots 490-494.

### Dashboard, 5 original concepts (10 Dec)
Section 608:2308 on page 03: O1 Family table 608:2309, O2 Day timeline 608:2419, O3 Module stack 608:2517, O4 The plate 608:2618, O5 Meal stories 608:2722. Rohit's own ideas that meet the client's needs; the reference-based set 606:2253 is the backup. QA fixes: O1 spacing under Maya's seat and a "Day on plan" label, O2 and O4 dish names clear of the button. Notes: design/dashboard-5-original-concepts.md. Screenshots 495-499.

### Home, 3 variations from the brief (11 Dec)
- Section 617:2231 "Orange / Home, 3 variations from brief + all comments (11 Dec)": V1 Calm cards 617:2232, V2 Swipe and arc 619:2231, V3 Full photo 621:2231.
- Uses existing photos only (no new AI images this round): stew splash, stew pot, stew top-down, oatmeal splash, oatmeal, vegetables, yogurt, produce splash. The splash and top-down images were AI-generated earlier and are listed above.
- Superseded: 608:2308 (5 original concepts), 606:2253 (5 reference variations), 602:2232 (round 4 hub).
- 11 Dec AI images (Figma AI, gpt-image): tile photos for Home: ice cream cone, smartwatch, lab report clipboard (design/photos/gen-tile-*.png). Disclose to the client with the other AI assets.

### AI assets 11 Dec (V4 icons)
- 3D frosted orange glass icons: Joyful Bites, Health Connect, Lab report (Figma AI, gpt-image-2.5-flare). Files: design/photos/gen-icon3d-*.png. Parked in section 617:2231 as "Asset / 3D icon ...".
- 11 Dec: 6 more 3D icons (orange ceramic set, white glass set), Figma AI. Files design/photos/gen-icon3d-ceramic-*.png and gen-icon3d-whiteglass-*.png. Board "V4 icon options" (647:418) under V4.
- 11 Dec: 3 colourful 3D icons on white for V5 (Figma AI). Files design/photos/gen-icon3d-colour-*.png.

### AI images, Ask icons (11 Dec)
- 3 Figma AI images for the Ask tile: colourful 3D speech bubble (design/photos/gen-icon3d-colour-ask.png, node 656:437), orange glass (gen-icon3d-glass-ask.png, 656:438), orange ceramic photo (gen-icon3d-ceramic-ask.png, 656:439). Disclose to client as AI-generated.

### AI images, Progress icons (11 Dec)
- 3 Figma AI images for the Progress tile: colourful 3D chart (design/photos/gen-icon3d-colour-progress.png, node 662:412), orange glass (gen-icon3d-glass-progress.png, 662:413), orange ceramic (gen-icon3d-ceramic-progress.png, 662:414). Disclose to client as AI-generated.
- gen-icon3d-colour-lab-v2.png, gen-icon3d-colour-progress-v2.png (11 Dec, Figma AI) - V5 Lab report and Progress tiles. Disclose to client.
