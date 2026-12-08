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
- One screen per method step (5 for the stew). Step 1 has no Back. The last step says "Finish cooking" and opens the done screen (P15).
- Show "For this step" only when the step adds ingredients; show the timer only when the step has a time.
