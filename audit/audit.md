# Audit of the current LifeTwin build

Sources: `brief/LifeTwin.docx` (Product & UX Brief) and `brief/current-app-recording.mp4` (2 min 29 s screen recording, 26 Nov 2026). Frames from the recording are in `audit/frames/`.

## What the recording shows (flow)
Welcome carousel → 9 onboarding questions (name, goals, birthday, sex, height/weight, activity, background, eating style, allergies) → "Your plan is ready" (locked rows) → Create account → "Who's at your table?" + Add a person sheet → Home → Plan (empty, then Today's meals) → Shopping list → Stock & Shop inventory → Scan (Product / Fridge / Restaurant) → Health Connect (lab upload, WHOOP, Apple Watch) → Progress (Trends, Suggestions) → Joyful Bites ("Ice cream").

Not shown in the recording: Ask LifeTwin, Family / member, Meal detail, Cook mode, Notifications, Urgent, Sources, Settings, child view, desktop.

## Trust issues (break the brief's own safety rules)
| Seen | Screen | Brief rule |
|---|---|---|
| Score 72 "On track", Food 72 / Activity 70 / Sleep 70 on day one with no data or device | Home, Progress | Graceful degradation, honesty |
| "Health markers 78" while Lab results says "None yet" | Progress | Suggestions come from confirmed labs |
| "None" pre-selected under "Anything to avoid?" | Who's at your table | Skipped allergy is not "no allergies" |
| "Scored from their confirmed lab results" with no lab uploaded | Joyful Bites | Confirm lab values first |
| "Watch for asian heritage — mainly its 14 g added sugar", no source | Joyful Bites | Cite sources, evidence grade |
| Allergies asked twice with different lists (Gluten vs Wheat, Dairy/lactose vs Dairy) | Onboarding, Quick setup | One allergy model |
| Developer text: "demo mode, connect the AI service", "sign in to the cloud version" | Plan, Health Connect | Designed fallback states |

## UX problems
- Home has no single "what now": score, swipe card with page dots, tip, 6-tile grid, Ask button, gear; tab bar hidden on Home.
- One feature, several names: Stock & Shop / Shop / Shopping list; Meal Plan / Plan / This week; Health Connect / Connect devices.
- Value arrives late: 9 questions, then a "plan ready" screen with locks and no meals; sign-up asks for the name again.
- Stock & Shop: three levels of tabs, four input buttons, disabled CTA, "Your impact" 0 / 0 / –.
- Shopping list shows raw maths: "Need 0.25 item, have 0 item" (onion).
- "Whose view" unclear on Scan and Joyful Bites.
- Health Connect: lab upload has the same weight as WHOOP.
- Personalisation looks fake: background Asian → American / Tex-Mex / Southern cuisines.
- Restaurant scan: search + ZIP + camera + gallery + type-dishes on one screen.

## AI slop to remove
Green accent word in every headline; tiny uppercase eyebrows everywhere; green gradient blobs; frosted-glass cards; gradient buttons; sparkle icons; 3D clay clip-art mixed with line icons and emoji icons; pill chips; centred empty states with 3D calendar emoji; em dashes; "Howdy"; "Millennial, birthday in 212 days"; fake "LIVE 142 bpm" on Welcome; 9–10 px grey text; floating buttons covering content; blue gear button (dev overlay).

## Brief gaps
Section 9 missing (8 → 10). Goals multi-select in the brief, max 3 in the build.
