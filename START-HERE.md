# LifeTwin: start here (updated 1 Jan 2027)

This is the current handoff. It replaces `design/handoff-2026-12-25.md`, `SESSION_HANDOFF.md` and `PROGRESS.md`, which are kept only as history.

## Open this on another laptop

1. Install Git and Claude Code, and sign in to GitHub as `rohitkaushal9` (the repo is private).
2. Get the project. It is a large download (over 700 MB):
   - first time: `git clone https://github.com/rohitkaushal9/lifetwin.git`
   - already there: open the `lifetwin` folder and run `git pull`
3. Open the `lifetwin` folder in VS Code and start Claude Code there.
4. Connect Figma in Claude (claude.ai, Settings, Connectors, Figma), using the account that can edit the LifeTwin file.
5. Paste this as the first message:

> Read START-HERE.md, design/ui-rules.md and brief/LifeTwin-brief-text.md, look at the approved screens in Figma, then continue from "Do this next".

Claude's saved memory stays on the old laptop, so the rules Rohit has given are written out below.

## People

- **Rohit** is the designer. Claude works for Rohit.
- **Gowtham** is the client and gives final approval. Voice typing writes the name as "Gautam", "Gotham" or "Godam".
- Voice typing also writes "mail" or "wheel" for "meal", and "scripts" or "schemes" for "screens".
- The family in every screen is Alex (household admin), Jordan, Maya (tree nut allergy) and Ray (high blood pressure). Never put the client's name in Figma.

## Do this next

**Status, 1 Jan 2027.** All new screens are on the board "New" `1333:1244`, one row per module: Onboarding, Home, Meals, Shop, Scan, Ask, Progress, Notifications, Profile. New screens link only to new screens (374 links checked on 31 Dec, none broken).

- **Shop:** complete on 31 Dec, with Rohit's five fixes (item details, ticks and quantities work for every item, Pantry add by hand).
- **Icons:** Scan, Ask, Progress, Notifications and Profile use the new orange icons (31 Dec). The Product, Fridge, Restaurant tab on the Scan camera is text only.

Waiting for Rohit:
1. Change the old coloured icons on Home (Devices, Progress, Reports, Activity, Sleep, Joyful Bites), some on Meals, and the green % badge on Savings? Recommended: yes.
2. Button says "Ate it" before the tap and "Eaten" after? Recommended: yes.
3. Ask start version A, B, C or D, in review section `1575:1206`. Recommended: B.
4. Empty pantry: keep the fridge icon, or use a banner card like the empty list? Recommended: keep the icon.

Onboarding, from Anusha's comments (1 Jan): step count with progress line, name in "How do you eat, Alex?", ticks on selected cards, and one full-screen Check your email that confirms by link, as in the document (`1629:1206`, reset `1631:1205`).

In review (1 Jan): Rohit wants the code typed in the app, not a link. `1633:1206` (sign-up) and `1633:1312` (reset) in section `1633:1205`. Waiting for his yes to put them on the board, and a separate yes before deleting the link screens `1629:1206` and `1631:1205`. The developers must be able to send 6-digit codes. No "Verify later" (Rohit removed it).

To confirm with Gowtham: Home score ranges (Low 0 to 24, Fair 25 to 49, Good 50 to 74, Great 75 to 100), how meal prep groups the days, leaving out the "Kroger prices off" screen, and "Send your list" counting only items still to get.

Still to design:
- Scan: "Add to list" on the product result, the Fridge camera and its "added to your pantry" result, the other scan modes.
- Joyful Bites (old `1030:2526`, `1036:423`), Log meal, Lab report with its line in "Why this meal", Health connect, the rest of Progress.

Do not rebuild: Full week, Your pick, Kroger prices unavailable. Rohit deleted them.

## Background, 29 and 30 Dec

Older notes, kept for the reasons behind decisions. Where they differ from the status above or from `design/ui-rules.md`, the newer one wins.

**Gowtham's feedback, received 29 Dec:** (1) the big orange headers on About you, Meal detail, Swap and Replace should be "smaller and plain and simple"; (2) "We are using the same style in majority of the screens. Can we try different styles for few screens?" (circled: Fit for each of you, Better choices, Ask cards, all arch cards); (3) "create different flows like you have done previously" (read as the flow sections of the old board; not confirmed with Gowtham).

**Onboarding rule (Rohit, 29 Dec):** no gradient anywhere in onboarding. Old onboarding screens are the reference, not something to copy: use their content and flow, with the new font and colours, and improve the design where it helps (sex at birth uses the three icon cards). About you is approved (29 Dec). Your body keeps the activity card with the slider (Rohit rejected a four-choice list on 29 Dec, do not change it) and waits for Rohit's final OK; 04 What matters most is next. The three orange About you copies in `1419:1205` are no longer needed, but Rohit has not confirmed deleting them.

Plan agreed with Rohit, step by step:
- Done, waiting for approval: About you (3 screens) and Meal detail on a plain light page, Why this meal as three lines, Swap and Replace refreshed behind the sheet, and every screen in "New" grouped in flow sections.
- **Meal detail is approved and final (29 Dec):** `1448:1206` in Meals 1. Whole oak table photo at the top (336 visible, full bowl), light sheet with name, facts, Swap, Replace and Eaten, then the Why this meal icon list, Portions and the three rows. The copies behind Swap and Replace use it, and the same bowl (`design/photos/meal-detail/stew-oak-bowl-cutout.png`) is on Home and Switch person. The review section and other versions are deleted; screenshots 992 to 997 show them. Open: the screens behind Groceries needed, Method and Tips and storage are not made in the new style. Method, storage, prep, pair with and family twist are in the document; the Groceries needed row on this screen comes from the client's old app. Rohit (29 Dec): Groceries needed opens the Shop screen, no separate screen. **Buttons, icons, fonts and colours follow `design/ui-rules.md`.**
- **Scan result and Ask start approved by Rohit and on the final board (29 Dec).** Scan result `1467:1209` in `1431:1687`: photo and sheet, family verdict card with Maya first in red, Scan again as main button. Ask start `1469:1206` and Ask answer `1469:1251` in `1431:1688`: "Ask LifeTwin" centred on Ask answer only, on the left on Ask start, no person dropdown and no "For Maya" (Rohit). Ask start has three photo questions, input just above the bar. Previous Ask screens are in `1469:1205`, above New; older versions are no longer in the file. Earlier rounds were rejected as basic and AI slop: research real apps and state the UX reason before drawing.
- **Rohit said: never change an existing design, always work on a copy.** Replace on the final board only after he picks.
- Next: Scan result (Fit for each of you as a list, Better choices as wide rows), Ask (questions as plain rows), Replace dinner (tacos as rows), Profile (smaller light top).
- Keep: Home's orange top, arches on Meals only, Switch person, Notifications, Shop, Savings.
- Rule: orange is for buttons, selected items and at most one small card. Only Home has a big orange area.

0. **Onboarding:** restyled on 29 Dec. Rohit approved the animated "Building your plan" and the illustrated orange icons, now on every onboarding choice. Details are in `design/prototype-flows.md`.
1. **Home is finished:** Home, Notifications, Switch person and Profile are all approved.
2. Switch person: the unused Family table was deleted by Rohit.
3. **Meals:** all 34 screens are on the board, seven sections in flow order in the Meals row (Meals 1 to 7). Every old Meals screen has a new version except the lab report variant (removed, Rohit 30 Dec). Waiting for Rohit's review: Meals 1 additions, Meals 2 states, Meals 3, 4 and 5. My meals is the Meals screen for a past day. Prototype links done 30 Dec (flow "New: Meals"). New day cards are on the board (30 Dec). After approval: Joyful Bites. No full week screen: Rohit removed it 30 Dec, do not rebuild it.
4. **Next module:** Progress was suggested (main screen and "Log a reading"). Rohit has not confirmed it.
5. After Gowtham approves, restyle the remaining screens and add prototype links between new screens only.

To confirm with Rohit: remove "420 kcal" from the meal screens (the document says no calories for children and not a calorie-counting app) and add a lab line under "Why this meal". the times on Swap dinner are sample numbers. The wording on the urgent blood pressure screen should be reviewed by a clinician before launch.

## Figma

- File key `qvH53SF8CMtOV3EklOPoGp`, page `2:5` ("03 Screens, states and Play Store").
- Link: https://www.figma.com/design/qvH53SF8CMtOV3EklOPoGp/?node-id=1333-1244

| Section | ID | What it is |
|---|---|---|
| Approved screens (named "New" in Figma) | `1333:1244` | Approved by Rohit, one module per row |
| Review section | `1419:1205` | About you copies in the old layout. Rohit moved it above "New" |
| Gowtham's Version D | `1266:823` | The client's reference for the whole app |
| Old final board | `269:1066` | Every original screen, fully linked. Leave untouched |

### Approved by Rohit (don't change unless asked)

| Module | Screens |
|---|---|
| Onboarding | `1363:1245`, `1364:1307`, `1364:1386` |
| Home | `1285:1244`, Notifications `1393:1205`, Switch person `1385:1518`, Profile `1393:1479` |
| Meals | `1316:1244`, Meal detail `1448:1206`, Swap dinner `1382:1534`, Pick a day `1325:1329`, Replace dinner `1411:1340` |
| Shop (15 screens, complete 31 Dec) | List `1322:1357`, empty `1601:1461`; Add an item `1600:1412`, allergy check `1600:1667`; Item details (one sheet for every item) `1600:1928`; Send your list `1600:2187`, Instacart not connected `1600:2473`, adding `1600:2757`, ready `1600:2995`, couldn’t reach `1600:3243`, share `1600:3492`; no savings yet `1601:1502`; Pantry `1382:1758`, empty pantry `1601:1545` |
| Savings | `1346:1244` |
| Scan | Camera `1370:1263`, result `1467:1209` |
| Ask | Start `1469:1206`, answer `1469:1251` |
| Blood pressure | `1354:1244` |

### Pieces to clone for new screens

- Orange glow header: `1285:1245` (Home only)
- Orange card: `1350:1392`. Orange banner with white button: `1291:428`
- Arch card: `1377:1392`. Small person arches: `1375:1273`
- Category tiles: `1322:1369`. White row card: `1322:1393`
- Illustrated icons: watch `1285:1273`, report `1285:1296`, chart `1285:1265`, pot `1328:1244`
- Tab bar with Scan centred: `1316:1339`

## How Rohit works

1. Take the old screen and Gowtham's look, follow the document, add what is missing, remove what is not needed.
2. Make about 3 versions. Rohit picks one or mixes parts.
3. Approved screens go in the module's row. Rejected ones are deleted. No old copies for comparison.
4. Make 2 or more screens per module, get Gowtham's approval, then do the rest.

## Rules

**Before designing**
- Look at all the approved screens and real screenshots of other apps for that type of screen. Notifications and Profile were rejected about five times because this step was skipped.
- Build only what `brief/LifeTwin-brief-text.md` mentions.
- Versions must be different ideas and layouts, not small changes. A new screen is a new layout, not a recolour.

**Look**
- Poppins. Page #FAFAFC, ink #1E2235, grey #6E7489, orange text #D85A00.
- Orange gradient #FF8A00, #FF6B00, #FF5500 with a #FFB000 glow at the top right.
- Main button #F56300 to #DE4E00, 342 x 58, radius 20. Peach #FFF1E4 to #FFE6D0.
- White, peach and orange only. Red only for an allergy or danger.
- **No Bold text anywhere; the heaviest weight is SemiBold** (Rohit, 29 Dec). Page title SemiBold 26 at x 86, y 63, often with one word in orange. Section headings SemiBold 18. Card titles SemiBold. Small text 13.
- Frames are 390 wide with 24 margins. Standard height is 844; longer screens can scroll.
- Illustrated icons on big tiles, as on Home. Plain stroke icons elsewhere, never clipped.

**Don't**
- No arrows or icons inside buttons. The label is centred.
- No dashed or segmented bars, toasts, all-caps labels or "·" separators in new text.
- Clone buttons from the approved screens. On orange: white, SemiBold orange label (button text is never Bold), no picture (`1322:1440`, `1291:431`). Raised 3D buttons and picture buttons were rejected.
- **Don't put the orange gradient header on every screen** (Rohit, 29 Dec). Onboarding after About you uses a plain #FAFAFC page: standard white back button, "Step N of 5" in the centre and a fine progress line below (1 Jan 2027), grey Regular Skip, ink title. Keep the old screen's structure and change only colours, font and style. Clone the top from `1423:1205`.
- Where the orange gradient is used, it is always the same one: clone the fills of the Home header `1285:1245` (the Meal detail header is no longer orange). Peach `#FFF1E4` to `#FFE6D0`, arch cards white to `#FFEBD9`.
- An icon and its label use the same colour. Active tab: filled icon and label `#D85A00`, label SemiBold. Other tabs: outline icon.
- No unread count or orange dot on Notifications.
- No decorative photos on Notifications or Profile. The lab clipboard was rejected.
- Never show the same thing twice on a screen, and never use the same food photo twice in a flow.
- No Figma components for state changes. On the old board, no prototype link may leave section `269:1066`. **New screens never link to old screens**, only to other new screens.

**Content**
- Short text: helper lines have 5 words at most. Ask answers fit one screen, with no photo.
- Home-cooked food only, properly cropped, as round plates.
- Text must be readable: 4.5:1 for small text, 3:1 for big bold text. Small white text on orange is below this and still needs a decision.
- Keep facts the same across screens. Ray's alert is at 6:52 PM everywhere.

**Working with Rohit**
- Check every screen in a screenshot before reporting.
- Short, direct answers. Give a recommendation, and say so when an idea is weak.
- Keep any change Rohit made by hand.

## Files

- `brief/LifeTwin-brief-text.md`: the document, the only source for scope
- `design/ui-rules.md`: the current look and icon rules, read before drawing
- `design/prototype-flows.md`: log with one line per change
- `design/screenshots/`: last number used is 1123
- `design/photos/`: food and object photos. Use `cutouts/lab-report-clipboard-clean.png`, not the older clipboard file
- `design/type-scale-v5.md`: font sizes

Commit and push every change to `master` without asking, and update this file when something is approved.
