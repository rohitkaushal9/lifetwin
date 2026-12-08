# Handoff notes: Plan and cook (DRAFT)

Figma: page "03 Screens, states and Play Store", section "Orange / Plan and cook", six groups: Plan week, Swap, Replace and your pick, Meal detail, Cook mode, Weekend meal prep.

## Replace when the AI is off
- No separate screen. Use P5 Replace as the base.
- "From our recipes" results still show: they come from the recipe library, already filtered for every person's allergies and targets.
- Hide the "Your own" row and the "Your pick" note. A typed meal needs the AI allergy check, so it can't be offered without it.
- Swap uses its own fallback screen, P12 (library recipes + "Try new ideas again").

## Your pick limit
- One meal of your own per day, for the whole household (brief §6.3).
- Once it's used, the "Your own" row shows as off with the reason "You already chose <meal> today" (P5b). Recipe results stay active.
- Undo on P13 frees the pick again.

## Allergy check on your own meal
- If a typed meal contains an allergen for anyone at the table, block it (P14): name the ingredient and the person, offer "Use it without <ingredient>" and one safe recipe.
- Never add the meal as is.

## Weekend meal prep
- The button adds only the missing items to the shopping list ("14 items you don't have yet"). One name for the feature: Shop tab, Shopping list screen.

## Cook mode
- One screen per method step. Keep recipes to 3 or 4 steps; merge small actions into one step (the stew is 3). Step 1 has no Back. The last step says "Finish cooking" and opens the done screen (P15).
- Show "For this step" only when the step adds ingredients. Show the timer only when the step has a time.
- A "Next: ..." line under the content previews the next step, so the cook never has to guess.
- A timer keeps running after the cook moves on. The ring shows the time left, and the main button becomes Pause.
- The list icon (top right) opens the "All steps" sheet: done steps have a tick, the current step is highlighted with its time left, and tapping any step jumps to it.
- Tapping the step text also goes to the next step (wet hands). Voice "next" is a later option, not in v1.

## Edge cases (no extra screens)
- Leaving cook mode (X) while a timer runs: ask once, "Leave cooking? Your timer keeps running." Reopening the meal returns to the same step.
- When a timer ends: sound, vibration and a lock-screen notification ("Simmer done: add the beans"), even if the app is closed.
- Recipe writing (P9) when the AI is off: show the stored library recipe with standard portions, and say portions could not be split per person right now.
- No internet while planning (P11): keep the last plan, show "Couldn't make the plan. Try again", and never show a half plan.

## Meal detail (P2), shortened 9 Dec
- No method on P2: "Start cooking" opens cook mode, and its All steps sheet lists every step. One place for steps.
- Ingredients scroll sideways as photo tiles. Items already in the pantry say "at home"; the title line shows how many are on the shopping list and opens it.
- Storage lives on the done screen (P15), not here.

## Confirmations and Undo (app-wide, 9 Dec)
- No toasts or snackbars. A dark bar sliding in reads as a website, not a phone app.
- Confirm on the item that changed, and put Undo in the same place the action was:
  - Suggestion added (H1): the row line says "Added to Thursday lunch" in orange, and the Add button becomes Undo.
  - Swap (P4) and your pick (P13): the card line says what changed ("Swapped in for dinner at 7:00 PM"), and the Swap action becomes Undo.
  - Joyful Bites logged (J5): a "Logged for Maya's day" line with a tick and Undo, under the portion.
  - Invite sent (M4): Sam's row says "Invite sent just now", and Resend becomes Undo.
- Undo stays until the person leaves the screen, then the item returns to its normal state (Add, Swap, Resend).
