# Developer notes: onboarding (removed from Figma on 7 Dec, add back at handoff)

These were Figma annotations on the orange screens, page 03, section B. Questions.

## Birthday field (N1 About you, node 270:1080)
- One field, shows the date as "March 14, 1989" (US format); store as an ISO date.
- Empty state shows "Select" in tertiary ink; Continue stays disabled until a date is set.
- Accent outline while the picker sheet is open.

## Birthday picker (N1 birthday picker, sheet 270:1173)
- Tapping the birthday field opens this one sheet with Month, Day and Year wheels.
- **Done** fills the field. Tapping the dark area or swiping the sheet down cancels and keeps the old value.
- The Day wheel only shows days that exist for the chosen month and year (February 28 or 29).
- Opens on the saved date; if empty, opens on a neutral year and the field stays empty until Done (no default date saved).
- Age check on Done: under 18 shows a red outline on the field and one line under it (copy to be confirmed by client).
- Accessibility: each wheel is an adjustable control for VoiceOver and TalkBack; supports larger text.

## Height (N2 Your body, 270:1265)
- Tapping the number opens a sheet with FT and IN wheels (cm when the unit switch is on cm, kg).
- + and − change by 1 inch (or 1 cm).
- Same sheet rules as the birthday picker: Done saves, dark area or swipe down cancels.

## Weight (N2 Your body, 270:1351)
- Tapping the number opens the number keypad (digits only). Done or tapping outside saves.
- + and − change by 1 (lb or kg, follows the unit switch).
- Accent outline and caret while typing. Allowed range to be confirmed by client.
