# Onboarding: full coverage checklist

Re-check 5 Dec (evening): built since: A0 opening (+ light variation), A1-J welcome (+ light), birthday popup, height wheel, weight keypad, developer annotations. Still MISSING, in priority order (first four close dead ends in the current flow): C1 building your plan (after N5 Continue), C3 Edit my answers (N6 "Edit answers"), A3 demo mode ("See how it works"), D1 create account ("Save my plan"); D1 now built (section 7, 181:3); then D2-D6, F1-F10, E1-E3, C4.

Status 5 Dec (audit vs brief): DONE in Figma page 03 section B3: all 9 questions (N1 name+birthday+sex+background, N1b background sheet, N2 height/weight+activity, N3 goals, N4 eating style, N5 allergies), skip on each, on-device line, progress ring on Back; C2 Your plan is ready (N6, one screen, allergy check line, every reason matches an answer, targets explained). A1 Welcome (A and A-B). MISSING: A3 demo mode, C1 building your plan (loading), C3 Edit my answers review list, C4 plan could not be made, D1-D6 account, E1-E3 invite, F1-F10 setup. Open: "Inside the app" screen (88:546) and section "B. The 9 questions" are no longer in the file; Mono/Small (11 px) is still used on Welcome cards (below the 13 px rule); "Based on..." source line under N6 reasons (brief §7) to confirm.

Sources: brief (B §), current-app video and audit (V), page 01 user flow 1 "First run" (P1).
Every line must map to a designed screen or state before onboarding is called done.

## A. Entry
| # | Screen / state | Must include | Source |
|---|---|---|---|
| A1 | Welcome | Hero carousel (brief asks for a video hero: we design 3 moving slides from real app moments), "Get started", "Already a member? Sign in", "See how it works" (demo mode) | B §3, §5, §10.14; V |
| A2 | Welcome fixes | No fake data: remove "LIVE 142 bpm", score 84, steps 7,840 shown before the user has any data | V audit |
| A3 | Demo mode start | Sample "Carter family" with 8 weeks of data, no account, data on device; clear "This is a sample family" banner and "Make it yours" exit | B §3 |

## B. The 9 questions (before sign-up)
Every question skippable. Answers stored on the device until an account exists (say so). Progress bar + back on each.
| # | Question (brief wording) | Input | Notes | Source |
|---|---|---|---|---|
| B1 | First, what should we call you? | Text | Name is not asked again at sign-up | B §6.1; V |
| B2 | What matters most? | Multi-select cards: More energy, Weight balance, Heart health, Steady blood sugar, Gut health, Better sleep, More protein, Fewer sugary drinks | Brief says multi-select; the build caps at 3: we follow the brief. "Weight balance: sustainable, not a diet" | B §1, §6.1; audit gap |
| B3 | When's your birthday? | Date | No "Millennial, birthday in 212 days" | B §6.1; V |
| B4 | What was your sex at birth? | Female / Male / Prefer not to say | | B §6.1 |
| B5 | Your height and weight | ft/in and lb on screen, stored metric | Wheel picker in the video was hard to read | B §6.1; V |
| B6 | How active is a typical day? | Mostly sitting / Lightly active / Active / Very active | | B §6.1 |
| B7 | Your background | Multi-select ethnicity incl. Prefer not to say | Say why we ask; never turn it into cuisine guesses (video: Asian → Tex-Mex/Southern) | B §6.1; V audit |
| B8 | Any way you like to eat? | No preference, Vegetarian, Pescatarian, Vegan, Mediterranean, Low carb, Halal, Kosher | | B §6.1 |
| B9 | Any food allergies? | Peanuts, Tree nuts, Shellfish, Fish, Dairy, Gluten, Eggs, Soy, Sesame, or "No food allergies" | Skipped = "Not answered", never "none". The same list is used everywhere later (one allergy model) | B §6.1, §7; V audit |
| B10 | Heading style | Brief: accent words in green. Audit: green word in every headline reads as AI default. Plan: one green word only where it carries meaning (the person's name) | B §6.1; audit |
| B11 | Skip state | "Skip for now" on every question; skipped answers show as "Not answered" on the review screen | B §6.1 |

## C. Value before sign-up
| # | Screen / state | Must include | Source |
|---|---|---|---|
| C1 | Building your plan (loading) | Real progress lines ("Checking allergies", "Picking dinners the table will enjoy") | B §6.3, §10.8 |
| C2 | Your plan is ready | Show a real first day (breakfast, lunch, dinner, snack) with "why this meal"; no locked rows; targets; "Save my plan" | B §6.1, §10.3; V (locked rows, no meals); P1 |
| C3 | Edit my answers | Review list of all 9 answers, "Not answered" where skipped, tap to change | V ("Edit my answers") |
| C4 | Plan could not be made | Fallback: rule-based starter plan, says so | B §7 graceful degradation |

## D. Account
| # | Screen / state | Must include | Source |
|---|---|---|---|
| D1 | Create account | Apple, Google, email + password; consent required (Terms, Privacy, "health details stay private and are never sold"); name prefilled from B1; "You'll be the household admin"; Sign in link | B §6.1, §2; V |
| D2 | Sign in | Apple, Google, email + password, Forgot password | B §5 |
| D3 | Forgot password + email sent | | needed state |
| D4 | Check your email (auth callback) | Confirm email, resend, open mail app | B §5 |
| D5 | Email confirmed / link expired | Success and expired states | B §5 |
| D6 | Errors | Email already used, password too short, no connection, Apple/Google cancelled, consent not ticked | B §10.9 |

## E. Invite (adult family member)
| # | Screen / state | Must include | Source |
|---|---|---|---|
| E1 | You're invited | "Alex invited you to join their household", accept, create account or sign in | B §2, §5, §6.10 |
| E2 | Choose what to share | "Share meals and goals" (visible to everyone at home), "Share lab details" (private by default) | B §2, §6.9 |
| E3 | Invite expired / already used | | needed state |

## F. Setup (after account)
| # | Screen / state | Must include | Source |
|---|---|---|---|
| F1 | Who's at your table? | You (admin) + Add a person; "Health details can wait"; status invited / joined | B §5, §6.1, §6.10; V |
| F2 | Add a person (sheet) | Name, relationship, role (adult / child / dependent), birthday; add by hand or invite by email | B §2, §6.10; V |
| F3 | Child added | Note: "Maya won't see calorie numbers" | B §2, §7 |
| F4 | Foods you love | Cuisines (one tap each, "Explore all cuisines") | B §5, §6.1; V |
| F5 | Foods to avoid, per person | Same allergy list as B9 per person, avoid list, nothing pre-selected ("None" pre-selected in the video breaks the rule) | B §6.1, §7; V audit |
| F6 | Weekly food spend | Simple ranges | B §5 (Food style) |
| F7 | Health context: what to connect | Lab report first (biggest value, with privacy line), then Apple Health, WHOOP, Health Records "coming soon", "Later" | B §4, §5, §6.9; V audit (lab upload same weight as WHOOP) |
| F8 | No lab report yet | Say plans use profile, goals and allergies until a report is added | B §6.9 |
| F9 | Notifications permission | Ask with a reason; promise: lock-screen text never shows health values | B §6.11 |
| F10 | Done, go to Home | First-run Home is designed in the Home module | P1 |

## G. Rules that apply to every onboarding screen
- Calm, warm, non-judgmental copy; no diet language. (B §1)
- Never diagnose. (B §7)
- No calorie numbers for children. (B §2, §7)
- Text 13 px minimum, body 16, scales with phone text size; status never by colour alone. (B §10.13)
- No AI slop from the video: gradient blobs, glass cards, gradient buttons, sparkles, clay icons, pill chips, tiny grey text, "Howdy", dev gear button. (audit)
- Privacy lines where data is asked: answers stay on this phone until you create an account; analytics never logs health values. (B §6.1, §6.11)

## Components this module creates (design system side by side)
Button (primary, secondary, text), top bar with back + progress, question header, text field, choice card (single and multi), date field, unit field, toggle row, list row, person row with role and status, sheet, banner (info, allergy, demo), loading lines, social sign-in buttons, consent checkbox, error message.
