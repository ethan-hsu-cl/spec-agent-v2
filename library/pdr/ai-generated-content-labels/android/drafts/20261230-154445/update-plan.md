# Update plan — pdr/ai-generated-content-labels / android: approved v1 → draft 20261230-154445
## Spec files
- Unchanged: PM-Labels.txt. The rules text in Figma matches it word for word.
- New reading: the PM Figma page itself (REQ-019), with exact positions of every label.
## Requirement changes
R-018 (REQ-020): inspect every Opening Intro served at test time. Every other rule keeps its wording; rows that applied the wrong rule now cite the right one.
## Case changes
- New (5):
  - TC-164 (R-001, R-004, R-006, R-009, R-019): Figma 44:5109 is named 「Demo（第一次進入）」: the sheet opens on first entry, which no row covered.
  - TC-165 (R-001, R-003, R-016): Figma 49:21230 draws this chip-only list; no row covered it.
  - TC-161 (R-004, R-006, R-012): Figma 31:11451 and 31:11543 draw the full-bleed preview (12, 96); TC-035 covered only one large preview.
  - TC-162 (R-001, R-003, R-005): Figma 19:4614 draws the Reel Creator list; no row covered it.
  - TC-163 (R-001, R-004, R-006, R-008): Figma 19:4651 draws the Reel Creator template preview; no row covered it.
- Modified (9):
  - TC-072: covers every Opening Intro served, not one campaign (REQ-020).
  - TC-002: Figma 11:6967 draws the tag 4 below the nav (12, 64), which is R-012, not 12 from the image top.
  - TC-024: Figma 49:19389 has no section title: the line sits under the tabs, 8 above the content (R-016), not 2 below a title.
  - TC-028: Same AI Art layout as TC-024: the line follows R-016.
  - TC-035: Figma 2:2070 gives the square preview an exact inset (12, 12); the full-bleed preview is now TC-161.
  - TC-037: Figma 9:2760 draws one titled section, 「AI Creation」, not two groups.
  - TC-056: Figma 11:3936 gives the exact inset (8, 8).
  - TC-060: Figma 11:4928 gives the exact position (12, 96).
  - TC-061: Figma 11:5129 gives the exact position (12, 96).
- Removed (1): TC-073, merged into TC-072 (REQ-020).
- Unchanged: 106
## Found by the analysis
- Step 8: no newer rule. Screens the first read missed are the new rows above.
- Step 10: 10 board groups, no flow arrows. Controls are traced in control-trace.json.
## Not added (value check)
- Page 「draft」 (81:12156): rejected alternatives, not spec.
- 「New VIP Benefits」 carousel (46:13327): drawn only for iOS, so it is in the iOS table (TC-166).
## Questions for PM
- Q-3 [PM] The text rule puts More / View more on the title row, but Figma draws it beside the disclosure line in Video Edit by Chat (「Try with inspirations」, also in the rules page’s own example), Image to Video (「Select a Template」) and AI Mini Drama (「Start from a template」), and between the two lines in 「Storyboard Result」. Which position is correct? The cases keep the text rule until this is answered.
- Q-4 [PM] In the Android subscription page (IAP_Android) the top hero image and the 「Video Enhancer」 and 「Auto Caption」 cards have no AI tag, while the iOS heroes and the other AI cards do. Are these images not AI-generated, or are their tags missing from the drawing? The cases keep the hero’s tag until this is answered.
## Questions for you
None.
