# Update plan — pdr/ai-generated-content-labels / ios: approved v2 → draft 20261230-163706
## Spec files
- Unchanged: PM-Labels.txt and the PM Figma page.
## Requirement changes
- R-020 (REQ-021, REQ-022, REQ-023): Timeline is no longer excluded on iOS. Talking Avatar, Image to Video and AI Art open a Demo page from the editor’s AI Magic menu, the other six items do not; AI Mini Drama is not supported on iOS 16.9.5.
- R-021 (REQ-022): Text to Image and the 「Create with Veo3.1」 card open with no Demo page.
## Case changes
- New (7), all Demo pages seen on iPhone 15 Pro, 16.9.0 (190090):
  - TC-167 (R-019): AI Magic › Video Quick Actions
  - TC-168 (R-019): AI Magic › Video Object Removal
  - TC-169 (R-019): Home › Video Object Removal
  - TC-170 (R-019): Home › Video Quick Actions
  - TC-171 (R-019, R-020): editor › AI Magic › Talking Avatar
  - TC-172 (R-019, R-020): editor › AI Magic › Image to Video
  - TC-173 (R-019, R-020): editor › AI Magic › AI Art
- Modified (20):
  - TC-160: no Demo page, opens 「Add Media」; moved to Direct tool entry, P1 → P2.
  - TC-077: no Demo page; sign-in needed first.
  - TC-039, TC-040, TC-041, TC-042, TC-043, TC-044, TC-045, TC-046, TC-047, TC-048, TC-049, TC-050, TC-051, TC-052, TC-053, TC-054, TC-081, TC-151: note only, not applicable on iOS 16.9.5.
- Removed (0)
- Unchanged: 101
## Found by the analysis
- No new spec reading. The changes come from REQ-021, REQ-022 and REQ-023.
- Checked on the iPhone (REQ-023): the 9 items of the editor’s AI Magic menu. The Audio, Effects and clip toolbars were not checked.
## Not added (value check)
- Home cards Clean Up Video, Describe & Edit and Text To Video open Demo pages already covered (TC-169, TC-159, TC-152); TC-092 walks the cards.
## Questions for PM
Q-1, Q-2 and Q-3 are unchanged and unsent.
## Questions for you
None.
