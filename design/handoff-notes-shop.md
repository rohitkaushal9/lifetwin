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
