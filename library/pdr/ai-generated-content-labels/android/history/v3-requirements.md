# AI-Generated Content Labels — requirements (android)
Spec: PM-Labels.txt · [AI 標註規範 Rules](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=87-7364) · PM only, no separate Design or MX supplied.
Scope: UI and functional checks. No MUI. Compare design units after scaling each capture to the matching Figma frame width. Do not use raw device pixels. Use existing generated results and preconfigured store regions. No purchase or generation is required.
The first read used the browser (REQ-005). REQ-019 read the page through the Figma MCP on 2026-12-30: exact label positions, 10 board groups and every control. The page draws no flow arrow.

## AI labels
- R-001 [PM:pm-labels] Disclose AI images, videos, examples and demos in the app. [Req: REQ-001]
- R-002 [PM:pm-labels] [Req: REQ-006] Exempt only the original personal upload from AI disclosure. Product-provided AI templates retain their applicable label on the same screen.
- R-003 [PM:pm-labels] Mark each AI list, row or grid once with 「AI-generated content」 and omit thumbnail tags.
- R-004 [PM:pm-labels] Mark each large generated preview, demo, main visual or individual promotional card with the AI tag only. [Req: REQ-025] The Android subscription hero and its 「Video Enhancer」 and 「Auto Caption」 cards need the tag even though Figma draws them without it.
- R-005 [PM:pm-labels] Place the disclosure 2 units below its section or page title.
- R-006 [PM:pm-labels] Use the same 24 × 16 AI component throughout.
- R-007 [PM:pm-labels] Prefer upper left, then lower left, then upper right. Move only when artwork text or UI obstructs the preceding corner.
- R-008 [PM:pm-labels] Inset a full-width single image tag by 12 from the image edges.
- R-009 [PM:pm-labels] Inset a single image tag by 8 when both sides have margins.
- R-010 [PM:pm-labels] Use a 6-unit inset for two independent tagged cards per row.
- R-011 [PM:pm-labels] Use a 4-unit inset for at least three independent tagged cards per row, including horizontal scrolling.
- R-012 [PM:pm-labels] On a full-bleed visual behind navigation or status UI, place the tag 12 from the left edge and 4 below the nav block.
- R-013 [PM:pm-labels] On a hero banner, align the tag lower left with left inset 12 and its bottom 12 above the caption.
- R-014 [PM:pm-labels] Label only the hero on Launcher. Leave every lower list unlabeled.
- R-015 [PM:pm-labels] Align More and View more with the title on the same row.
- R-016 [PM:pm-labels] When only category tabs or chips precede the collection, place the disclosure below them and 8 above the content.
- R-017 [PM:pm-labels] Use 「AI-generated content」 in Label/Large_01_R with Text/Secondary_2.

- R-018 [PM:pm-labels] [Req: REQ-007] [Req: REQ-020] Check the launch sequence separately for the GDPR welcome visual and each applicable Opening Intro. Each AI visual carries its own tag only while visible. The served Intros change at any time, so inspect every one served at test time.
- R-019 [Req: REQ-007] [Req: REQ-008] Every feature Demo page needs disclosure, including non-AI tools. For a large visual apply the single AI tag. A template preview does not cover a tool demo.
- R-020 [Req: REQ-008] [Req: REQ-010] Walk all feature shortcuts and cards on Launcher (Home) and the AI Magic tab. Exclude Timeline including its AI Magic toolbar. Review all slides of each existing Demo.
- R-021 [Req: REQ-009] [Req: REQ-010] Record entry and screen title separately. Distinguish automatic Demo pages, manually opened help videos and direct entry. Check each large example for its own label and verify that it leaves with the example.

## Open questions
- Q-1 [PM] If all three candidate corners are obstructed in a single AI preview, should the artwork be replaced or is there another approved placement?
- Q-2 [PM] For a non-Launcher list mixing personal uploads and generated examples, should AI items be grouped separately or should the app use a different disclosure?
- Q-3 [PM] (iOS and Android) The text rule puts 「More / View more」 on the same row as the section title, but Figma draws it beside the 「AI-generated content」 line in Video Edit by Chat (「Try with inspirations」, also the example on the rules page), Image to Video (「Select a Template」) and AI Mini Drama (「Start from a template」), and between the title and that line in AI Mini Drama (「Storyboard Result」). Which position is correct, and does it apply to every section or is 「Storyboard Result」 an exception? Figma: https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=0-1

### Request ledger coverage
| Ledger entry | Requirements |
|---|---|
| REQ-001 | R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013, R-014, R-015, R-016, R-017 |
| REQ-006 | R-002, R-003, R-004, R-005 |
| REQ-007 | R-018, R-019 |
| REQ-008 | R-003, R-004, R-006, R-019, R-020 |
| REQ-009 | R-019, R-020, R-021 |
| REQ-010 | R-020, R-021 |
| REQ-019 | R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-012, R-016, R-018, R-019 |
| REQ-020 | R-018 |
| REQ-025 | R-004 |

### Rule coverage
| Requirement | Cases |
|---|---|
| R-001 | TC-001, TC-002, TC-003, TC-072, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-164, TC-083, TC-088, TC-157, TC-158, TC-012, TC-014, TC-024, TC-025, TC-026, TC-165, TC-027, TC-162, TC-163 |
| R-002 | TC-016, TC-020, TC-023, TC-028, TC-029, TC-030, TC-031 |
| R-003 | TC-092, TC-093, TC-012, TC-013, TC-014, TC-015, TC-016, TC-017, TC-019, TC-020, TC-021, TC-022, TC-023, TC-024, TC-025, TC-026, TC-165, TC-027, TC-028, TC-029, TC-030, TC-031, TC-032, TC-033, TC-034, TC-036, TC-037, TC-162, TC-039, TC-041, TC-042, TC-043, TC-044, TC-046, TC-047, TC-048, TC-050, TC-052, TC-053, TC-055 |
| R-004 | TC-001, TC-002, TC-003, TC-072, TC-074, TC-092, TC-093, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-006, TC-091, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-164, TC-083, TC-088, TC-157, TC-158, TC-077, TC-089, TC-007, TC-035, TC-161, TC-163, TC-038, TC-045, TC-049, TC-054, TC-056, TC-057, TC-058, TC-174, TC-059, TC-060, TC-061, TC-062, TC-063, TC-064, TC-065, TC-066, TC-067, TC-068, TC-069 |
| R-005 | TC-012, TC-014, TC-016, TC-017, TC-019, TC-021, TC-022, TC-023, TC-025, TC-026, TC-027, TC-029, TC-030, TC-031, TC-037, TC-162, TC-039, TC-041, TC-042, TC-043, TC-044, TC-046, TC-047, TC-048, TC-050, TC-052, TC-053, TC-055 |
| R-006 | TC-001, TC-002, TC-003, TC-072, TC-092, TC-093, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-164, TC-083, TC-088, TC-157, TC-158, TC-077, TC-089, TC-007, TC-035, TC-161, TC-163, TC-038, TC-045, TC-049, TC-054, TC-056, TC-057, TC-058, TC-174, TC-059, TC-060, TC-061, TC-062, TC-063, TC-064, TC-065, TC-066, TC-067, TC-068, TC-069 |
| R-007 | TC-072, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-006, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-083, TC-088, TC-157, TC-158, TC-056, TC-065, TC-066, TC-067, TC-068, TC-069 |
| R-008 | TC-001, TC-072, TC-035, TC-163, TC-054 |
| R-009 | TC-003, TC-072, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-164, TC-083, TC-088, TC-157, TC-158, TC-045, TC-049, TC-056, TC-059 |
| R-010 | TC-062 |
| R-011 | TC-058, TC-174, TC-063, TC-064 |
| R-012 | TC-002, TC-072, TC-161, TC-057, TC-060, TC-061 |
| R-013 | TC-007, TC-011 |
| R-014 | TC-007, TC-008, TC-009, TC-010, TC-011 |
| R-015 | TC-018, TC-040, TC-051 |
| R-016 | TC-024, TC-165, TC-028, TC-032, TC-033, TC-034, TC-036 |
| R-017 | TC-070, TC-071 |
| R-018 | TC-001, TC-002, TC-003, TC-072, TC-074 |
| R-019 | TC-092, TC-093, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-006, TC-091, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-164, TC-083, TC-088, TC-157, TC-158, TC-077, TC-089 |
| R-020 | TC-092, TC-093 |
| R-021 | TC-092, TC-093, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-006, TC-091, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-083, TC-088, TC-157, TC-158, TC-077, TC-089 |

### Hidden clauses

| Requirement | Hidden clause | Observed through | Rows |
|---|---|---|---|
| R-002 | Keep personal uploads free of AI disclosures. | Visible label and layout | TC-016, TC-020, TC-023, TC-028, TC-029, TC-030, TC-031 |
| R-003 | Mark each AI list, row or grid once with 「AI-generated content」 and omit thumbnail tags. | Visible label and layout | TC-092, TC-093, TC-012, TC-013, TC-014, TC-015, TC-016, TC-017, TC-019, TC-020, TC-021, TC-022, TC-023, TC-024, TC-025, TC-026, TC-165, TC-027, TC-028, TC-029, TC-030, TC-031, TC-032, TC-033, TC-034, TC-036, TC-037, TC-162, TC-039, TC-041, TC-042, TC-043, TC-044, TC-046, TC-047, TC-048, TC-050, TC-052, TC-053, TC-055 |
| R-007 | Prefer upper left, then lower left, then upper right. Move only when artwork text or UI obstructs the preceding corner. | Visible label and layout | TC-072, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-005, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-004, TC-006, TC-146, TC-147, TC-148, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-156, TC-105, TC-106, TC-107, TC-159, TC-160, TC-083, TC-088, TC-157, TC-158, TC-056, TC-065, TC-066, TC-067, TC-068, TC-069 |
| R-012 | On a full-bleed visual behind navigation or status UI, place the tag 12 from the left edge and 4 below the nav block. | Visible label and layout | TC-002, TC-072, TC-161, TC-057, TC-060, TC-061 |
| R-013 | On a hero banner, align the tag lower left with left inset 12 and its bottom 12 above the caption. | Visible label and layout | TC-007, TC-011 |
| R-014 | Label only the hero on Launcher. Leave every lower list unlabeled. | Visible label and layout | TC-007, TC-008, TC-009, TC-010, TC-011 |
| R-015 | Align More and View more with the title on the same row. | Visible label and layout | TC-018, TC-040, TC-051 |
| R-016 | When only category tabs or chips precede the collection, place the disclosure below them and 8 above the content. | Visible label and layout | TC-024, TC-165, TC-028, TC-032, TC-033, TC-034, TC-036 |

### Variants

| Requirement | Variant | Rows |
|---|---|---|
| R-001, R-004, R-006, R-008, R-018 | GDPR welcome — 1. Launch PowerDirector. 2. Inspect 「Welcome to PowerDirector」 before tapping 「Get Started」. | TC-001 |
| R-001, R-004, R-006, R-012, R-018 | Opening Intro — 1. Launch PowerDirector from the app icon. 2. Complete the welcome screen if shown. 3. Inspect the edge-to-edge before/after visual on Opening Intro before continuing. | TC-002 |
| R-001, R-004, R-006, R-009, R-018 | Opening Intro — 1. Launch PowerDirector from the app icon. 2. Complete the welcome screen if shown. 3. Inspect the inset before/after visual on Opening Intro before continuing. | TC-003 |
| R-001, R-004, R-006, R-007, R-008, R-009, R-012, R-018 | Opening Intro — 1. Start PowerDirector with the app closed. 2. Inspect every page, card and video of each Opening Intro that appears. 3. Record the name of each Intro. 4. Close the app. 5. Repeat steps 1 to 4 until the Intros start repeating and no new one appears. | TC-072 |
| R-004, R-018 | Opening Intro — 1. Dismiss or finish Opening Intro. 2. Inspect the area previously occupied by its tag on the next screen. | TC-074 |
| R-003, R-004, R-006, R-019, R-020, R-021 | Demo coverage by entry — 1. Inspect both shortcut pages, the top shortcuts, hero and AI-Powered Creation cards. 2. Open each feature and watch every available Demo slide. 3. Record automatic demos, direct destinations and manually opened tutorials separately. | TC-092 |
| R-003, R-004, R-006, R-019, R-020, R-021 | Demo coverage by entry — 1. Inspect all categories in the AI Magic tab. 2. Open each feature and watch every available Demo slide. 3. Record automatic demos, direct destinations and manually opened tutorials separately. | TC-093 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Image to Video. 2. Watch the 「Image to Video」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-075 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Character Motion Swap. 2. Watch the 「Character Motion Swap」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-087 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Mini Drama. 2. Watch the 「AI Mini Drama」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-081 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Video Edit by Chat. 2. Watch the 「Video Edit by Chat」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-079 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Text to Video. 2. Watch the 「Text to Video」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-076 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Art. 2. Watch the 「AI Art」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-078 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Music Generator. 2. Watch the 「AI Music Generator」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-090 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Anime Video. 2. Switch from 「Vivid」 to 「Subtle」 and back before tapping 「Try It Now」. | TC-005 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Anime. 2. Watch the 「AI Anime」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-140 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Cartoon. 2. Watch the 「AI Cartoon」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-084 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Sketch. 2. Watch the 「AI Sketch」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-085 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › HQ Audio Denoise. 2. Watch the 「HQ Audio Denoise」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-141 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Voice Changer. 2. Watch the 「AI Voice Changer」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-142 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Speech Enhancer. 2. Watch the 「Speech Enhancer」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-143 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Super Slow Motion. 2. Watch the 「Super Slow Motion」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-144 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › Replace Background. 2. Watch the 「AI Smart Cutout」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-145 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Video Enhance. 2. Watch the 「AI Video Enhance」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-004 |
| R-004, R-007, R-019, R-021 | AI Magic demos — Watch the AI Video Enhance demo through one full playback. | TC-006 |
| R-004, R-019, R-021 | AI Magic demos — 1. Tap 「Try It Now」. 2. Inspect the destination before choosing media. | TC-091 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | AI Magic demos — 1. Open AI Magic › AI Video Upscaler. 2. Watch the 「AI Video Upscaler」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-146 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Video Edit by Chat. 2. Watch the 「Video Edit by Chat」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-147 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › AI Video Enhance. 2. Watch the 「AI Video Enhance」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-148 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Image to Video. 2. Watch the 「Image to Video」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-149 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Character Motion Swap. 2. Watch the 「Character Motion Swap」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-150 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › AI Mini Drama. 2. Watch the 「AI Mini Drama」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-151 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › AI Video Upscaler. 2. Watch the 「AI Video Upscaler」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-108 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Text To Video. 2. Watch the 「Text to Video」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-152 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Auto Captions. 2. Watch the 「Auto Captions」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-153 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Auto Edit. 2. Watch the 「Auto Edit」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-104 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Replace BG. 2. Watch the 「AI Smart Cutout」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-154 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Fix Shake. 2. Watch the 「Fix Shake」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-155 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › AI Anime Video. 2. Switch from 「Vivid」 to 「Subtle」 and back before tapping 「Try It Now」. | TC-156 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Adjust Speed. 2. Watch the 「Speed Change」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-105 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Facial Mosaic. 2. Watch the 「Facial Mosaic」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-106 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › Voice Changer. 2. Watch the 「AI Voice Changer」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-107 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › AI-Powered Creation › Describe & Edit. 2. Watch the 「Video Edit by Chat」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-159 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Home shortcut demos — 1. Open Home › AI-Powered Creation › Create with Veo3.1. 2. Watch the 「Image to Video」 preview above 「Try It Now」. 3. Go back without selecting media. | TC-160 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Help videos — 1. Open AI Magic › Reel Creator. 2. Tap the question mark at the top. 3. Watch 「What is Reel Creator?」. 4. Close the tutorial. | TC-083 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Help videos — 1. Open AI Magic › AI Storytelling. 2. Tap the question mark at the top. 3. Watch 「How to use AI Storytelling?」. 4. Close the tutorial. | TC-088 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Help videos — 1. Open Home › Reel Creator. 2. Tap the question mark at the top. 3. Watch 「What is Reel Creator?」. 4. Close the tutorial. | TC-157 |
| R-001, R-004, R-006, R-007, R-009, R-019, R-021 | Help videos — 1. Open Home › AI Storytelling. 2. Tap the question mark at the top. 3. Watch 「How to use AI Storytelling?」. 4. Close the tutorial. | TC-158 |
| R-004, R-006, R-019, R-021 | Direct tool entry — 1. Open AI Magic › Text to Image. 2. Inspect 「Model」 for a leftover preview tag. 3. Return without generating or exporting. | TC-077 |
| R-004, R-006, R-019, R-021 | Direct tool entry — 1. Open Home (page 2) › Photo Enhance. 2. Inspect 「Add Media」 for a leftover preview tag. 3. Return without generating or exporting. | TC-089 |
| R-004, R-006, R-013, R-014 | Launcher — Inspect the banner above the Home shortcuts. | TC-007 |
| R-014 | Launcher — Scroll to What’s Trending below the banner. | TC-008 |
| R-014 | Launcher — Scroll to More Drama Creator below the banner. | TC-009 |
| R-014 | Launcher — Scroll to the remaining Home lists below the banner. | TC-010 |
| R-013, R-014 | Launcher — 1. Scroll past the banner. 2. Return to the top of Home. | TC-011 |
| R-001, R-003, R-005 | Text to Video and Text to Image — Open Text to Video from AI Magic and locate 「Inspirations」. | TC-012 |
| R-003 | Text to Video and Text to Image — Scroll the Text to Video examples to reveal more items. | TC-013 |
| R-001, R-003, R-005 | Text to Video and Text to Image — Open Text to Image from AI Magic and locate 「Inspirations」. | TC-014 |
| R-003 | Text to Video and Text to Image — Scroll the Text to Image examples to reveal more items. | TC-015 |
| R-002, R-003, R-005 | Video Edit by Chat — 1. Select a personal clip as the source in Video Edit by Chat. 2. Compare the unmodified input preview with the built-in Try with inspirations below it. | TC-016 |
| R-003, R-005 | Video Edit by Chat — Inspect 「Try with inspirations」 below the prompt. | TC-017 |
| R-015 | Video Edit by Chat — Compare 「More」 with the section title and the disclosure. | TC-018 |
| R-003, R-005 | Video Edit by Chat — Tap 「More」 beside 「Try with inspirations」. | TC-019 |
| R-002, R-003 | Video Edit by Chat — Close the sheet using its X. | TC-020 |
| R-003, R-005 | AI Style — Open 「AI Style」 for the selected clip. | TC-021 |
| R-003, R-005 | AI Style — 1. Open AI Style. 2. Switch from Trending to AI Anime. | TC-022 |
| R-002, R-003, R-005 | AI Style — 1. Select a personal clip as the source in AI Style. 2. Compare the unmodified input preview with the built-in style presets below it. | TC-023 |
| R-001, R-003, R-016 | AI creation tools — 1. Inspect the tabs, the disclosure and all visible style thumbnails in AI Art. 2. Switch from Female to Male. | TC-024 |
| R-001, R-003, R-005 | AI creation tools — Inspect the title and all visible inspiration thumbnails in Image to Video › Custom. | TC-025 |
| R-001, R-003, R-005 | AI creation tools — Inspect the title and all visible template thumbnails in Image to Video › Template. | TC-026 |
| R-001, R-003, R-005 | AI creation tools — Inspect the title and all visible avatar thumbnails in Talking Avatar. | TC-027 |
| R-002, R-003, R-016 | AI creation tools — 1. Select a personal photo as the source in AI Art. 2. Compare the unmodified input preview with the built-in style templates below it. | TC-028 |
| R-002, R-003, R-005 | AI creation tools — 1. Select a personal photo as the source in Image to Video › Custom. 2. Compare the unmodified input preview with the built-in inspirations below it. | TC-029 |
| R-002, R-003, R-005 | AI creation tools — 1. Select a personal photo as the source in Image to Video › Template. 2. Compare the unmodified input preview with the built-in video templates below it. | TC-030 |
| R-002, R-003, R-005 | AI creation tools — 1. Select a personal photo as the source in Talking Avatar. 2. Compare the unmodified input preview with the built-in avatar templates below it. | TC-031 |
| R-003, R-016 | Templates and previews — Open the Hot category and inspect the first grid row. | TC-032 |
| R-003, R-016 | Templates and previews — Switch from Hot to Fantasy. | TC-033 |
| R-003, R-016 | Templates and previews — Scroll down the grid and return to its first item. | TC-034 |
| R-004, R-006, R-008 | Templates and previews — Open the template and inspect its square preview. | TC-035 |
| R-003, R-016 | Templates and previews — Use Android Back to dismiss the preview. | TC-036 |
| R-003, R-005 | Templates and previews — Inspect 「AI Creation」 and every other titled group of generated examples on AI Magic. | TC-037 |
| R-004, R-006 | Templates and previews — Open the selected Image to Video template preview. | TC-038 |
| R-003, R-005 | AI Mini Drama — Inspect 「Start from a template」. | TC-039 |
| R-015 | AI Mini Drama — Compare the More action with the heading. | TC-040 |
| R-003, R-005 | AI Mini Drama — Locate the 「Office Romance」 row. | TC-041 |
| R-003, R-005 | AI Mini Drama — Locate the 「Fantasy World」 row. | TC-042 |
| R-003, R-005 | AI Mini Drama — Locate the 「Urban Romance」 row. | TC-043 |
| R-003, R-005 | AI Mini Drama — Locate the 「Family & Life」 row. | TC-044 |
| R-004, R-006, R-009 | AI Mini Drama — Open 「Forbidden Office Romance」. | TC-045 |
| R-003, R-005 | AI Mini Drama — Inspect the portraits under 「Characters Result」. | TC-046 |
| R-003, R-005 | AI Mini Drama — Open 「Choose Character」 from a character card. | TC-047 |
| R-003, R-005 | AI Mini Drama — Switch to another cast member. | TC-048 |
| R-004, R-006, R-009 | AI Mini Drama — Open the enlarged character image. | TC-049 |
| R-003, R-005 | AI Mini Drama — Inspect the scene list under 「Storyboard Result」. | TC-050 |
| R-015 | AI Mini Drama — Compare 「View more」 with 「Storyboard Result」. | TC-051 |
| R-003, R-005 | AI Mini Drama — Open Scene 1 with two storyboard images. | TC-052 |
| R-003, R-005 | AI Mini Drama — Tap the right arrow to display Scene 2. | TC-053 |
| R-004, R-006, R-008 | AI Mini Drama — Play its full-width video preview below the navigation bar. | TC-054 |
| R-003, R-005 | Mine and VIP — Open Mine and locate 「Your VIP Features」. | TC-055 |
| R-004, R-006, R-007, R-009 | Mine and VIP — Open Mine and inspect the VIP image with copy on its left. | TC-056 |
| R-004, R-006, R-012 | Subscription offers — Open the subscription offer and inspect the top image. | TC-057 |
| R-004, R-006, R-011 | Subscription offers — Swipe the benefit carousel to the next illustrated card. | TC-058 |
| R-004, R-006, R-011 | Subscription offers — 1. Swipe the benefit carousel to 「Video Enhancer」 and inspect its image. 2. Swipe to 「Auto Caption」 and inspect its image. | TC-174 |
| R-004, R-006, R-009 | Credit offers — Open My Credits and inspect the promotional image. | TC-059 |
| R-004, R-006, R-012 | Credit offers — Open the Android credit subscription page without starting the trial. | TC-060 |
| R-004, R-006, R-012 | Credit offers — Open the credit pack selector from Buy More. | TC-061 |
| R-004, R-006, R-010 | Layout boundaries — Measure an AI tag against the edges of its own card image. | TC-062 |
| R-004, R-006, R-011 | Layout boundaries — Measure an AI tag against the edges of its own card image. | TC-063 |
| R-004, R-006, R-011 | Layout boundaries — Measure an AI tag against the edges of its own card image. | TC-064 |
| R-004, R-006, R-007 | Layout boundaries — Open the preview and compare all three candidate corners. | TC-065 |
| R-004, R-006, R-007 | Layout boundaries — Open the preview and compare all three candidate corners. | TC-066 |
| R-004, R-006, R-007 | Layout boundaries — Open the preview and compare all three candidate corners. | TC-067 |
| R-004, R-006, R-007 | Layout boundaries — Open the preview and compare all three candidate corners. | TC-068 |
| R-004, R-006, R-007 | Layout boundaries — Open the preview and compare all three candidate corners. | TC-069 |
| R-017 | Layout boundaries — Compare the disclosure in Video Edit by Chat › Try with inspirations with the Figma text and color styles. | TC-070 |
| R-017 | Layout boundaries — Compare the disclosure in Template › For You › Hot with the Figma text and color styles. | TC-071 |
| R-001, R-004, R-006, R-009, R-019 | Help videos — 1. Open Home › Reel Creator for the first time. 2. Inspect 「What is Reel Creator?」 before closing it. | TC-164 |
| R-001, R-003, R-016 | AI creation tools — 1. Inspect the area between the category chips and the first row of templates. 2. Switch from All to Female. | TC-165 |
| R-004, R-006, R-012 | Templates and previews — Open the template and inspect the preview behind the navigation bar. | TC-161 |
| R-001, R-003, R-005 | Templates and previews — Inspect the 「Cinematic Styles」, 「Year-End Recap」 and 「Cool Transition」 rows. | TC-162 |
| R-001, R-004, R-006, R-008 | Templates and previews — Open a template and inspect its preview below the navigation bar. | TC-163 |

### Repeated screens

| Board | Screen | What differs | Rows |
|---|---|---|---|
| AI Mini Drama | AI Mini Drama | assistant landing page; template preview | TC-039, TC-045 |
| AI Mini Drama | Character Library | character grid; enlarged character with its own tag | TC-047, TC-049 |
| AI Label Rules | example | one example per rule, each taken from another board | TC-162, TC-163, TC-017, TC-047, TC-032, TC-001, TC-004, TC-058, TC-057, TC-007 |
| Template | Launcher_template | category grid; square preview; two full-screen 9:16 previews | TC-032, TC-035, TC-161 |
| Video Edit by Chat | Video Edit by Chat | imported video with the inspiration row; the expanded Inspiration sheet | TC-017, TC-019 |

### Combinations
No user-configurable label settings. The card count, layout and obstruction cases are separate test fixtures.

### Source screens
| Example | Cases |
|---|---|
| [46:12662](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=46-12662) | TC-001, TC-002, TC-003, TC-074, TC-005, TC-004, TC-006, TC-091, TC-148, TC-156 |
| [44:7372](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=44-7372) | TC-007, TC-008, TC-009, TC-010, TC-011 |
| [38:12609](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=38-12609) | TC-012, TC-013, TC-014, TC-015 |
| [38:13693](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=38-13693) | TC-016, TC-017, TC-018, TC-019, TC-020 |
| [44:7090](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=44-7090) | TC-021, TC-022, TC-023 |
| [49:19759](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=49-19759) | TC-024, TC-025, TC-026, TC-027, TC-028, TC-029, TC-030, TC-031 |
| [38:12998](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=38-12998) | TC-032, TC-033, TC-034, TC-035, TC-036, TC-037, TC-038, TC-161, TC-162, TC-163, TC-164, TC-165 |
| [76:12097](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=76-12097) | TC-039, TC-040, TC-041, TC-042, TC-043, TC-044, TC-045, TC-046, TC-047, TC-048, TC-049, TC-050, TC-051, TC-052, TC-053, TC-054 |
| [46:17519](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=46-17519) | TC-055, TC-056 |
| [46:11735](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=46-11735) | TC-057, TC-058, TC-174 |
| [46:15960](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=46-15960) | TC-059, TC-060, TC-061 |
| [87:7364](https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=87-7364) | TC-072, TC-092, TC-093, TC-075, TC-087, TC-081, TC-079, TC-076, TC-078, TC-090, TC-140, TC-084, TC-085, TC-141, TC-142, TC-143, TC-144, TC-145, TC-146, TC-147, TC-149, TC-150, TC-151, TC-108, TC-152, TC-153, TC-104, TC-154, TC-155, TC-105, TC-106, TC-107, TC-159, TC-160, TC-083, TC-088, TC-157, TC-158, TC-077, TC-089, TC-016, TC-023, TC-028, TC-029, TC-030, TC-031, TC-062, TC-063, TC-064, TC-065, TC-066, TC-067, TC-068, TC-069, TC-070, TC-071 |

### Domain rules

| Entry | Requirements |
|---|---|
| KP-007 | n/a (no charged generation) |
| KP-066 | R-017 [KB: KP-066] Use the Android Roboto equivalent of the regular title disclosure font at the mapped sp size. |
| KP-139 | n/a (no timed upload) |
| KP-140 | n/a (no processing job) |
| KP-143 | n/a (no timed upload for an effect) |
| KP-144 | n/a (no timed processing for an effect) |

### Job states

| Display | Before | After |
|---|---|---|
| Template | TC-032 | TC-035 |
| User source | TC-016 | TC-020 |

### Exit × stage

| Stage | Exit | Return |
|---|---|---|
| Preview | TC-036 | TC-032 |
| Inspiration sheet | TC-020 | TC-017 |

### Error classes

| Scope | Server codes |
|---|---|
| In-app labels | n/a (no label-specific network error states defined) |

### Opening Intro and Demo page coverage

Opening Intro remains independent of tool demos and GDPR (TC-001 to TC-003 and TC-072 to TC-074). Inventory only the Home tab and the bottom AI Magic tab for tool demos. REQ-010 excludes Timeline, including its own AI Magic menu. Use TC-092 and TC-093 for newly served cards. Demo suppression must be off when checking an expected preview. Record blocked if first-use state prevents a required check. No generation or purchase is needed.

Galaxy S22 SM-S9010 · PowerDirector 17.1.0 (2612281) · Stage · English · 2026-12-30 · existing session without reset. Observations document availability only. No verdict on design measurements or full playback. Screenshots refer to labels-demo-s22-20261230/screenshots.

- 23 distinct Demo titles across 35 automatic entries. AI Magic showed 18 of 21 cards, Home showed 15 of 18 feature shortcuts (excluding New Project), and two AI-Powered Creation cards repeated existing titles. AI Anime Video includes a style selector. TC-006 and TC-091 cover playback and transition for TC-004.
- Reel Creator and AI Storytelling showed manual tutorial videos via the question mark, recorded separately. Home hero and Movie-Style Reels landed on the Reel Creator list. View more opened AI Magic.
- Text to Image and Photo Enhance opened directly on this device. No inference about a clean install. A visible preview without its disclosure remains a failure.
- Retired speculative Demo rows TC-080, TC-082 and TC-086 (no matching shortcut on the inspected surfaces), TC-094 to TC-103 and TC-109 to TC-139 (out of scope). Keep the other case IDs stable. Original uploads and product templates retain separate checks.

| Case | Entry | Shortcut | Observed presentation | Screen | Evidence | Initial screen |
|---|---|---|---|---|---|---|
| TC-004 | AI Magic | AI Video Enhance | Entry demo | AI Video Enhance | m-enhance.png |  |
| TC-005 | AI Magic | AI Anime Video | Style demo | AI Anime Video | m-anime-video.png |  |
| TC-075 | AI Magic | Image to Video | Entry demo | Image to Video | m-i2v.png |  |
| TC-076 | AI Magic | Text to Video | Entry demo | Text to Video | m-t2v.png |  |
| TC-078 | AI Magic | AI Art | Entry demo | AI Art | m-art.png |  |
| TC-079 | AI Magic | Video Edit by Chat | Entry demo | Video Edit by Chat | m-chat.png |  |
| TC-081 | AI Magic | AI Mini Drama | Entry demo | AI Mini Drama | m-drama.png |  |
| TC-084 | AI Magic | AI Cartoon | Entry demo | AI Cartoon | m-cartoon.png |  |
| TC-085 | AI Magic | AI Sketch | Entry demo | AI Sketch | m-sketch.png |  |
| TC-087 | AI Magic | Character Motion Swap | Entry demo | Character Motion Swap | m-swap.png |  |
| TC-090 | AI Magic | AI Music Generator | Entry demo | AI Music Generator | m-music.png |  |
| TC-140 | AI Magic | AI Anime | Entry demo | AI Anime | m-anime.png |  |
| TC-141 | AI Magic | HQ Audio Denoise | Entry demo | HQ Audio Denoise | m-hq.png |  |
| TC-142 | AI Magic | Voice Changer | Entry demo | AI Voice Changer | m-voice.png |  |
| TC-143 | AI Magic | Speech Enhancer | Entry demo | Speech Enhancer | m-speech.png |  |
| TC-144 | AI Magic | Super Slow Motion | Entry demo | Super Slow Motion | m-slow.png |  |
| TC-145 | AI Magic | Replace Background | Entry demo | AI Smart Cutout | m-bg.png |  |
| TC-146 | AI Magic | AI Video Upscaler | Entry demo | AI Video Upscaler | m-upscale.png |  |
| TC-083 | AI Magic | Reel Creator | Manual help | What is Reel Creator? | m-reel-help.png | m-reel.png |
| TC-088 | AI Magic | AI Storytelling | Manual help | How to use AI Storytelling? | m-story-help.png | m-story.png |
| TC-107 | Home (page 2) | Voice Changer | Entry demo | AI Voice Changer | h-voice.png |  |
| TC-108 | Home (page 1) | AI Video Upscaler | Entry demo | AI Video Upscaler | h-upscale.png |  |
| TC-147 | Home (page 1) | Video Edit by Chat | Entry demo | Video Edit by Chat | h-chat.png |  |
| TC-148 | Home (page 1) | AI Video Enhance | Entry demo | AI Video Enhance | h-enhance.png |  |
| TC-149 | Home (page 1) | Image to Video | Entry demo | Image to Video | h-i2v.png |  |
| TC-150 | Home (page 1) | Character Motion Swap | Entry demo | Character Motion Swap | h-swap.png |  |
| TC-151 | Home (page 1) | AI Mini Drama | Entry demo | AI Mini Drama | h-drama.png |  |
| TC-152 | Home (page 1) | Text To Video | Entry demo | Text to Video | h-t2v.png |  |
| TC-153 | Home (page 1) | Auto Captions | Entry demo | Auto Captions | h-captions.png |  |
| TC-104 | Home (page 2) | Auto Edit | Entry demo | Auto Edit | h-auto.png |  |
| TC-105 | Home (page 2) | Adjust Speed | Entry demo | Speed Change | h-speed.png |  |
| TC-106 | Home (page 2) | Facial Mosaic | Entry demo | Facial Mosaic | h-mosaic.png |  |
| TC-154 | Home (page 2) | Replace BG | Entry demo | AI Smart Cutout | h-bg.png |  |
| TC-155 | Home (page 2) | Fix Shake | Entry demo | Fix Shake | h-shake.png |  |
| TC-156 | Home (page 2) | AI Anime Video | Style demo | AI Anime Video | h-anime-video.png |  |
| TC-157 | Home (page 1) | Reel Creator | Manual help | What is Reel Creator? | reel-help.png | h-reel.png |
| TC-158 | Home (page 1) | AI Storytelling | Manual help | How to use AI Storytelling? | story-help.png | h-story.png |
| TC-159 | Home › AI-Powered Creation | Describe & Edit | Entry demo | Video Edit by Chat | shelf-describe.png |  |
| TC-160 | Home › AI-Powered Creation | Create with Veo3.1 | Entry demo | Image to Video | shelf-veo.png |  |
| TC-077 | AI Magic | Text to Image | Direct in this session | Model | m-t2i.png |  |
| TC-089 | Home (page 2) | Photo Enhance | Direct in this session | Add Media | h-photo.png |  |
| TC-092 | Home › AI-Powered Creation | Movie-Style Reels | Direct in this session | Reel Creator · Trending | shelf-movie.png |  |
| TC-092 | Home › Hero | Create Magical Festive Reels | Direct in this session | Reel Creator · Trending | hero-destination.png |  |
