# LifeTwin UI rules (29 Dec 2026)

Applied to every screen in the New section. New screens follow these.

## Buttons
- Never fully round or pill shaped. Label only, centred, Poppins SemiBold.
- Large: 58 high, radius 20, text 18. Medium: 46 to 52 high, radius 16, text 15. Small: 36 high, radius 12, text 13.
- Main action: orange gradient, white label. Second action on a light page: peach #FFF0E2, #D85A00 label, no outline. On an orange area: white, #D85A00 label. Call 911 keeps its red.
- Back, close and other top buttons: white 48 x 48, radius 16, soft shadow, ink icon. On Home 44 x 44, radius 16.
- Small icon buttons (plus, minus, arrows, pause): radius 10 to 14. Voice: radius 22 large, 14 small.
- Tab bars and the cooking slider: outer radius 18 to 22, inner part 13 to 16.
- Exceptions that stay round: slider handles, people initials, select circles and ticks.

## Icons
- Line icons 1.5 thick; scan and large voice icon 2. White on orange, #D85A00 for actions, #1E2235 for navigation, #6E7489 for quiet ones.
- An icon and its label share one colour. Ticks are orange, never green.
- Row and tile icons outside onboarding use the same illustrated orange set on a flat peach tile, one colour family: no blue, green or purple badges. Small warning and mic icons are solid. (Rohit, 31 Dec 2026)
- Tabs that switch between named options (Product, Fridge, Restaurant) are text only, no icons, equal widths. The bottom tab bar keeps its icons. (Rohit, 31 Dec 2026)

## Text and colour
- Poppins only: Regular, Medium, SemiBold. Never Bold.
- Ink #1E2235, grey #6E7489, grey on peach #5C6278, faded #8C91A3, orange #D85A00, warning red #B92C04.
- Selected tab: #D85A00 SemiBold.
- Green and amber only for the Low and Medium food ratings and the blood pressure scale.

## Layouts
- Each module has its own card idea (Gowtham, 29 Dec: the same style repeats on too many screens).
- Tall rounded cards belong to Meals only. Scan result: fit line and a plain list. Ask: chat bubbles.

## Onboarding steps (1 Jan 2027)
- The five question steps show "Step N of 5" centred between Back and Skip ("Step N" Medium 14 ink, "of 5" Regular grey), and a fine line under the row: 342 x 3 at y 109.5, one solid piece, #FF8A00 to #F05A00 on #FFE0C6. The top row is centred on y 74 (Back at y 50), so the title has room. Rejected: a ring around the logo next to the text, and a short bar with text below (too close to the reference).
- Pickers and typing screens keep the step of their parent screen. No step count on Get started, Building your plan, Create account, Sign in or Family.

## Onboarding icons (approved 29 Dec 2026)
- Onboarding choice tiles use the illustrated orange icon set in Figma section 1486:1205: orange gradient shapes on a peach tile (#FFEEDC to #FFD5AE, no white glow, no inner shadow) so all four corners show.
- Selected tile: peach fill, 2 px orange outline, white icon tile. Selected allergy: red outline, white icon tile.
- Every selected card also has a tick in the top right corner, never colour alone: #D85A00, or #B92C04 on allergies. 22 px on cards 165 wide (12 from the edges), 18 px on cards 108 wide (7 from the edges). Text-only tiles have the tick before the word. Clone `1432:1233`. (1 Jan 2027)
- Clone from the set, never redraw. Back, close, chevron, calendar and eye stay 1.5 line icons.
- Check every icon enlarged: nothing looks cut, no parts poking out, rounded ends, drawing centred in its tile, clipping off.
- Illustrated on every onboarding choice, including Invited member and the Family roles. No stroke icons in choices.
- No preference is one full bowl, Halal a grilled skewer, Kosher a scored loaf. Never a letter as an icon.
- Add your own is a plain orange text button, centred, no box (Rohit, 29 Dec 2026). An added item (Paleo, Kiwi) becomes a normal selected card in the grid, same size and style as the others, never a separate row.
- White boxes in onboarding use one light grey shadow, copied from Height and Weight on Your body: #1E2235 at 6%, 0 6, blur 18. Never an orange shadow under a white box; only the main orange button and the logo keep theirs.

## Person tiles in onboarding and Family (Rohit, 29 Dec 2026)
- Rounded square like the Home profile, never a full circle: radius = 11/32 of the size (52 = 18, 68 = 23, 104 = 36). White SemiBold letter, centred by its drawn shape.
- One orange-family gradient per person: Alex #F58A3C to #D85A00, Jordan #EE9210 to #C46A00, Maya #FF7F50 to #D9481C, Ray #D0622B to #943A0C. No blue, purple or green.
- Groups of three (Family setup, Invited member) are a fan: side tiles tilted 10 degrees, tucked slightly behind the main tile, which has a 5 px outline in the page colour and a light grey shadow. Centre each side letter or icon in the visible part of its tile. Never three flat tiles in a row.
- No food allergies is a full-width card in the same style as the allergy cards (342 x 66, radius 22, peach tile with the full bowl icon), directly under the grid. No radio circle, no separate button style. Add your own comes below it. Family budget is one white switch with a peach selected part.
- Family screen: one white list card like the old design, a row per person (52 tile, name, relationship, chevron), Add a person as the last row with a dashed plus tile. Not separate cards.

## Toggles (Rohit, 29 Dec 2026)
- On/off toggle is 40 x 24 with an 18 knob, 3 px inset, everywhere. On = #D85A00, off = grey. Right edge on the card padding, centred on its row. The whole row is the tap area.

## Short option groups in sheets (Rohit, 29 Dec 2026)
- At most six quick options in a sheet, 108 x 48, radius 16, gap 10 down. The rest go behind "+ Other". Anything added shows as a normal selected option.

## Building your plan animation (Rohit, 29 Dec 2026)
- Three screens, about 5 seconds in total: logo on the plate (1.35 s), Breakfast and Lunch (1.25 s), Dinner and Snack with the closed ring (2.5 s). Same design as before, only the motion changed.
- Meals come out from behind the logo and land as the orange line reaches them. When the ring closes: one soft pulse, one thin ring moving outward, one blink of the logo. Nothing loops.
- Preview film: design/motion/building-your-plan.mp4.

## Board layout (Rohit, 29 Dec 2026)
- One row per module on the New board, same order as the old board: Onboarding, Home, Meals, Shop, Scan, Ask, Lab report, Progress, Joyful Bites, Health connect, Notifications, Profile. A new screen goes in its own module's row, never in another one. Rows are added when their first screen exists.

## Letter tiles and people cards in the whole app (Rohit, 29 Dec 2026)
- Letters for people are never in a circle, on any screen: rounded square, radius = 11/32 of the size. On orange: white tile, orange letter.
- This is for the letter tiles only. The tall rounded cards on Switch person stay as they are (Rohit, 29 Dec 2026).

## Food photos in round cards (Rohit, 30 Dec 2026)
- The whole bowl or plate is visible and cut on its rim as a true circle: no jagged or white edge, no broken plate, no chopped spoon, no food over the rim. Source at least 900 px. Check every photo enlarged.

## Cook mode (second design, 30 Dec 2026, waiting for Rohit's review)
- The pot photo sits inside the timer ring: full ring = time not started, the orange part shrinks as time runs. Time and Start or Pause in one white box on the ring.
- Centred: "Step 1 of 3", ring, instruction, ingredient tiles (3 per row), one tip. Buttons at y 754. Fewer ingredients = bigger ring.

## Empty, loading and error states (Rohit, 30 Dec 2026)
- Never an empty bowl or plate. Empty and error: one illustrated orange icon (124 on a full screen, 104 on a sheet, always centred with centred text) with a small badge, title, one line, one button. Loading: keep what is already there, or icons with placeholder bars, plus the ring.
- A different action is never a radio row inside a list of choices: use a text button under the main button.
- Pots and pans are always fully visible in photos. Cooking steps have a short title and the time, not "Step 1". Cook mode keeps "Step 1 of 3" as progress.
- Detail screens fit one screen where possible. No long stacks of big photo cards, no mix of card types on one screen (Rohit: "too complicated").

- Finished things get no button: show the state as small text with a tick ("Eaten"). Buttons only for the next open action, such as Slide to start cooking. (Rohit, 30 Dec 2026)
- Loading screens: plain #EEF0F5 shapes for text and photos, plus the orange spinner. No icons or illustrations while content is loading.
- Status is text, never a box: no checkbox-looking ticks for things that already happened. If the user can still act, use a labelled button ("Mark as eaten"). (Rohit, 30 Dec 2026)
- A button that sits next to orange status text must be solid orange with a white label. Peach with orange text reads as information there. (Rohit, 30 Dec 2026)
- Every photo must be buildable: either one fixed image shipped with the app, or the meal's own photo that the app already has. Never a photo composed for a specific day or person. (Rohit, 30 Dec 2026)
- Photo at the top plus a sheet is the detail screen look: use it only for one meal. Main screens (Today, Sunday, Past day, Weekend meal prep) have the calendar button, title and tab bar, and the food is in the cards. (Rohit, 30 Dec 2026)
- When the app does not know something, ask it as a plain question with Yes and No ("Did you eat it?"), not a command like "Mark as eaten".
- Every meal shown as eaten or planned has its name readable without a tap; a photo with a tick is not enough. (Rohit, 31 Dec 2026)
- Bars with a total (Pantry, Sunday planned): small line on top, main line below, white button on the right. Cards never run off the screen edge on Weekend meal prep: 24 margin left and right. (Rohit, 31 Dec 2026)
- A loading screen uses the same layout as the screen it turns into.
- Meal detail, finished: one full-width soft neutral grey bar (#ECECEF, 342 x 52, radius 16) with an ink #1E2235 tick and "Eaten" in the place of the button row, never an empty gap. Not peach (second-button colour, Swap and Replace) and not dark grey (too heavy). No link on it. On cards, "Eaten" stays small text with a tick. (Rohit, 31 Dec 2026)
- Icon next to a word in a bar or button: measure the gap from the drawn icon, not from its invisible box (8 px), and give the icon the same visual weight as the SemiBold label. (Rohit, 31 Dec 2026)

## Shop (31 Dec 2026, waiting for Rohit's review)
- Sheets over the dimmed list: same sheet as Meals (title 22, main button 342 x 58, second action as orange text). Item details are plain lines, never number cards.
- Badge icons use the bag, not the cart: the badge would hide a wheel.
- An allergy is said in the Add sheet before adding, and again on the row in the list.
- Empty and ticked circles in a list are the same size: 26. (Rohit, 31 Dec 2026)
- A product photo on a white sheet is one studio photo on peach that fills a rounded tile (64 or 80), never a cut-out, loose or in a box. (Rohit, 31 Dec 2026)
- Add an item is always the plus button at the top right, also on the empty list. (Rohit, 31 Dec 2026)
- Empty shopping list is the one empty state with a photo banner card, as in the old design. (Rohit, 31 Dec 2026)
- A row of category tiles fills the full 342 width when it does not scroll: no empty gap on the right. (Rohit, 31 Dec 2026)
- Reviewer pictures (Anusha and others) are style references only. Features and words come from the document, never from the picture.
- Never delete a screen without Rohit's yes to that deletion. A yes to "replace" is not enough: move the old screen aside and ask.
