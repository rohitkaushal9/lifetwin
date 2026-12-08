# Home: every tappable item and where it goes
Checked 8 Dec 2026 against the brief (§5, §6.2, §6.9, §6.11, §7) and the current-app recording.
"Home" = this module. "Later: X" = the screen is designed in module X (see next-screens-plan.md).

| On Home | Goes to | Status |
|---|---|---|
| Family avatars A J M R | Switches whose view: H3 Maya (child), H4 Jordan | Done |
| "Your view ▾" | H10 Whose view menu: names + roles, "Manage family" | Done |
| H10 "Manage family" | M1 Family (then M2 member, M3 your sharing, Add a person sheet F2, M4 invite sent) | Done |
| Bell (unread count) | H5 Notifications | Done |
| Profile button | H1b drawer (and drawer "nothing linked") | Done |
| ‹ › next to the month | Previous / next week in the strip | Done (past day state) |
| Month name "December" | H8 Pick a day (calendar sheet), 120 days back | Done |
| Past day in the strip | Past day state (Mon Dec 7) | Done |
| Future day in the strip | Future day state (Wed Dec 9): plan list, no check-in | Done |
| Tonight photo / meal name | P2 Meal detail ("why this meal") | Done |
| Start cooking | P7 Cook mode | Done |
| "Fits all 4" avatars | Not tappable (information) | n/a |
| Check-in tick (Breakfast..Dinner) | Tap = toggle eaten. Tap an already-planned meal later in the day = H9 check-in sheet (ate it / part / something else / skipped, who ate) | Done |
| Plan tonight (no dinner planned) | P5 Replace / "Your pick" search | Done |
| Up next row | P2 Meal detail | Done |
| Up next "Add" | Row line says "Added to Thursday lunch" and the button becomes Undo (H1 suggestion added) | Done |
| Your table today: a person | Member health twin (their day, metrics, lab-based targets) | Later: Progress and health (M2 is the manage page, not the twin) |
| This week rings | Progress tab | Later: Progress |
| "+" in an empty ring (no device) | H6 Health connect | Done |
| "Add a lab report" (no lab) | H6 Health connect, lab first | Done |
| Joyful Bites row | Joyful Bites | Done: J1 Pick a craving (then J2 picks for a mood or search, J3 loading, J4 result, J5 logged) |
| Urgent alert: Call 911 / Call clinician | Phone dialer | System |
| Urgent alert: × | Hides the card for this reading | Done |
| Tab bar, Scan, Ask ✦ | Their modules | Later |

## Linked screens
| Screen | Tappable | Goes to | Status |
|---|---|---|---|
| H1b drawer | Family & sharing → M1 Family (done). Health profile, Edit details, Privacy & data, Sources, Account | Later: profile, settings | Partly done |
| H1b drawer | Notifications | H7 Notification settings | Done |
| H1b drawer | Health connect | H6 | Done |
| H1b drawer | Sign out | System alert "Sign out of LifeTwin?" Cancel / Sign out | Dev note |
| H5 Notifications | Jordan joined → M1 Family; Tonight → P2 Meal detail; Test due → H6 | Done |
| H5 Notifications | Weekly brief / Lab saved | Progress brief / Lab values | Later: Progress and health |
| H6 Health connect | Upload report / Add new report | Lab upload and confirm flow | Later: Progress and health |
| H6 Health connect | Connect Apple Health / WHOOP | iOS Health permission / WHOOP web sign-in | System |
| H6 Health connect | Disconnect | H6b Disconnect sheet (keep or delete synced data) | Done |
| H6 Health connect | Try again (WHOOP error) | WHOOP sign-in again | System |

| H11 offline | Try again | Reloads Home; stays on H11 if still offline | Done |
| Urgent alert card body | H12 Urgent (Ray): reading, 911 symptoms, if Ray feels fine, Call 911 / Call clinician / Measure again, Sources | Done |
| H12 Sources link | Sources screen | Later: Safety |
| H12 Measure again | Opens the reading log for Ray | Later: Progress |
| Push notifications | H13 lock screen: no health values in the text | Done |

## Joyful Bites and Family taps
| Screen | Tappable | Goes to | Status |
|---|---|---|---|
| J1, J2 | Avatar row A J M R | Switches the person in place (no sheet); "+N" opens H10 when the family has more than 4 | Done |
| J1 | Mood tile / typed search | J2 Picks | Done |
| J1, J2 | Dish / pick row | J3 loading → J4 result | Done |
| J4 | Log it | Logged state (J5 shows it for Maya) | Done |
| J4 | Log the twist instead | Logs the twist, same logged state | Done |
| M1 | Alex row | M3 You (sharing) | Done |
| M1 | Jordan / Ray row | Same template as M3, read-only sharing (their own choice) | Template |
| M1 | Maya row | M2 Maya | Done |
| M1 | Add a person | Onboarding sheet F2 (446:479) | Done |
| M2, M3 | Edit allergies / Foods to avoid | Allergy edit sheet | MISSING |
| M2 | Remove Maya from family | Confirm sheet | MISSING |
| M3 | Clinician PDF export, access log (brief §6.9) | Not on the screen yet | MISSING |
| M2, M3 | Full health profile (brief §6.10, §8, ~35 fields) | Progressive profile editor | Later: profile module (needs an entry row on M2/M3) |
| M4 | Resend | Row line says "Invite sent again" | Dev note |

## Still pointing to later modules (not misses)
Member health twin (Progress and health), Progress (rings, brief), lab upload + confirm (Progress and health), drawer items Health profile / Edit details / Privacy & data / Sources / Account (Family, profile, settings), Scan, Ask.
