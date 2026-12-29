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

File: `Focus on Fort Worth (Trailblazer Trek).html`, built by
`tools/build_focus_fort_worth.py` from the Chapter 18 platform, with the prose
in `tools/focus_fort_worth_content.py`. Ten sections, 2,115 points, roughly
90 minutes. Same resume, integrity-code, and completion-report behavior as a
chapter. Linked from the index under "Special Trek" and from Chapters 7 and 8,
and listed in the integrity verifier's manual-fallback list.

1. Why Tarrant County Is Worth Watching (cast list and timeline)
2. The County Judge and the Rules of the Room
3. Drawing the Lines: The 2025 Precinct Redistricting
4. Where You Vote: Polling Places and Election Administration
5. A Special Election Surprise: Senate District 9
6. November 2026: The County Changes Hands
7. City Hall: The Mayor, the Manager, and an Open Race
8. Who Runs the Schools? The Fort Worth ISD Takeover
9. Civil Society: From Online Groups to Real-Life Action
10. Your Turn: Taking Part in Tarrant County

Ol' Stew is the guide: his head replaces the emoji in the header, hero, and
index card, and each section has an "Ol' Stew says" box. The art is the
five-pose set added Dec. 29, 2026 (`images/ol_stew_*.webp`: presenting, idea,
cactus, empty pockets, hammock, plus a round head for small spots), the same
set used in the simulations. Section 7 links to the Texas City Manager simulation
as an optional, unscored exercise.

Ol' Stew and the Pigeon Post flock are introduced on the trek's home page, in
an expandable "Meet your guides" box under the banner, so no section has to
stop and introduce them. The flock files twelve short dispatches across the sections,
each by the pigeon whose beat fits (Roberta on meeting rules, Scout on district
lines, Fred on polling-place distance, Penny on campaign money, and so on).
Every dispatch carries a sourced fact; the jokes are about process and
pigeons, never about a party or a person. They are unscored.

**Added Dec. 29, 2026: the county party and a case study on the right.**
Section 6 has a new card, "Inside a county party: the Bo French years": how
county and precinct chairs are chosen and removed, French's election as chair
in 2023, what he pointed to, the 2024 and 2025 controversies and his responses,
his 2026 Railroad Commission primary win and general-election loss (statewide
and Tarrant County figures), and the two readings of what it meant. Section 9
has a new card, "Case study on the right: True Texas Project," written as a
parallel to the Fort Worth Weird Moms case study: origins as the NE Tarrant Tea
Party in 2009, how it organizes, the 2019 controversy and rename, the 2024
Botanic Garden conference as a First Amendment question, and its September
2026 meeting. Each card is worth 15 points. Three photos were added
(`fw_bo_french`, `fw_true_texas_meeting`, `fw_true_texas_flyer`); the two news
photos carry a "photographer credit pending" line until the credits and
clearance are confirmed. People in the meeting photo are not named.

**Shared with the Federal trek.** The Federal index links to this same file
with `?from=federal`. In that mode the back link returns to the Federal index,
the visible headers drop "Texas Government," and a short note explains that
chapter numbers refer to the Texas trek. The page title, and so the integrity
code, is unchanged. The verifier's manual list now also includes Chapters
16 to 18, which had been missing.

It is not counted as a numbered chapter, has no test-bank items, no lecture
deck, and no ALIGNMENT.md row yet.

### Editorial approach on the contested material

Sections 2 through 4 document County Judge O'Hare's record on public comment,
redistricting, and voting sites in detail: dates, votes, numbers, his stated
reasons, critics' arguments, and how courts ruled. The text does not itself
call these actions suppression of speech or voting; it reports who said so and
why, and what the officials answered. Two facts keep the account balanced and
should stay in: courts have so far ruled for the county (speech suits dismissed
or narrowed, the map upheld), and the 2023 tax package passed unanimously.
People who were removed or arrested at meetings are described but not named.

### Photo wishlist

`figure()` looks for `images/<slot>.jpg|.jpeg|.png|.webp`. Drop a file in with
the slot name, rerun the builder, and it replaces the stock image. Until then
each slot falls back to an image already in the repo.

**Added December 29, 2026 (cleared by College Legal):** `fw_skyline`
(Stockyards entrance), `fw_stockyards_postcard`, `fw_commissioners_court`
(Aug. 4, 2026 removal), `fw_free_speech_sign`, `fw_polling_place` (UTA
Maverick Activities Center), `fw_sd9_map`, `fw_city_hall`,
`fw_council_districts`, `fw_weird_moms_rehmet`, `fw_weird_moms_groceries`,
`fw_voting_rights_rally`, `fw_tcc_trinity_river`. Still on stock images:
`fw_precinct_maps`, `fw_courthouse`, `fw_fwisd`. Photographer credits for the
news photos read "Used with permission"; replace with the named credit each
outlet asked for. Also added: `fw_ohare` (Section 2) and `fw_licata`
(Section 8). The date and place of `fw_voting_rights_rally` are unknown, so
its caption stays generic.

| Slot filename | What to find | Where to look |
|---|---|---|
| `fw_skyline` | Fort Worth skyline, or the Stockyards cattle drive with longhorns | Wikimedia Commons; Visit Fort Worth media kit; your own photo |
| `fw_commissioners_court` | Tarrant County Commissioners Court in session, or the Administration Building at 100 E. Weatherford | Tarrant County media office; your own photo from the public gallery |
| `fw_precinct_maps` | Side-by-side commissioner precinct maps, before (2021) and after (Map 7, 2025) | Tarrant County redistricting page (public record); exhibits to the Fifth Circuit opinion |
| `fw_polling_place` | A Tarrant County vote center with a line, or the UT Arlington Maverick Activities Center on an election day | Your own photo; UTA student media (ask) |
| `fw_sd9_map` | Map of Texas Senate District 9 | Texas Legislative Council district viewer (state work, free to use with credit) |
| `fw_courthouse` | The 1895 Tarrant County Courthouse, ideally with the Sept. 1, 2026 rally on the steps | Wikimedia Commons for the building; Fort Worth Report for the rally (ask) |
| `fw_city_hall` | New Fort Worth City Hall at 100 Energy Way, or a council meeting | City of Fort Worth newsroom |
| `fw_fwisd` | Fort Worth ISD administration building or a board of managers meeting | FWISD communications; your own photo |
| `fw_weird_moms_club` | Already added from the screenshot you supplied. A photo of a clothing drive, grocery delivery, or the Weird Mom Prom would be stronger | Ask the group; they have been generous with press photos |
| `fw_tcc_trinity_river` | TCC Trinity River campus, or students registering voters on campus | TCC marketing; your own photo |

Also worth finding, for possible inline use: official portraits of Tim O'Hare,
Alisa Simmons, Taylor Rehmet, Mattie Parker, and Jay Chapa (county, Senate,
and city websites); a photo of a packed commissioners court overflow room;
a 817 Gather or similar meet-up; a True Texas Project or precinct-chair
meeting, for balance in Section 9.

Rights: Wikimedia Commons files state their license. Texas local government
photos are not automatically public domain, so credit them and ask if unsure.
News photos need permission. The Weird Moms logo screenshot is used to
identify the group; please confirm with them that they are comfortable with it.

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
  ISD board of managers (Chapter 18, Focus section 8).
- **ESA program and data centers.** Both depend on the 2027 session
  (Chapters 12 and 17).
- **Fort Worth mayor's race.** Filing closes in mid-February; election
  May 1, 2027 (Focus sections 7 and 10).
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
Worth trek (about three dozen sources, including The Texas Tribune, KERA,
Fort Worth Report, ProPublica, the Fifth Circuit opinion, and county and city
pages). Open items specific to the trek: the free-speech appeal at the Fifth
Circuit, the lawsuit over the 2026 polling sites, and the outcome of the
House District 93 special election.
