# LifeTwin: session handoff

Read this first in a new session. Last updated: 10 Dec 2026 (night). Start with "Pick up here (10 Dec, night)" at the end.

## Pick up here (11 Dec)
- Home main set is now 3 variations built from the brief + every Home comment: Figma 617:2231, notes design/home-3-variations-from-brief.md, screenshots 500-502.
- Rule from Rohit: Gowtham's green "Howdy, Gowtham" screen is his old app. It only means "Home must reach every feature". Never copy its layout or look. Follow the brief, then the comments, then use references for style.
- Rohit approved: header as is (pastel colours), every feature once (tab bar Home/Plan/Scan/Progress/Shop, Ask beside, tiles Joyful Bites/Health Connect/Lab report), Up next primary, score secondary.
- Next: Rohit picks V1, V2 or V3; then morning version, month view, child view, first-day and no-lab states. Open: family values per person.
- Rohit wants to go step by step and give input before each build.

## How to start the next session
Paste this into Claude Code:

> Continue the LifeTwin UX/UI project. Read `C:\Users\ADMIN\lifetwin\SESSION_HANDOFF.md`, `PROGRESS.md` and `design\figma.md` first, then start with the "Next steps" in the handoff.

## The project in one paragraph
LifeTwin is a US family nutrition and health app: one weekly meal plan that respects every person in a household (goals, allergies, conditions, and their confirmed lab report results), plus shopping, scanning (product, fridge, restaurant menu), cravings help (Joyful Bites), Ask LifeTwin, and progress. The client sent a product brief and a screen recording of the current app and hired Rohit to upgrade both UX and UI. Design only, no code.

## Where everything is
| What | Where |
|---|---|
| Private repo (project memory) | https://github.com/rohitkaushal9/lifetwin, local `C:\Users\ADMIN\lifetwin` |
| Figma file "Demo Life" | https://www.figma.com/design/qvH53SF8CMtOV3EklOPoGp (team "Demo", Starter plan, Antier-email Figma login) |
| Client brief | `brief/LifeTwin.docx`, text in `brief/LifeTwin-brief-text.md` |
| Current app recording | `brief/current-app-recording.mp4`, frames in `audit/frames/` |
| Audit of the current app | `audit/audit.md` |
| Client, business model, pricing, call notes | `meeting/business-pricing-and-client.md` |
| Meeting notes doc (Claude Docs) | https://claude.ai/artifact/HQ2sY45NMbre9UCAeDVESf |
| Pricing PDF sent to client | `proposal/LifeTwin_UX_UI_Proposal.pdf` (scripts in `proposal/scripts/`) |
| Figma page / node map and design decisions | `design/figma.md` |
| Screenshots of every board and screen | `design/screenshots/` |
| Food photos (full size) | `design/photos/` |
| Logo redrawn from the recording | `design/logo/lifetwin-mark.svg` |
| Trend research with sources | `research/rnd-2026-11.md` |
| Progress log | `PROGRESS.md` |

## Latest (2–4 Dec 2026)
- 4 Dec (night): Rohit received the countersigned contract and the payment. The old logo is dropped: the app is now designed around the new Smiling ü logo (logo 2). Working colour basil green until the client confirms.
- Client sent the Contractor Agreement (effective 1 Dec 2026, delivery by **22 Dec 2026**). Rohit signed it on 2 Dec and sent it on WhatsApp; an email copy to mandadapu.gowtham17@gmail.com from kaushalrohit482@gmail.com is still recommended. Waiting for the countersigned copy and the original logo. The $500 advance is parked for now (Rohit's call).
- The signed PDF is in Downloads only (`Lifetwin_Contractor_Agreement_signed_Rohit_Kaushal.pdf`). The contract is confidential: never put it in the repo.
- Contract points that affect the work: design files must live in a **Company-owned Figma workspace** (6.7); disclose AI tools and AI-generated assets (9.4, 6.6); no client confidential info in unapproved AI tools or personal cloud storage without written approval (8.4); WCAG 2.1 AA + Apple HIG + Material Design (2.2); free minor changes and post-launch support are included (2.4, 2.5); Schedule D is signed only at project end.
- Logo design is NOT in scope; the app icon = adapt the existing logo into store sizes. A new logo is a new requirement, priced separately in writing.
- Figma reconnected on 4 Dec (same Antier-email account, Demo team). No client-owned workspace visible yet; move "Demo Life" there once the client invites this account (contract 6.7).

- 4 Dec: client now asks Rohit for a new logo. Client presentation artboard 57:5 (now on page 04 Logo and colours, export design/logo/LifeTwin_Logo_Options.png; logos shown in phone context): 6 logos, each with its own reasoned colour. Next: client picks one, then refine + app icon set + apply its colour across the app (reassign any clashing person colour). Notes in design/figma.md. Quote it separately in writing first (out of contract scope). Next: client picks 1-2, then refine + app icon set.

## Deal
$2,000 fixed, UX + UI, mobile app (iPhone + Android), about 110 screens incl. states and Play Store graphics, 2 to 3 weeks. $500 advance, $1,500 at handoff, USD. Client said they are moving forward. Still to agree in writing: 2 review rounds, extras priced separately.

## Rules (do not break)
1. **No AI slop.** Rohit was hired for creativity and problem solving. Avoid the 2026 AI-default look: cream + serif (Newsreader / Fraunces) + forest green + terracotta, stacked rounded cards, bento tiles, sparkles, gradients, glass cards, 3D clip-art, pill chips, uppercase eyebrows everywhere, em dashes. Every visual decision must come from LifeTwin's own world (family seats, plates, the table, the lab report).
2. **Follow both the brief and the recording. Skip nothing. Every decision has a "why" with its source** (brief section or video issue).
3. **No client name in Figma.** Use the sample household: Alex (you), Jordan, Maya (8, tree-nut allergy), Ray (lab report 12 Nov). The client's name may appear only in the private repo.
4. **Save everything to the repo and push without asking** after each step.
5. Safety rules from the brief: never diagnose, allergy check first everywhere, no calorie numbers for children, a skipped allergy is "not answered" (never "none"), confirm lab values before saving, cite sources with an evidence grade, designed fallback states.
6. Fonts: free Google Fonts only: Familjen Grotesk (OFL), bundled in the app. IBM Plex Mono only for design-system documentation (hex codes, type specs), never in app screens.
7. Figma Starter plan limits: max 3 pages; the Figma MCP call limit was hit once. Keep calls efficient. Recommend upgrading the Demo team to Professional.
8. Pinterest / Dribbble block automation; Rohit will provide references. Keep references private in `research/references/`, never in the client Figma file.

## Status
| Step | Status |
|---|---|
| Audit of brief + recording | Done (`audit/audit.md`) |
| Step 1 UX on Figma page 01: app map (68 screens), navigation, Home structure, 7 user flows, brief + video coverage table | Done, waiting for client approval |
| Logo redrawn from video | Done; original logo requested from client |
| Step 2 visual directions on page 02: A (refined green), B (warm food-first) | Done (safe options) |
| Direction C "The Family Table": Home, Meal detail, Scan result "Who can eat this?", Cook mode, concept column | Done, but its look is close to the AI default |
| **Direction C2: original visual system, Home (node 24:5)** | Done, this is the recommended direction |
| C2 Scan result 33:5, Cook mode 34:5, Meal detail 35:5; dashed next-plate segments lightened | Done 4 Dec (screenshots 40-43) |

### Direction C2 system (recommended)
- Colour = people: Alex #1F7A45 (also brand), Jordan #2B4FB8, Maya #8E3A8C, Ray #B8731A. Neutral chrome: bg #F4F4F0, surface #FFFFFF, table #E6E3DA, ink #121412, ink2 #5C605A, line #DCDCD4. Primary buttons ink black.
- Type: Familjen Grotesk for everything in the app, including dates, quantities and lab values. No serif. No monospace and no uppercase letter-spaced labels (removed 9 Dec 2026: read as AI-made). Small labels are sentence case, Regular 12-13, muted colour, written as plain English ("Lunch at 12:30 PM", "1 lb for stew", "5 items, $12.47"). No "·" separators.
- The table seen from above: tonight's dish as an overhead photo on a round table, family seated around it with colour + status badge.
- Status by shape: filled + check = fits, half-filled = adjusted, slash = not for them.
- Plates as the progress language (week of plates, today's plate; no score until real data).
- Lab report block in mono with the values in use and "Not a diagnosis".
- Floating Liquid Glass tab bar (iOS 26).

## Next steps (start here)
UPDATE 4 Dec night: Rohit changed the order to style guide first, then components, then screens. Style guide done (page 05, board 67:5, variables + text styles). Old screens removed from page 02. NEXT: components on page 05 (buttons, fields, family seat/avatar + switcher, status badge, meal card, tonight card, plate progress, allergy banner, lab block, tab bar + Scan button + Ask button, top bar, sheet, list row, empty/loading/error).

Working order agreed 4 Dec: (1) brand from the new Smiling ü logo, (2) client sign-off on C2 + page 01, (3) screens module by module, building the design system side by side: every new part becomes a Figma component the first time a screen needs it (no separate design-system phase), (4) states, (5) Play Store + handoff.

0. Move the file to the client-owned Figma workspace once the client invites this account (Figma reconnected 4 Dec).
1. Done 4 Dec: C2 on Scan result, Cook mode, Meal detail.
2. Review the Pinterest / Dribbble references Rohit sends; confirm C2 looks like nothing else.
3. Apply the remaining R&D items: large-text Home variant, privacy lines on lab upload, a seasonal dish (cabbage dumplings) in the ideas rail.
4. Prepare A / B / C2 for the client to pick; after the pick: Step 3 design system, Step 4 screens module by module (onboarding, Home, Plan, Shop, Scan, Ask and insights, Family and health, Safety, Settings), Step 5 states, Step 6 Play Store graphics + handoff.

## Waiting on the client
- Original logo file (SVG / AI / large PNG).
- TestFlight access or screenshots of screens not in the recording (Family, Settings, Ask LifeTwin, Cook mode, Notifications).
- Approval of page 01 (UX structure).
- Keep the green brand colour or not.

- 4 Dec (later): client chose Logo 2 Smiling ü. Colour options board 61:5 (page 04 Logo and colours) (Tomato red, Basil green, Ocean teal, Cobalt blue, Sunshine gold, Charcoal and lime), export design/logo/LifeTwin_Colour_Options.png. Client will pick colour later; Rohit leans to Basil green (Alex person colour must change if confirmed). Next: refine Smiling ü + app icon set.
- 4 Dec (late): CLIENT CHOSE COBALT BLUE. Brand colour is now Cobalt #2B4FB8 (tint #BFD0FF, soft #E9EEFB); variables renamed brand/primary, brand/primary-tint, brand/primary-soft. Green #1F7A45 stays only as status "Fits" / "In range". Jordan's person colour moved from cobalt to Rose #BE185D. Alex stays Aqua #0E7490. All screens and components on pages 03 and 05 are bound to the variables (no hard-coded brand colour left).
- 4 Dec (latest): CORRECTION, client colour is OCEAN TEAL (Rohit picked cobalt by mistake). Brand #0F766E, tint #99E6DA, soft #E3F2EF (same brand/primary variables). Person colours: Alex Rose #BE185D (aqua was too close to teal), Jordan back to Cobalt #2B4FB8, Maya Plum, Ray Saffron. Status green #1F7A45 kept for Fits / In range.
- Icons: outline, one stroke weight everywhere: 1.5 px for every line icon and tick at any size (16, 20, 24 px, ticks inside circles too). Never 2 px or scaled weights (9 Dec, user saw mixed bold and thin).
- Any list where the user picks or recognises food shows a photo (meal or ingredient). Text-only only when no photo can exist (a meal the user typed).

## UX writing rules (9 Dec)
- Say the specific thing: name the person, the food, the number ("covers Maya's calcium for today"), never a slogan ("made personal", "don't fight it").
- No health filler or soft claims ("helps your meal settle", "strong bones"); only what the plan actually does.
- Plain words over feature jargon: Meal reminders, Weekly summary, Health data. No "nudges", "brief", "twist", "Good to know".
- Buttons say the result: "See my plan", "Set up my family", "Log this instead". Not "Make it yours", "Explore".
- Loading lines say what is being checked, with the item and the people.
- No "·" separators, no uppercase or monospace labels, sentence case everywhere.

## Pick up here (10 Dec, night)
Figma file qvH53SF8CMtOV3EklOPoGp, page "03 Screens, states and Play Store".

**Current direction (overrides older rules above where they differ):**
- Font Inter in Figma (SF Pro blocked until the Apple licence is accepted), lighter and smaller type.
- Orange brand; gradients only in the orange family (peach, apricot, coral, cream) and soft, never pink, lilac or blue.
- People colours are pastels: Alex peach, Jordan sky, Maya lilac, Ray mint, dark initials.
- Glass is allowed where the client asked for it (tab bar, panels over photos).
- Build the structure of the client's reference for each screen. No decorations of my own, no restyling of an old rejected layout.
- No repeated actions or photos on a screen.

**Client feedback:** every comment is in meeting/client-feedback-checklist.md with a status. Onboarding, account and family comments are done. Home round 4 is ready for the client (design/home-round4-hub.md, section 602:2232, screenshots 480-481).

**Dashboard for the client:** main set = 5 original concepts in section 608:2308 (design/dashboard-5-original-concepts.md, screenshots 495-499). Backup = 5 reference-based variations in 606:2253 (design/dashboard-5-variations.md). Rule: references show what the client needs; the design must be Rohit's own idea, never a copy.

**Next:**
1. Rohit confirms the placeholder numbers, copies the 5 original concepts (and the backup set if wanted) to his Figma file and sends them to Gowtham to pick one.
2. Design the calendar that the hub's calendar button opens (comment 33) and the score explanation.
3. After Gowtham approves the hub: redo each module in the same way (one reference per module, its own main visual, comment W2): Meal plan, Shop, Scan, Ask, Progress, Profile. Then restyle H7 Lab reports and the invite sheet, apply pastel people app-wide, recheck N3/N4 icons.
4. Waiting on answers: video or still on Get started (5a), "See how it works" link (6a), N5 allergies comment (18a), plan-failure state (Q3), what the score measures.

**Older to-dos still open (Shop, 10 Dec morning):** Greek yogurt photo swap, S1b decision, list loading state, ask about "Your impact" and tablet layouts. Shop will be redone in the new direction anyway, so re-check these then.
- Rohit re-copies changed sections into his free Figma file before sending.
