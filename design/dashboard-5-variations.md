# Dashboard: 5 variations for Gowtham (10 Dec)

Figma: page 03, section "Orange / Dashboard, 5 variations for Gowtham" (606:2253). Screenshots: design/screenshots/490 to 494.
Each variation is built from one of Gowtham's own references (comments 32, 36, 38, 39). All five share the same rules so the client compares layouts, not styles.

## Shared by all five
- One screen, 390 x 844, no scroll (V3's module row scrolls sideways).
- Header: Alex's avatar, "Hi, Alex", the date, a calendar button (opens the month view, comment 33).
- Every option of the app is on the screen (comment 32): Meal plan, Shop, Scan, Health data, Progress, Joyful Bites. Ask and Me are in the bottom bar. Nothing appears twice (Rohit's rule).
- Bottom bar: small glass bar with Home, Ask, Me, 1.5 px outline icons, active tab orange with a filled tint (comment 37).
- Type: Inter, light large numbers, semibold titles, small medium labels (comment 36).
- Colour: soft peach to cream background, orange only for progress and the active state; green only for "eaten".
- Pastel avatar for Alex (comment 34).
- Real home-cooked food photos, each photo once per screen (comment 39).
- Tap targets: every tile, value and button is at least 44 x 44 pt.

## V1 Hub (green hub reference), 606:2254
Structure, top to bottom: header; hero card with the food-burst photo and the score ring 72/100 "Day on plan"; glass row "Tonight, 7:00 PM, Beef and pepper stew" with Start cooking; 3 dots (swipe the hero for other days); 4 value boxes Protein, Fiber, Steps, Sleep with thin bars; 2 x 3 tiles with a photo or object and a live sub-line.
UX: the hero is the day; swipe it to move between days. Tiles tell you what is waiting inside each module before you open it.
Best for: the closest match to the reference Gowtham sent for this screen.
Trade-off: the tile sub-lines add reading.

## V2 Big score (blue score reference), 606:2358
Structure: header; "Day on plan" label, a large 72/100 and a full-width progress bar; 4 small value boxes; a Tonight row with a photo and Start cooking; 3 x 2 square tiles with a photo or icon and the module name only.
UX: the score is the first thing read; the tiles are pure navigation.
Best for: users who want the number first.
Trade-off: the least food photography at the top.

## V3 Macros and meals (green Lifesum reference), 606:2455
Structure: header; a card with the score ring on the left and Protein, Fiber, Veg bars with "48 of 90 g" on the right; Today with Breakfast, Lunch, Snack, Dinner rows (photo, dish, tick when eaten, + to log); a row of module tiles that scrolls sideways.
UX: logging a meal is one tap on +, right on Home. The day's meals and the nutrients sit together, so the user sees why the score is 72.
Best for: daily tracking.
Trade-off: the modules are partly off screen (scroll sideways); there is no Start cooking button on Home (it is inside the Dinner row's screen).

## V4 Food photo with glass (food analyzer reference), 606:2588
Structure: header on a plain top; the food-burst photo fills the upper half; a glass score panel floats on the photo's empty side; a glass Tonight row with Start cooking; values as plain text (no boxes); 2 x 3 glass tiles with a photo or icon and the name.
UX: the meal is the hero, the score sits on top of it, like the analyzer reference.
Best for: the most premium, food-first look.
Trade-off: glass needs the photo behind it; on very small phones the photo area shrinks.

## V5 Carousel (pastel font reference), 606:2675
Structure: header; a Today or Week switch; a carousel of large cards (Tonight photo card with Start cooking, then the Day on plan card, peeking on the right) with dots; values as plain text; a row of 6 round module buttons with names.
UX: swipe between "what to cook" and "how the day is going". The Today or Week switch is the second date control (comment 33).
Best for: the calmest, most modern feel; matches "different ways to scroll and go next".
Trade-off: the score is one swipe away, not on first view.

## Comment coverage (all five)
| # | Comment | Covered by |
|---|---|---|
| 32 | Landing screen with every option | All five (6 modules + Ask, Me) |
| 33 | Calendar looks basic | Calendar button in all; hero swipe (V1), Today or Week switch (V5); month view still to design |
| 34 | Profile colours | Pastel avatar in all |
| 35 | Too clumsy | 4 blocks per screen, one card style, no long scroll |
| 36 | Font style and size, ways to scroll and show values | Inter, lighter; swipe (V1, V5), sideways row (V3), bars (V1, V3), plain values (V4, V5) |
| 37 | Transparent tab bar, better icons | Glass bar, new 1.5 px icons |
| 38 | Scores and trends (blue + green refs) | Big score (V2), macro bars (V3), ring (V1, V4, V5) |
| 39 | Fresh food photos and glass | Food-burst photo (V1, V4), glass panels (V1, V4) |

## Placeholders to confirm before sending
72/100, 48 g, 21 g, 6.2k, 7.2 h, 48 of 90 g, 21 of 38 g, 3 of 5 cups, the tile sub-lines in V1. What the score measures is not decided yet.

## For the client
Ask Gowtham to pick one variation (or one layout with parts of another). After the pick: morning version, the calendar month view, the score explanation, then the same treatment for every module.
