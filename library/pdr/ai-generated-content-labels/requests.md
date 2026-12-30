# AI Generated Content Labels — request ledger

| ID | Date | From | Request | Kind | Platform | Status |
|---|---|---|---|---|---|---|
| REQ-001 | 2026-12-29 | user | Create separate PowerDirector Mobile Android and iOS functional and UI cases from the PM spec https://www.figma.com/design/7UkHNI0vefNhNLuwyGhy0G/AI-Generated-Content-Labels?node-id=87-7364. Exclude MUI from this draft. | table | both | done |
| REQ-002 | 2026-12-29 | user | Verify the PM and Design MCP accounts before continuing REQ-001. Both identities verified. The PM file was inaccessible via figma-pm at node 87:7364. Resume after file access is granted or a corrected PM source is supplied. | analysis | both | done |
| REQ-003 | 2026-12-30 | user | Retry the PM read after sharing and continue REQ-001 for Android and iOS without MUI. The verified PM account still received a file access error for 87:7364. | analysis | both | superseded by REQ-005 |
| REQ-004 | 2026-12-30 | user | Diagnose the browser and MCP discrepancy before continuing REQ-001. The original URL showed Requested under the PM account in the in-app browser. Edge displayed the same file and node under another user. | analysis | both | done |
| REQ-005 | 2026-12-30 | user | Use the already open external browser for this read only. Inspect Rules and the Page examples for REQ-001 without changing sign-ins. | analysis | both | done |
| REQ-006 | 2026-12-30 | user | Clarification to TC-031 in both drafts: personal uploads need no label. Product-provided AI templates still require disclosure. Verify both when shown together, using the presentation rules of the PM spec. | table | both | done |
| REQ-007 | 2026-12-30 | user | Identify Opening Intro separately from GDPR and review coverage of each AI tool's Demo page in both drafts. Separate first-use demos from template previews and identify conditional coverage. | table | both | done |
| REQ-008 | 2026-12-30 | user | All feature Demo pages must carry the disclosure on Android and iOS, including non-AI tools. Cover every product demo that exists. Do not infer that every tool has to introduce a Demo page. | table | both | done |
| REQ-009 | 2026-12-30 | user | Inspect actual Demo page availability on Android hardware, distinguish tool entry routes and first-use state, and update only the Android draft from device evidence. | table | android | done |
| REQ-010 | 2026-12-30 | user | For this Android inventory, check feature Demo pages only when entering from Launcher (Home) or the AI Magic tab. Exclude Timeline and its AI Magic menu. | table | android | done |
| REQ-011 | 2026-12-30 | user | Defer iOS test case work and device checks until requested again. Preserve the current iOS draft. Android scope is unchanged. | analysis | ios | done |
| REQ-012 | 2026-12-30 | user | Open the latest Android test case draft for another review. | analysis | android | done |
| REQ-013 | 2026-12-30 | user | Explain the review page's Save as approved table action and check whether the Android draft has an approved version. | analysis | android | done |
| REQ-014 | 2026-12-30 | user | Verify approval after the user pressed Save. Android v1 was written at 11:52:34 local time with 116 cases. No failed save is recorded in the available page logs. | analysis | android | done |
| REQ-015 | 2026-12-30 | user | Use the Android v1 case set for iOS provisionally and defer platform-specific revisions. Resume iOS drafting only. Preserve the earlier iOS draft and keep iPhone verification pending. | table | ios | done |
| REQ-016 | 2026-12-30 | user | Confirm both saved reviews. Android v1 and iOS v1 each contain 116 approved cases, with iPhone verification still pending. | analysis | both | done |
| REQ-017 | 2026-12-30 | user | Commit and push the approved Android v1 and iOS v1 test tables to the shared repository. | analysis | both | superseded by REQ-018 |
| REQ-018 | 2026-12-30 | user | Submit the approved Android and iOS v1 tables through a fork for Ethan to review in a pull request. | analysis | both | done |
