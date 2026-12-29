# November 2026 Election Update

Content pass completed December 29, 2026. It does two things:

1. Updates the existing chapters so officeholders, party control, and
   "what happened next" passages reflect the November 3, 2026 general election.
2. Adds a special trek, **Focus on Fort Worth: Local Politics in Tarrant County**.

House rule followed throughout: describe what happened, give supporters' and
critics' arguments side by side, and do not attribute motives beyond what
officials themselves stated. No scored element was added to or removed from any
existing chapter, so point totals, the test bank, and the QTI packages are
unchanged (`python3 tools/audit_points.py .` passes).

## What changed, chapter by chapter

| Chapter | Change |
|---|---|
| 4 Legislature | New lieutenant governor; Speaker for 2027 not yet chosen; new paragraph on constitutional vs. rule-based powers of the lieutenant governor; outcome of the 2025 congressional redraw (24 R, 14 D); partisan makeup card rewritten for the 90th Legislature; divided government; chapter summary |
| 5 Plural Executive | Governor history paragraph (Hinojosa); inauguration date; every "Currently:" line (lieutenant governor, attorney general, land, comptroller, agriculture, Railroad Commission); new unscored context box on what did and did not change |
| 6 Courts | New paragraph on the 2026 judicial results (Supreme Court 5-4 R, Court of Criminal Appeals 6-3 R, Fifteenth Court 3-0 D) and what they show about partisan judicial elections |
| 7 Local Government | Pointer box to Focus on Fort Worth |
| 8 Voting | Tarrant County added beside the Fort Bend case; "Republican in every election" narrowed to presidential elections |
| 9 Elections | "Red state" sentence narrowed to presidential elections; 2026 added to the midterm-loss pattern |
| 10 Parties | Trifecta box retitled and rewritten (trifecta 2003 to 2026, now divided government); "future of Texas politics" card extended with 2026 and cautions about reading one election; two captions; chapter summary |
| 12 Public Policy | Status of the ESA program after the election |
| 14 Finance | Comptroller succession |
| 17 Energy | Data center pause (Abbott, August 2026) and moratorium pledge (Hinojosa) |
| 18 Bureaucracy | Education commissioner and takeovers after the election |

Lecture decks rebuilt: Chapters 4, 5, 7, 10 (`tools/build_slides_chNN.js`).
The exact replacements are in `tools/election_2026_update.py`.

## New: Focus on Fort Worth

File: `Focus on Fort Worth (Trailblazer Trek).html` (built by
`tools/build_focus_fort_worth.py` from the Chapter 18 platform). Eight sections,
1,405 points, same resume, integrity-code, and completion-report behavior as a
chapter. It is linked from the index under "Special Trek" and from Chapters 7
and 8, and it is in the integrity verifier's manual-fallback list.

1. Why Tarrant County Is Worth Watching
2. County Government in Action: The Commissioners Court, 2023 to 2026
3. A Special Election Surprise: Senate District 9
4. November 2026: The County Changes Hands
5. City Hall: Nonpartisan Elections and an Open Mayor's Race
6. Who Runs the Schools? The Fort Worth ISD Takeover
7. Civil Society: From a Facebook Group to Civic Life
8. Your Turn: Taking Part in Tarrant County

It is not counted as a numbered chapter, has no test-bank items, no lecture
deck, and no ALIGNMENT.md row yet.

## Verify before or shortly after the term starts

These were unsettled on December 29, 2026. The text is written to stay true
either way, but each deserves a second look in January and February 2027.

- **Texas House count.** Reported as "about 83 Democrats and 67 Republicans."
  District 93 (Tarrant) is vacant, with a special election on February 2, 2027.
  District 61 (Collin) was decided by five votes after a hand recount, and the
  losing candidate said she would contest it in the House.
- **Speaker of the House.** Chosen January 12, 2027. The text names no one.
  Rep. Senfronia Thompson has said she has the votes; add the name to Chapter 4
  and the Chapter 4 deck once the House votes.
- **Lieutenant governor's powers.** The Senate adopts its rules on or about
  January 12. If the Republican majority moves committee appointments or bill
  referral away from the lieutenant governor, update Chapter 4 (new paragraph
  after the presiding-officers paragraph), the Chapter 5 lieutenant governor
  card, and test-bank item 4.A2 on the lieutenant governor's power.
- **Education commissioner and takeovers.** Whether Commissioner Morath is
  replaced on January 19, who replaces him, and what happens to the Fort Worth
  ISD board of managers (Chapter 18, Focus section 6).
- **ESA program and data centers.** Both depend on the 2027 session
  (Chapters 12 and 17).
- **Fort Worth mayor's race.** Filing closes in mid-February; election
  May 1, 2027 (Focus section 5 and section 8).
- **Vote totals.** Statewide margins are deliberately not quoted in the
  chapters. The Tarrant County judge result (about 56 to 44) is from local
  television reporting of complete returns.

## Sources

Statewide results and implications (The Texas Tribune unless noted):

- Statewide executive offices: https://www.texastribune.org/2026/11/04/texas-democrats-goodwin-johnson-eckhardt-elections-2026/
- Governor: https://www.texastribune.org/2026/11/03/texas-governor-greg-abbott-gina-hinojosa-election/
- Legislature: https://www.texastribune.org/2026/11/03/texas-house-legislature-outcomes-control-republicans-democrats-2026/
- Congress and the 2025 map: https://www.texastribune.org/2026/11/03/texas-congress-us-house-redistricting-elections-2026/
- High courts: https://www.texastribune.org/2026/11/04/texas-supreme-court-criminal-appeals-results-elections-2026/
- Speaker's race: https://www.texastribune.org/2026/11/05/texas-democrats-house-speaker-senfronia-thompson-eddie-morales/
- Lieutenant governor's powers: https://texastribune.org/2026/12/07/texas-lieutenant-governor-powers-explained-vikki-goodwin-senate-rules/
- Data centers: https://www.texastribune.org/2026/11/04/data-center-texas-pause-gina-hinojosa-governor-policies/
- School takeovers: https://www.texastribune.org/2026/11/06/texas-school-takeovers-board-managers-gina-hinojosa/
- House District 61 recount: https://www.texastribune.org/2026/12/23/texas-house-district-61-keresa-richardson-brittany-black-recount/
- House District 93 special election (FOX 4): https://www.fox4news.com/news/gov-abbott-sets-special-election-texas-house-district-93-after-winner-ruled-ineligible

Fort Worth and Tarrant County: listed on the Review page of the Focus on Fort
Worth trek. Two Fort Worth Report articles on the Fort Worth Weird Moms could
not be retrieved by the tool used for this pass (the site blocks automated
access), so only what their headlines state is used; please read them and
correct or enrich Section 7 as needed.
