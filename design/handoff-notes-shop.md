# Handoff notes: Shop (DRAFT)

Figma: page "03 Screens, states and Play Store", section "Orange / Shop", five groups: Shopping list, Item, In the store, Send, Pantry.

## Names
- Tab: Shop. Screens: Shopping list, Pantry. Don't use "Stock & Shop" or "Inventory" anywhere.

## The list (S1)
- Buy = what the week's plan needs, minus what's in the pantry. Say it in words ("We left out 9 things you already have"), never as maths ("Need 0.25, have 0").
- Show amounts in shopper units: 4 bell peppers, 15 oz can, 1 lb. Round up to what a store sells.
- Every row shows which meal it's for (the "use note") and an estimated Kroger price. A deal shows the deal price in orange with "was $x" under it.
- Groups: Produce, Meat and fish, Cans and dry goods, Dairy and eggs (store aisles). The word "Pantry" is only for what you have at home.
- Empty list (S2): no plan yet. "Plan this week" goes to Plan; "Add an item" opens S4.

## Item and adding (S3, S4)
- Tapping a row opens S3: amount stepper, meal, Kroger price and deal end date, "I already have it" (moves it to the pantry), "Remove from list".
- Every added item is checked against everyone's allergies (S4). A clash shows in red with the person's name. The item can still be added; the warning stays on its row.

## In the store (S5, S6)
- Tapping the circle checks an item off. Checked rows stay in place (so the aisle order doesn't jump), struck through and faded.
- "Done shopping" marks checked items as bought and moves them to the pantry, then shows S6 (deal savings this trip, saved this month, spent this trip).
- If items are unchecked at Done shopping: ask once, "Keep 8 items on the list for next time?" (Keep / Remove).
- The list must work offline in the store and sync later.

## Send (S7)
- Marking an item: the small round check (20 px, 44 px tap area) at the left of each row, before the photo. Empty circle, no tick = still to get; solid orange with a white tick = in the cart (row dims, name struck through). Tap the button again to undo. Tapping anywhere else on the row opens S3 Item.
- S1 has one action, "Send your list" in the summary card; it opens S7 (no separate Share icon in the header).
- "Order on Instacart" hands over the list (Instacart opens with the cart filled). If Instacart is down or not in the user's area, hide that row and keep "Share the list".
- Prices are estimates; say so.

## Pantry (S8)
- Fed by the fridge scan (Scan tab, Fridge mode), "I already have it" and "Done shopping".
- "Use soon" first, sorted by date. "On the plan" marks items this week's meals use.
- "Scan your fridge" opens Scan in Fridge mode.

## UX audit 9 Dec
- Pantry is opened from the "Already at home" row at the end of the list (S1, S5).
- An item that is unsafe for someone shows the reason in red and a grey "Add". Tapping it asks once: "Almond milk has tree nuts. Maya can't have it. Add anyway?" Never add silently.
- Sheets with a Done button have no ✕; swipe down also closes.
- Ticked items stay where they are (aisle order) so the walk through the store doesn't jump; "All in cart" shows on a finished aisle.
- The list enters the in-store state (S5) on the first tick: the summary switches from "$47 / Send your list" to "N of 13 / Done shopping".

## Added 9 Dec (brief and current-app check): Shop is now 15 screens
- S1: the summary links the estimate to the weekly budget from onboarding ("within your $150 to $300 a week").
- S1b Prices off: Kroger prices unavailable. Prices and aisle totals hide; the summary shows "13 items to get" and "Kroger prices are off right now". Send still works.
- S4b Unsafe item check: a dialog before adding an item someone can't have. Safe choice is the main button ("Don't add it"); "Add anyway" marks the item on the list.
- S5: in the store, the "5 of 13 / Done shopping" bar is pinned above the tab bar, so it's always reachable. The top summary no longer repeats the button.
- S5b Items left at Done shopping: "8 items aren't in your cart. Keep them on the list for next time?" (Keep them on the list / Remove them).
- S6: totals are estimates ("This trip, estimated: About $47"). The app never knows what was actually paid.
- S7b Instacart off: only "Share the list", with one line saying Instacart ordering isn't available right now.
- S8: the bottom button is "Add to your pantry" (opens S8b). A "Use what you have" row under Use soon opens S9.
- S8b Add to your pantry (sheet): Type an item, Scan a receipt, Scan your fridge. The receipt and fridge cameras live in the Scan module.
- S8c Swipe a pantry row left for "Used it". It leaves the pantry, so the next list adds it back if the plan needs it.
- S9 Use what you have (large photo cards, max 3 ideas, scrolls): meal ideas built from the pantry, ordered by what goes off first; each says what it uses and by when, and "Add to plan" puts it on the week. All ideas pass everyone's allergy and salt rules.
- Still open for the client: "Your impact" (food used, rescued, wasted) from the current app. Not designed; ask whether to keep it.
- S8d Type an item (sheet): search, then Add. A matched item shows a photo and how long it keeps; "Add “parsley” as you typed it" adds free text with no photo. Added items stay off the next shopping list.
- S8e Check what we found: after a receipt or fridge scan, every item read is listed ticked. Anything the scan isn't sure about shows what it read in orange ("We read “BRTH LS 32OZ”") with Fix. Nothing enters the pantry until "Add 13 items to your pantry" is tapped (same rule as confirming lab values). The cameras themselves are in the Scan module.
- No summary card (10 Dec, client and Rohit found it generic). The header is only the title, "13 items for 4, Dec 7 – 13" and the allergy line. The total, budget and savings live in the bar pinned above the tab bar: "About $47" / "Within budget, $1.50 saved" + Send your list (S1b: "13 items" / "Prices are off right now"). Same bar pattern as in-store "5 of 13 / Done shopping".
- S2 Empty list: a cut-out produce still life on a peach glow, "Nothing to buy yet", Plan this week, Add an item.

## Product photos and provenance (10 Dec)
- Product photos are transparent cut-outs on the white row, no grey box. Source PNGs: design/photos/shop-cutout/. Typed items still get no photo.
- A row says who added an item when it didn't come from the plan: "6 for snacks, added by Jordan". Plan items keep their meal reason ("for stew").
- List rows are 76 high with a 56 px cut-out, no box behind it. The photo is the product, so it gets the space; the name and note stay one line each and must clear the price column (shorten the note, never wrap).
