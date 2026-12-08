# Next screens plan (written 7 Dec 2026, while the client picks a colour)

Delivery date in the contract: **22 Dec 2026**. Scope: about 110 screens, including states and Play Store graphics.
Colour direction: open (A orange, B lavender, C green). The client says "allow us to decide".
Already picked: the cinematic video Get started in A orange.
Until the colour is picked, build each new module once and show its hero screen in A, B and C. Bind every colour to a variable, so the final pick is a variable swap and not a rebuild.

Note: `onboarding-checklist.md` § G still says "no glass cards, no gradients". The client's 6 Dec feedback overrides that rule for LifeTwin; glass and gradients are now allowed.

## Where we are (updated 8 Dec)
- **Built in Orange (page 03):** onboarding A0, A, B questions; Home (35 frames in 10 groups incl. Joyful Bites J1-J5 and Family M1-M4); Plan and cook P1-P16 + P5b (complete 8 Dec).
- **Still to build:** Shop (§6.4), Scan (§6.5), Ask (§6.7), Progress and health incl. lab upload/confirm and member health twin (§6.8-6.9), profile editor (~35 fields), Settings / Privacy / Sources / Delete account (§6.11, §7), error and fallback states per AI feature (§7, §10.9), desktop/tablet if in scope (§3, §10.12), Play Store graphics.
- **Misses found 8 Dec in built modules:** allergy edit sheet (M2/M3 Edit), Remove-member confirm, clinician PDF export + access log on sharing (§6.9), entry to the full health profile from M2/M3, error/fallback state for Joyful Bites when AI is off (Plan swap done as P12).

### Earlier status (7 Dec)
- **Done:**
  - **Onboarding:** opening, welcome (2 styles), Get started (photo and video), the 9 questions (N1-N5), Your plan is ready, Create account, Sign in, Reset password, Who's at your table, Add a person.
- **Done in Round 2 glass:**
  - Opening, Welcome ×2 sets, Get started ×2, What matters most, Your plan is ready.
- **Rough count:**
  - About 40 frames exist across the variants.
  - Unique screens toward the ~110 are about 25.

## Order for the next modules (with brief references)

### 1. Close onboarding (about 14 screens and states). It removes dead ends in the flow.
| # | Screen | Must show | Brief |
|---|---|---|---|
| C1 | Building your plan (loading) | Real progress lines: "Checking allergies", "Picking dinners the table will enjoy" | §6.3, §10.8 |
| C3 | Edit my answers | All 9 answers; "Not answered" where skipped; tap to change | Not in the brief: from the current-app recording; target of the N6 "Edit answers" link |
| C4 | Plan could not be made | Rule-based starter plan, and it says so | §7 |
| A3 | Demo mode ("See how it works") | Sample family with 8 weeks of data, "This is a sample family" banner, "Make it yours" | §3 |
| D4-D6 | Check your email, confirmed or expired, sign-up errors | Resend, open mail app, consent not ticked, email in use | §5, §10.9 |
| E1-E3 | Invite: you're invited, choose what to share, expired | "Share meals and goals" on; "Share lab details" off by default | §2, §6.9 |
| F3-F9 | Child added (no calories), foods you love, foods to avoid per person, weekly spend, what to connect (lab report first), no lab report yet, notifications permission | Nothing pre-selected; lock-screen text never shows health values | §6.1, §6.9, §6.11 |

### 2. Home (the hardest UX problem in the brief, §10.1-10.2, §10.5, §10.10)
- **Home:**
  - "One thing now" at the top: tonight's dinner or the next meal.
  - Then the week strip, the status card (Food, Activity, Sleep pillars, no judgmental score), Up next (max 3) and family cards.
  - Quick actions: Scan, Joyful Bites, Devices, Progress.
- **States:** first-run Home (no data), the child's view (no kcal), the "whose view am I in?" switcher, Notifications.
- **Navigation:** the bar is Home · Plan · [Scan] · Progress · Shop, with the Ask ✦ button floating on every tab.
- **Note:** the client asked for a "glossy/transparent finish for the home screens", so this is where the glass look matters most.

### 3. Plan and cook (§6.3)
- **Screens:** Plan week (4 meals a day), Meal detail with "why this meal" (based on Ray's lab from 12 Nov), Swap sheet with undo, Replace / "Your pick", Cook mode, Weekend meal prep.
- **Loading states:** "Writing the recipe…", "Replacing…".

### 4. Shop (§6.4)
- **Screens:** List grouped by category (need − have = buy), item states (checked, bought), Send to Instacart, pantry, empty list.

### 5. Scan (§6.5)
- **Screens:** Product scan → result (per-person fit, allergen warning first, better alternatives), Fridge → what you have, Restaurant menu → best picks per diner, plus the camera-permission and manual-entry fallbacks.

### 6. Joyful Bites (§6.6)
- **Screens:** Mood or dish picker → how it fits the day, a healthier twist, where to get it, Log it.
- **Tagline:** "Satisfy it, don't fight it."

### 7. Ask LifeTwin (§6.7)
- **Screens:** Sheet with suggested questions, a full-screen chat, and the answer card in the fixed order: allergy → portion → best time → pair with → after → evidence grade → "Based on" sources → Helpful / Not for us.

### 8. Progress and health (§6.8, §6.9)
- **Screens:** Progress (baseline, to do, log a reading), Weekly brief (Health Copilot), Experiments, Health Memory, Trends with "not enough check-ins".
- **Lab report flow:** upload → AI reads → confirm values (must confirm) → saved.
- **Devices:** connect devices.

### 9. Family, profile, settings, safety (§6.10, §6.11, §7)
- **Screens:** Family list, Member (health twin), Edit profile in progressive sections (~35 fields), Sharing controls, Settings, Privacy, Sources, the Urgent screen (Call 911).

### 10. Play Store graphics and handoff
- **Deliverables:** feature graphic and phone screenshots, plus the handoff notes.

## Suggested schedule to 22 Dec
| Dates | Work |
|---|---|
| 8-9 Dec | Close onboarding (1) and Home (2) in the chosen colour, or in 3 colours for the Home hero only |
| 10-12 Dec | Plan and cook, Shop |
| 13-15 Dec | Scan, Joyful Bites, Ask |
| 16-18 Dec | Progress, labs, Family, Settings, Safety |
| 19-20 Dec | Empty, loading and error states across modules |
| 21-22 Dec | Play Store graphics, QA pass, handoff |

## Questions to ask the client (once they reply on colour)
1. Which welcome style: the big headline or the card stack?
2. Do kids get their own view, or only a parent-managed profile? (§10.6)
3. Is desktop or tablet in scope, or mobile only? (The contract says mobile.)
4. Are the Home items fixed, or can we drop or merge some (shopping summary, "This week")? (§10.1)
5. Final copy for "Get started", Privacy Policy and Terms links.
