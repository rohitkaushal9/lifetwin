LifeTwin
Product & UX Brief
Healthy eating, made personal.
[Heading1] At a glance: what we are
--TABLE--
LifeTwin is a family nutrition and health companion: personalised meal plans, grocery lists and health insights for every person in a household.We need help making a feature-rich product feel a clear Home hierarchy, a consistent navigation model, shorter onboarding that shows value sooner, progressive profile forms, and designed empty, loading and error states.Our suggestions are based on each person's uploaded lab test results: once a lab report is uploaded and its values confirmed, meal plans, swaps, portions, Ask answers and weekly briefs are tailored to those results, alongside goals, allergies and conditions.
--END--
[Heading1] 1. What LifeTwin is
LifeTwin builds personalised meal plans, grocery lists and health insights for every person in a household, each with their own goals, allergies, conditions and tastes, in one place. Suggestions are grounded in each person's uploaded lab tests, so what we recommend reflects their actual results, not generic advice.
[Heading2] The problem we solve
Healthy eating is fragmented. Meal planning, grocery shopping, food labels, lab results, wearables and doctor advice all live in separate tools. None of them understand a family where one person is allergic to nuts, another has high blood pressure, and a child shouldn't see calorie counts.
[Heading2] Our answer: one loop for everyday health
Plan  →  Shop  →  Cook / Eat  →  Track  →  Learn  →  Adjust
[Heading2] Brand tone
[ListParagraph] Calm, warm, non-judgmental.
[ListParagraph] Mantra for treats and cravings: "Satisfy it, don't fight it."
[ListParagraph] We are not a diet or calorie-counting app. Goals are phrased as "Weight balance: sustainable, not a diet."
[Heading1] 2. Users & roles
--TABLE--
Persona | Description | Design implication
Household admin (primary user) | Usually the parent who plans meals, shops and manages everyone's profiles | Needs speed. Tonight's dinner and the shopping list should be 1 tap away
Adult family member | Joins by email invite, manages their own profile, chooses what to share | Privacy controls must be clear and granular
Child / dependent | Profile managed by an adult | Never show calorie numbers to children. Kid-safe language
Person with a health condition | Diabetes, hypertension, kidney, etc. | Condition-aware guidance, lab upload, clinician-share
Health-curious / fitness user | Uses Apple Health or WHOOP | Wants activity and recovery tied to food
--END--
Roles in the data model: admin, adult, child, dependent.
[Heading1] 3. Platforms & modes
[ListParagraph] Mobile app (iOS first, Android supported): the primary product.
[ListParagraph] Responsive / desktop layout: phone → tablet (≥768 px) → desktop (≥1100 px). Desktop uses a dark left sidebar + top bar instead of the bottom tab bar.
[ListParagraph] Marketing website: hero, problem, "one loop", features, four moments, lab-report story, trust, final CTA.
[ListParagraph] Two run modes:
[ListParagraph] Demo mode: no account, data on device, sample "Carter family" with 8 weeks of data ("See how it works" on the Welcome screen).
[ListParagraph] Cloud mode: real sign-up, synced database, AI personalisation, invites.
[Heading1] 4. Core value propositions
What the product must make obvious:
[ListParagraph] Meals made for each of you: one weekly plan that respects everyone's goals, allergies and tastes.
[ListParagraph] See what's really working: sleep, activity and food from phone/watch in one calm view.
[ListParagraph] Move well, refuel right: meals matched to workouts, recovery and sleep.
[ListParagraph] One lab report in, personal action everywhere: upload a lab PDF, confirm values, and the plan updates.
[ListParagraph] Trust is built in: allergy checks everywhere, no diagnosis, advice cited to authoritative sources.
[Heading1] 5. Information architecture
[Heading2] Primary navigation (mobile)
[ListParagraph] Home · Plan · [Scan, raised centre button] · Progress · Shop
[ListParagraph] Ask LifeTwin ✦ button (bottom-right, above the bar) on every tab.
[ListParagraph] Family is a route but is reached from Home's family switcher, not the bar.
[Heading2] Desktop sidebar
Dashboard · My Family · Meal Planner · Recipes · Food Scanner · Shopping List · Health Insights · Ask LifeTwin · Settings, with the signed-in user at the bottom.
[Heading2] Screen inventory
--TABLE--
Group | Screens
Entry & auth | Welcome (video hero carousel), Onboarding questionnaire, Sign up / Sign in, Auth callback (email confirm), Invite (join household)
Setup | Quick setup (who's at the table), Food style (cuisines, avoid list, weekly spend), Health context (what data to connect)
Home | Home dashboard, Notifications
Plan & cook | Plan (week), Meal detail / recipe, Cook mode, Meal prep (weekend), Suggestions, Shopping list
Food intelligence | Scan (product / fridge / restaurant menu), Scan result, Dine (menu match), Joyful Bites (cravings), Log meal
Ask & insights | Ask LifeTwin, Progress, Trends, Weekly assessment, Health Copilot (weekly brief), Experiments, Health Memory
People & health data | Family, Member (health twin), Profile (edit), Profile summary, Connect devices / Health connect, Lab report upload & confirm
Safety & trust | Urgent (call 911 screen), Sources (where our advice comes from), Privacy & data
Account | Settings (notifications, account)
--END--
[Heading1] 6. Key user journeys
[Heading2] 6.1 First-time onboarding (pre-sign-up, 9 questions)
Answers are stored on the device until an account exists, then folded into the user's profile. Every question is skippable. A skipped allergy question must never be treated as "no allergies".
--TABLE--
# | Question | Input type
1 | First, what should we call you? | Text
2 | What matters most? | Multi-select goal cards: More energy, Weight balance, Heart health, Steady blood sugar, Gut health, Better sleep, More protein, Fewer sugary drinks
3 | When's your birthday? | Date
4 | What was your sex at birth? | Female / Male / Prefer not to say
5 | Your height and weight | Numeric (US units on screen, stored metric)
6 | How active is a typical day? | Mostly sitting / Lightly active / Active / Very active
7 | Your background | Multi-select ethnicity (incl. Prefer not to say)
8 | Any way you like to eat? | No preference, Vegetarian, Pescatarian, Vegan, Mediterranean, Low carb, Halal, Kosher
9 | Any food allergies? | Peanuts, Tree nuts, Shellfish, Fish, Dairy, Gluten, Eggs, Soy, Sesame, or "No food allergies"
--END--
Then: "Your plan is ready" screen → Create account (email/password, Apple, Google; consent required) → Quick setup: add family members (or email-invite them), foods you love, foods to avoid per person.
Heading style: accent words in green (e.g. "What was your sex at birth?").
[Heading2] 6.2 Daily loop (Home)
[ListParagraph] Greeting + family avatars (switch whose view you're in), notification bell, profile.
[ListParagraph] Week strip: 7 days, today highlighted, planned days marked; pick any day, back up to 120 days.
[ListParagraph] Status card: week/day score broken into Food / Activity / Sleep pillars.
[ListParagraph] Day card: the person's plan for that day and check-in (no kcal for children).
[ListParagraph] Up next: up to 3 items (planned meals or "Suggested for you" ideas with an Add button).
[ListParagraph] Family cards: one per person with today's metrics.
[ListParagraph] Quick actions: Scan · Joyful Bites · Connect/Devices (dot if nothing is connected) · Progress.
[ListParagraph] Also: Shopping summary, "This week" plan summary, Profile / My health profile / Edit details / Notifications / Privacy / Settings.
[Heading2] 6.3 Weekly meal planning
[ListParagraph] Plan tab shows the week (up to 4 meals/day: breakfast, lunch, dinner, snack).
[ListParagraph] Each meal can be Swapped (AI alternatives, with Undo), Replaced (search dishes or free text; "Your pick": at most one custom meal per day, the rest of the day rebalances around it), or marked Eaten.
[ListParagraph] Each meal shows a reason ("why this meal") and per-person portion notes.
[ListParagraph] Meal detail → recipe card vs "your usual", portion / prep / pair-with, full method, family twist, storage → Cook mode (step-by-step).
[ListParagraph] Weekend meal prep groups lunches/dinners → "Stock & Shop".
[ListParagraph] Plan generation shows loading states ("Writing the recipe…", "Replacing…").
[Heading2] 6.4 Shopping
Need − have (pantry) = buy. The list is grouped by category, with quantities, estimated prices, "use note", check-off and bought state. Items come from the plan, from scans, or are added manually. Send to Instacart or the share sheet; Kroger store prices and deals; savings tracking. The pantry is fed by fridge photo scans.
[Heading2] 6.5 Scan (centre button, 3 modes)
--TABLE--
Mode | What the user does | Output
Product | Point at barcode (fallbacks: type barcode, search by name, label photo) | Quality score + per-family-member fit score, allergen warnings, better alternatives, front-of-pack Low/Med/High badges
Fridge | Photo of fridge/pantry | List of what you have; adds to pantry; meal ideas
Restaurant | Photo of menu, table QR, type dishes, or enter restaurant website | Best picks for each diner, "show requests to your server", log the meal
--END--
Needs: camera-permission states ("Allow camera" / "Open Settings"), scan-again, and manual-entry fallbacks.
[Heading2] 6.6 Joyful Bites (cravings)
Tagline: "Satisfy it, don't fight it." The user types or picks a mood (Something sweet / salty / Crunchy / Creamy / Something warm / Chocolate) or a popular dish (Pizza, Ice cream, Burger, Biryani, Tacos…). The app shows how it fits the person's day, a healthier-twist option, nutrition (Calories, Protein, Sat. fat…), where to get it (home vs eating out), and lets them log it. Works for every cuisine.
[Heading2] 6.7 Ask LifeTwin
Conversational Q&A, with voice input on supported builds. Entry points: floating ✦ button (opens a sheet with suggested questions + full-screen option) and the sidebar on desktop.
The order of an answer matters:
[ListParagraph] Allergy caution (always first)
[ListParagraph] Portion
[ListParagraph] Best time
[ListParagraph] Pair with
[ListParagraph] What to do after
[ListParagraph] Evidence grade + "Based on" source chips
[ListParagraph] Feedback buttons: Helpful / Not for us
[Heading2] 6.8 Progress & health
[ListParagraph] Progress: baseline (first 14 days), alerts, "To do" checklist, 30/60-day plan, "Log a reading".
[ListParagraph] Log: veg servings, weight, resting HR, BP (top/bottom), glucose.
[ListParagraph] Weekly assessment and Health Copilot: AI weekly brief ("This week: …") of what worked and one change to try.
[ListParagraph] Experiments: small personal tests ("Start this experiment / Not now"), daily check-in, Working ✓ / Adjust ↻ result.
[ListParagraph] Health Memory: timeline of moments ("Your story starts here" → Add a moment).
[ListParagraph] Trends: "Not enough check-ins yet" state until ~14 days of data.
[Heading2] 6.9 Labs, devices, sharing
[ListParagraph] Lab report: upload PDF/photo per person → AI reads values → user must confirm values before they're saved → targets and guidance update.
[ListParagraph] How suggestions use labs: confirmed lab values drive the plan, meal swaps, portion notes, Ask answers and the weekly brief for that person.
[ListParagraph] Design implication: make that link visible. For example, a meal's "why this meal" reason or an Ask answer can say it is based on the person's latest lab results (with the report date).
[ListParagraph] Also needed: design the state where no lab report has been uploaded yet, so suggestions fall back to profile, goals and allergies, with a clear prompt to upload one.
[ListParagraph] Devices: Apple Health (iPhone, dev build), WHOOP (OAuth on WHOOP's page), Health Records (coming soon). Oura / Garmin / Epic not yet.
[ListParagraph] Sharing controls (per member): "Share meals and goals" (visible to everyone at home) and "Share lab details" (private by default). Clinician PDF export and an access log.
[Heading2] 6.10 Family management
Add a member (manually or by email invite; status invited → joined), edit the full health profile (see Section 8), switch between profiles, and manage per-person allergies and avoid lists.
[Heading2] 6.11 Account & privacy
[ListParagraph] Settings: notifications (Daily nudges, Weekly brief, Test reminders, Health alerts: always on), Privacy & data, Sources, Delete account.
[ListParagraph] Analytics is opt-out and logs screen IDs only, never health values.
[ListParagraph] Lock-screen push text never contains health values.
[Heading1] 7. Safety & trust rules (non-negotiable)
--TABLE--
Design with these, not around themThese rules shape copy, layout and flows across the whole product.
--END--
[ListParagraph] Never diagnose. Never tell users to change or stop medication or doses.
[ListParagraph] Allergy check everywhere (scan, menu, meals, Ask). Allergy caution comes first in any answer.
[ListParagraph] No calorie numbers for children.
[ListParagraph] Urgent readings → "Call 911 / your clinician" (dedicated Urgent screen). Safety alerts are computed on-device, not by AI.
[ListParagraph] Skipped ≠ "none": an unanswered allergy question is shown as unknown.
[ListParagraph] Confirm before saving AI-extracted lab values.
[ListParagraph] Cite sources: "Based on…" chips under advice; ranked source list on the Sources screen (Tier 1 US federal: USDA/HHS/FDA/NIH/CDC; Tier 2 clinical societies: AHA/ADA/KDIGO; Tier 3 research; Tier 4 product databases).
[ListParagraph] Evidence grade on answers: strong / moderate / emerging / insufficient.
[ListParagraph] Graceful degradation: when a feature's backend key is missing, the app falls back (share sheet, rule-based answers, manual entry) and says so. Each fallback needs a designed state.
[ListParagraph] Clinical review of guideline wording is pending before launch: expect copy changes.
[Heading1] 8. Data the UI collects (per family member)
Name, relationship, DOB, sex, gender, ethnicity, height, weight, waist, resting HR, activity level, pregnancy status, conditions, allergies, family history, sleep pattern, work schedule, exercise, alcohol, smoking, stress, eating pattern, dislikes, cooking confidence, who cooks, goals, targets (calories*, protein, fiber, sodium, added sugar, iron, veg servings, steps, sleep range), wearable connected, sharing toggles, medications/supplements, profile photo, role, invite status.
* Calories are null for children.
Other objects: plan meals (with recipe, ingredients, per-person notes, status planned/cooked/skipped), cart items, pantry items, meal logs, daily metrics, lab reports, scans, assessments, experiments, memories, notifications, 30/60-day health plans.
[Heading1] 10. Where we'd value design help
Known gaps and open questions from reading the current build. Please confirm priorities with the product owner.
--TABLE--
# | Area | The question / gap
1 | Information density on Home | Home carries a lot (score, day card, up next, family cards, quick actions, shopping, plan). Needs clear hierarchy and a "what's the one thing now?" answer.
2 | Navigation consistency | Bottom bar hidden on Home (icon grid instead), Family is a tab but not in the bar, desktop has a different item set (Recipes, Settings). Is this the right model?
3 | Onboarding length & value | 9 questions before sign-up. Where do we show value earlier? Is the "plan is ready" moment strong enough?
4 | Long profile forms | ~35 fields: needs a progressive, per-section editing pattern.
5 | Multi-person context | "Whose view am I in?" must always be obvious (switcher, avatars, scoped data), especially for scan results and Ask.
6 | Child experience | No calorie numbers, kid-appropriate wording. Do kids get their own view?
7 | Empty states | New household, no data, "not enough check-ins", no plan: each designed individually.
8 | Loading states for AI | Generation takes seconds; the skeleton/progress pattern needs to be consistent.
9 | Error / fallback states | When AI or integrations are off ("Anything not set turns that feature off and says so").
10 | Score communication | How to present week score, Food/Activity/Sleep pillars and trends without feeling judgmental.
11 | Trust surfaces | Citations, evidence grades, source list and Urgent screen should feel reassuring and clear, not legalistic.
12 | Desktop / tablet layouts | Currently an adaptation of mobile. Do they deserve their own patterns?
13 | Accessibility | Dynamic type, screen-reader order on dense cards, colour-only status cues.
14 | Brand polish | Welcome video hero, app icon, and illustration/photography direction (food photos come from Pexels and Wikipedia; coverage varies).
--END--
