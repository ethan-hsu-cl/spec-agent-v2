# AI-generated content disclosure

## KF-001 The upload exemption applies to the original input
- kind: decision · platform: both · use: analysis, run, ebug · tags: disclosure, uploads, templates
- source: user, TC-031 clarification in chat, REQ-006 (2026-12-30)

Leave the user's original upload unlabelled. When the same screen also shows AI templates supplied by the app,
apply the PM presentation rules to those templates independently.

## KF-002 Every existing feature Demo needs disclosure
- kind: decision · platform: both · use: analysis, run, ebug · tags: disclosure, demo
- source: user, REQ-008 in chat (2026-12-30)

Disclosure applies to every feature Demo page, including those for non-AI tools. A tool may have no Demo page.

## KF-003 Android entry routes for feature Demos
- kind: howto · platform: android · use: analysis, run, ebug · tags: demo, launcher, entry
- source: user, REQ-010 in chat (2026-12-30)

Automatic feature Demos appear only when entering from Launcher (Home) or the AI Magic tab.
Exclude Timeline entries, including the Timeline AI Magic toolbar, from the Demo inventory.

## KF-004 Manual tutorial videos are separate visuals
- kind: term · platform: android · use: analysis, run, ebug · tags: demo, tutorial
- source: user, REQ-010 and Galaxy S22 Stage screenshots labels-demo-s22-20261230, REQ-009 (2026-12-30) · verified: 17.1.0 (2612281) (2026-12-30)

In Reel Creator and AI Storytelling, tapping 「?」 opens a tutorial video. Check that visual separately.
Only a Demo that opens automatically on feature entry counts toward the entry Demo inventory.

## KF-005 Android Demo previews with 「Try It Now」
- kind: fact · platform: android · use: analysis, run · tags: demo, launcher, entry
- source: Galaxy S22 Stage screenshots labels-demo-s22-20261230, REQ-009 (2026-12-30) · verified: 17.1.0 (2612281) (2026-12-30)

In this session, 18 of 21 AI Magic cards and 15 of 18 Home feature shortcuts opened previews with 「Try It Now」.
The AI Anime Video preview also offered style choices. These counts describe entry routes in that session only.

## KF-006 Android shortcut names can differ from Demo titles
- kind: fact · platform: android · use: analysis, run · tags: demo, launcher, entry
- source: Galaxy S22 Stage screenshots labels-demo-s22-20261230, REQ-009 (2026-12-30) · verified: 17.1.0 (2612281) (2026-12-30)

「Replace Background」 and 「Replace BG」 both opened 「AI Smart Cutout」.
「Voice Changer」 opened 「AI Voice Changer」 and 「Adjust Speed」 opened 「Speed Change」.

## KF-007 Direct landings in the Android Demo inventory
- kind: fact · platform: android · use: analysis, run · tags: demo, entry
- source: Galaxy S22 Stage screenshots labels-demo-s22-20261230, REQ-009 (2026-12-30) · verified: 17.1.0 (2612281) (2026-12-30)

「Text to Image」 opened 「Model」 and 「Photo Enhance」 opened 「Add Media」 in this session.
These landings leave first-use Demo availability unresolved.
