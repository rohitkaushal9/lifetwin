# Client Figma comments (left about 10 Dec), sorted

Shared by Rohit as screenshots. These come from Rohit's copy of the file, not from qvH53SF8CMtOV3EklOPoGp.

## Onboarding, A. Entry

| # | Screen | Who | Comment | Group | Action |
|---|---|---|---|---|---|
| 1 | A0 Opening (splash) | Gowtham | "I don't think this screen is needed." | Quick fix | Remove the designed splash. Android and iOS show the app icon at launch anyway, so we only hand off the icon and background colour as a spec. |
| 2 | A1 Welcome 1, 2, 3 (flat version) | Gowtham | "Since we are going with the videos to get started, this screen may not be needed" | Quick fix | Remove the 3 welcome slides. |
| 3 | A1 Welcome 1, 2, 3 (cards version) | Gowtham | Same comment on each | Quick fix | Remove. That is 6 welcome screens gone in total. |
| 4 | A2 Get started, cinematic video (dark, warm) | Gowtham | "the second video and it's color is better than this" | Direction | Drop the dark cinematic version. |
| 5 | A2 Get started, photo (bright, natural light, headline "One plan for everyone at your table") | Gowtham | "this is better than the other video and should be the starting screen" | Direction | This becomes the first screen of the app: bright, natural colour. It is a still photo today, so we need a video in the same look (Q1). |
| 6 | A2 Get started, photo | Anusha | "Can we please remove the container box around the buttons and keep it consistent?" | Quick fix | Remove the glass box behind the buttons. Buttons sit directly on the video with the same style as the rest of the app. Check every screen for the same box (Q2). |
| 7 | A3 See how it works (Carter sample family) | none | No comment | Keep | |

## Result for Onboarding entry
- The app opens directly on the bright Get started screen.
- Get started leads into setup. "See how it works" opens the sample family.
- The entry goes from 10 screens to 2: Get started and the sample family.

## Questions for the client
- Q1: Should the starting screen be a looping video in the bright look, or is the still photo fine? We recommend a short video, since he chose the video direction on 7 Dec.
- Q2: "Keep it consistent": does that mean the button style across all screens, or only removing the box? We read it as using one button style everywhere, with no extra container.

## New team member
- Anusha is now commenting alongside Gowtham.

## Onboarding, B. Questions (N1 to N3)

| # | Screen | Comment | Action (done 10 Dec) |
|---|---|---|---|
| 8 | N1 About you | "good to go" | No change. |
| 9 | N1b Your background (sheet) | "good to go but remove the description under the main heading" | Removed "Some health risks differ..." and tightened the sheet by 48 px. |
| 10 | N1 birthday picker | "good to go" | No change. |
| 11 | N2 Your body | "change this icon but the rest is good to go" | Replaced the runner with an outline footprints icon, 1.5 px, matching the N3 icons. |
| 12 | N2 Your body | "we can remove this line" (the line "Your answers stay on this phone until you create an account.") | Removed it from all 13 onboarding screens that had it, including C1, to stay consistent. |
| 13 | N2 height picker | "good to go" | Footprints icon here too. |
| 14 | N2 typing weight | "change the icon" | Footprints icon. |
| 15 | N3 What matters most (photos vs icons) | "the next screen with the icons is better than this" | Kept the icons version (renamed "N3 What matters most"). The photo version is in the Archive. |

Note: N4 and N5 also have photo and icon versions. We are waiting for his comments on those before choosing.

## Onboarding N3 to Sign in, Family, Health data (batch 3)

| # | Screen | Who | Comment | Action (done 10 Dec) |
|---|---|---|---|---|
| 16 | N3 What matters most | Gowtham | "better but change the icons, colourful if possible" (sent a reference with a green look and coloured icons) | Each goal now has its own colour: a tinted badge with a duotone 1.5 px icon (amber, teal, rose, blue, green, violet, rust, pink). |
| 17 | N4 photos vs icons | Gowtham | "the next screen with the icons is better" | Kept the icons version. The photo version is in the Archive. |
| 18 | N4 icons | Gowtham | "change the icons, colourful; also give an option to add the preference" | Coloured icons as on N3, plus a dashed "Add your own" tile. |
| 19 | C1 Building your plan | Gowtham | "no need to show the allergy checks" | Removed the allergy row and centred the content. |
| 20 | C4 Plan taking longer | Gowtham | "the previous screen is better than this" | Moved to the Archive. Q3: the app still needs a state for when plan building fails. |
| 21 | N6 Your plan is ready | Gowtham | "this screen is not needed here" | Moved to the Archive. The flow is now C1 Building, then D1 Create account. |
| 22 | D1 Create account, D4 Check your email | Gowtham | "good to go" | No change. |
| 23 | D2 Sign in | Gowtham | "logo looks different here" | Replaced it with the brand app icon from the splash (bold Smiling ü) on D2 and the D3 background. |
| 24 | D2 Sign in | Gowtham | "no need to mention this week's plan" | Removed the subtitle on D2, D2 typing and the D3 background. |
| 25 | D2 Sign in | Anusha | Apple and Google should come first | Apple and Google now sit at the top, then "or", then email and password. The order now matches D1. |
| 26 | D3 Reset password, email sent | Gowtham | "good to go" | No change. |
| 27 | D2 Sign in | Anusha | Add missing states: wrong password, "Signing in…" | New: "D2 Sign in / wrong password" (red field and inline message) and "D2 Sign in / signing in" (spinner, rest of the screen dimmed). |
| 28 | F1 Who's at your table | Gowtham | Other profiles can be added after login; the next 3 screens belong in the profile section | F1, F2 and F3 moved to a new section "Orange / Profile / Family". Onboarding now ends at account creation. |
| 29 | F1 foods and avoid | Gowtham | If these are for Alex, no need to show them again (they can be changed in the profile) | Follows from #28. When we redo Profile, F1 will only list people, not Alex's foods again. |
| 30 | F2 Add a person | Anusha | Add a mockup for Invite by email | New: "F2 Add a person / invite by email (sheet)" with name, email, role and a "Send invite" button. |
| 31 | H6 Health data | Anusha | Need a follow-up screen showing the uploaded records | New: "H7 Lab reports (uploaded)". The latest report shows each confirmed value and its range, followed by earlier reports. |

Still open: N5 allergies has photo and icon versions but no comment yet. We expect icons, to match N3 and N4.

## Home (H1 Home / Alex, H2 first day), batch 4. Biggest change so far

| # | Where | Comment (Gowtham) | What it means |
|---|---|---|---|
| 32 | H1, top | After login we need a landing screen that shows every option the app has. Reference: a green app with a greeting, a hero food image with a score ring (59), a tip, a metric row, then a grid of feature tiles (Meal plan, Stock and shop, Scan, Health connect, Progress, Joyful Bites). | Home becomes a hub: today's score, then one tile per module. |
| 33 | H1 week strip | The calendar and date picker here and on later screens are fixed and look very basic. | Replace the 7-day pill strip everywhere with a better date control. |
| 34 | Your table today | The four profile colours are too odd. | New person palette for Alex, Jordan, Maya and Ray. |
| 35 | H1 and H2 | The overall screen looks too clumsy. | Too many cards and sizes, so it needs a calmer hierarchy. |
| 36 | H1 bottom | Everything after this screen is not good. Use the reference (soft pastel gradient, "Sync your device", "Choose your perfect session") for font style and size across the app. Consider different ways to scroll, go next and show values. | App-wide type change: lighter and smaller. Use carousels, sliders and segmented values instead of stacked cards. |
| 37 | Tab bar | We asked for these to be transparent, and they need better icons. | Glass tab bar and a new icon set. |
| 38 | Up next | For spacing, scores and trends, see 2 references: a blue gradient with a big "0 / 1000" score and small nutrient cards, and a green Lifesum-style screen with macro bars and meal rows with +. | Score and macro display patterns. |
| 39 | Your table today | For images and icons, see the reference: "Your Smart Food Analyzer", with fresh fruit splash photos and glass panels. | Food photos as hero objects with glass UI on top. |

Note: the client is now asking for a score and trends, which overrides our earlier "no dashboard stat cards" rule for this app. We still keep it calm: one hero score, not a wall of meters.

## Rohit's decisions on batch 4 (10 Dec)
- Design one new Home first and send only that to Gowtham. Roll out to the other modules after he approves.
- Switch the app font to a clean sans (Inter in Figma, SF Pro on iOS), lighter: headings 24 to 28 px, medium weight.
- New person colours are soft pastels: light tinted circles with dark initials (peach, sky, lilac, mint).
