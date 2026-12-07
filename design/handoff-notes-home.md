# Home: developer notes

## Tap areas (Apple HIG minimum 44 × 44 pt)
The visual size stays as designed. Each of these needs a 44 × 44 tap area:
- Meal check-in ticks on the Tonight card (Breakfast, Lunch, Snack, Dinner): the visual is 18 px; the tap area is the whole tick + label, 44 tall.
- The ‹ › week arrows next to "December": the visual is 20 px.
- Week strip days: each day column is the tap area (full card height).
- Up next "Add" (64 × 36): extend the tap area to 44 tall.

## Ask ✦ button and content under it
- Ask floats 16 px above the tab bar on every tab and stays put while scrolling.
- At the end of the scroll, keep at least 72 px of empty space above the tab bar, so the last card is never under Ask.
- On a first screen where a tappable item (e.g. Up next "Add") sits under Ask, Ask wins the tap. Shrink Ask to an 44 px icon while the user scrolls and restore it when scrolling stops, so the item underneath can be reached.
- The bottom scroll fade (170 px, background colour, 0 → 100%) sits under the tab bar and Ask, not over content the user is reading at rest.
