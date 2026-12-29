#!/usr/bin/env python3
"""One-time content update: the November 2026 Texas general election.

Applies exact-string replacements to the chapter HTML files so that
officeholders, party control, and "what happened next" passages reflect the
2026 results. Every replacement must match exactly once; the script aborts
(and writes nothing) if any target string is missing or ambiguous, so it is
safe to re-run only against a pre-update checkout.

No scored element (reveal card id, knowledge-check, reflection) is added or
removed, so chapter point totals are unchanged. Verify with:
    python3 tools/audit_points.py .

Sources for every factual change are listed in ELECTION-2026-UPDATE.md.
"""
import sys

EDITS = {}


def ed(fname, old, new):
    EDITS.setdefault(fname, []).append((old, new))


CH4 = "Chapter 4 - Texas Legislature (Trailblazer Trek).html"
CH5 = "Chapter 5 - Texas Plural Executive (Trailblazer Trek).html"
CH6 = "Chapter 6 - Texas Court System (Trailblazer Trek).html"
CH7 = "Chapter 7 - Local Government (Trailblazer Trek).html"
CH8 = "Chapter 8 - Voting Political Participation (Trailblazer Trek).html"
CH9 = "Chapter 9 - Elections and Campaigns (Trailblazer Trek).html"
CH10 = "Chapter 10 - Political Parties (Trailblazer Trek).html"
CH12 = "Chapter 12 - Public Policy (Trailblazer Trek).html"
CH14 = "Chapter 14 - Financing State Government (Trailblazer Trek).html"
CH17 = "Chapter 17 - Energy Water and the Environment (Trailblazer Trek).html"
CH18 = "Chapter 18 - The Texas Bureaucracy and Sunset Review (Trailblazer Trek).html"

# ───────────────────────── Chapter 4: Legislature ─────────────────────────
ed(CH4,
   "The <strong>Lieutenant Governor</strong> (currently Dan Patrick), elected statewide separately from the governor, presides over the Senate, while the <strong>Speaker of the House</strong> (currently Dustin Burrows of Lubbock, elected in January 2025) is elected from that body by its members. Both have wide latitude in choosing committee membership in their respective houses and have a large impact on lawmaking in the state.</p>",
   "The <strong>Lieutenant Governor</strong>, elected statewide separately from the governor, presides over the Senate, while the <strong>Speaker of the House</strong> is elected from that body by its members. Democrat Vikki Goodwin, elected in November 2026, succeeded Republican Dan Patrick (2015&ndash;2027) as lieutenant governor. Republican Dustin Burrows of Lubbock was Speaker in the 89th Legislature (2025); after Democrats won a House majority in 2026, the chamber chooses its Speaker for the 90th Legislature when it convenes on January 12, 2027. Both presiding officers have traditionally had wide latitude in choosing committee membership in their respective houses and a large impact on lawmaking in the state.</p>\n"
   "                <p class=\"content-text\">One caution about that tradition: only a few of the lieutenant governor&#39;s powers &mdash; presiding over the Senate, breaking ties, and standing first in line to succeed the governor &mdash; come from the Texas Constitution. The powers that have made the office so influential, such as appointing committees, referring bills, and controlling which bills reach the floor, come from <strong>Senate rules</strong>, which senators adopt by majority vote at the start of each session. The 2026 election put that distinction to a real test: a Democratic lieutenant governor now presides over a Senate with a 19&ndash;12 Republican majority, and that majority decides how much of the traditional power the presiding officer keeps.</p>")

ed(CH4,
   "Under the new lines, Republicans could hold roughly 30 of Texas's 38 congressional seats. California passed its own counter-map to offset the gains.</p>",
   "Supporters of the map expected it to produce roughly 30 Republican seats out of Texas's 38. California passed its own counter-map to offset the gains.</p>\n"
   "                        <p style=\"margin-top: 0.5rem;\"><strong>What happened:</strong> in November 2026 Republicans won only one of the five districts they had targeted and lost two seats they already held. The delegation that takes office in January 2027 has 24 Republicans and 14 Democrats &mdash; one <em>fewer</em> Republican than before the redraw. The map had assumed Republicans would keep most of their 2024 gains among Latino voters, who made up a majority of eligible voters in four of the five targeted districts; many of those voters swung back toward Democrats.</p>")

ed(CH4,
   "<em>Why it matters:</em> redistricting, the quorum rule, federalism, and the Voting Rights Act all collided here in real time.</p>",
   "<em>Why it matters:</em> redistricting, the quorum rule, federalism, and the Voting Rights Act all collided here in real time. The outcome adds a lesson of its own: a district map is drawn from past voting patterns, so it is also a bet that those patterns will hold.</p>")

ed(CH4,
   "<p>The Republican Party controls both the Texas State House of Representatives and the Texas State Senate. As of the 89th Legislative Session (2025):</p>",
   "<p>Party control of the Legislature changed in the November 2026 election. For the 90th Legislative Session (convening January 2027), the two chambers are controlled by different parties:</p>")
ed(CH4,
   "<p><strong>Texas State House:</strong> 88 Republicans and 62 Democrats</p>",
   "<p><strong>Texas State House:</strong> a Democratic majority for the first time since Republicans took control in 2003 &mdash; about 83 Democrats and 67 Republicans, based on results reported after the election</p>")
ed(CH4,
   "<p><strong>Texas State Senate:</strong> 20 Republicans and 11 Democrats</p>",
   "<p><strong>Texas State Senate:</strong> 19 Republicans and 12 Democrats</p>")
ed(CH4,
   "<p>(Opening-day figures. In January 2026 Democrat Taylor Rehmet won a special-election runoff for Senate District 9, a Tarrant County seat Republicans had held, narrowing the Senate margin.)</p>",
   "<p>For comparison, the 89th Legislature opened in 2025 with 88 Republicans and 62 Democrats in the House and 20 Republicans and 11 Democrats in the Senate. In January 2026 Democrat Taylor Rehmet won a special-election runoff for Senate District 9, a Tarrant County seat Republicans had held, and he won a full term that November.</p>\n"
   "                        <p>Treat the House numbers as approximate: exact counts shift with recounts, election contests, and vacancies. One Collin County seat was decided by five votes after a hand recount, and Tarrant County&#39;s District 93 was left vacant when the winning candidate was ruled ineligible to serve, with a special election set for February 2, 2027. With a Democratic governor, a Democratic House, and a Republican Senate, Texas has <strong>divided government</strong> for the first time since 2003 &mdash; so any bill now needs support from both parties to become law.</p>")

ed(CH4,
   "ranks among the Legislature's most politically charged tasks &mdash; as the 2025 mid-decade fight made vivid.</p>",
   "ranks among the Legislature's most politically charged tasks &mdash; as the 2025 mid-decade fight made vivid. After the 2026 election the Legislature is divided between the parties for the first time in more than two decades: a Democratic House majority and a Republican Senate majority must agree before any bill reaches the governor.</p>")

# ───────────────────────── Chapter 5: Plural Executive ─────────────────────────
ed(CH5,
   "Since George W. Bush's election to the governor's office in 1994, all three Texas governors have been Republicans. Texas was the first southern state to elect a female governor. Miriam Ferguson served two terms following the <strong>impeachment</strong> of her husband, James Ferguson, in 1917—the only Texas governor ever impeached. The second female governor, Ann Richards, served in the 1990s.</p>",
   "From George W. Bush's election in 1994 through 2026, all three Texas governors &mdash; Bush, Rick Perry, and Greg Abbott &mdash; were Republicans. Texas was the first southern state to elect a female governor. Miriam Ferguson served two terms following the <strong>impeachment</strong> of her husband, James Ferguson, in 1917—the only Texas governor ever impeached. The second female governor, Ann Richards, served in the 1990s and was the last Democrat to hold the office until November 2026, when Gina Hinojosa, a five-term state representative from Austin, defeated Abbott as he sought a record fourth term. Hinojosa is the state's third woman governor and its first Latina governor.</p>")

ed(CH5,
   "Legally, the gubernatorial inauguration is always set for the \"first Tuesday after the organization of the Legislature, or as soon thereafter as practicable.\"",
   "Legally, the gubernatorial inauguration is always set for the \"first Tuesday after the organization of the Legislature, or as soon thereafter as practicable.\" (After the 2026 election, the Legislature convenes on January 12, 2027, and the new governor takes office on January 19.)")

ed(CH5,
   "Conversely, Governor Greg Abbott actively worked against the renomination",
   "Conversely, Governor Greg Abbott (2015&ndash;2027) actively worked against the renomination")

ed(CH5,
   "<p class=\"role\">Currently: Dan Patrick</p>\n                    <p>Technically a member of the executive branch, but with duties that are mostly legislative. Serves as the state senate's presiding officer—not in a ceremonial role, but as the state senate's day-to-day leader.",
   "<p class=\"role\">Vikki Goodwin (elected November 2026; succeeded Dan Patrick, 2015&ndash;2027)</p>\n                    <p>Technically a member of the executive branch, but with duties that are mostly legislative. Serves as the state senate's presiding officer—traditionally not in a ceremonial role, but as the state senate's day-to-day leader. Most of that day-to-day power comes from Senate rules rather than the Constitution, so a Senate majority can expand or shrink it (see Chapter 4).")

ed(CH5,
   "<p>The Texas Attorney General (currently Ken Paxton) serves as the official lawyer for the State of Texas representing the state on civil matters and is responsible for interpreting the application of statutory law in the absence of an applicable court ruling. His office has additional duties",
   "<p>The Texas Attorney General serves as the official lawyer for the State of Texas representing the state on civil matters and is responsible for interpreting the application of statutory law in the absence of an applicable court ruling. (Nathan Johnson, a state senator from Dallas, was elected in November 2026 and succeeded Ken Paxton, who held the office from 2015 to 2027.) The office has additional duties")

ed(CH5,
   "<p class=\"role\">Currently: Dawn Buckingham</p>",
   "<p class=\"role\">Benjamin Flores (elected November 2026; succeeded Dawn Buckingham)</p>")

ed(CH5,
   "(The current officeholder, Don Huffines, was appointed by Governor Abbott in 2026 to fill a mid-term vacancy and is on the November 2026 ballot.) Even if passed by the legislature and signed by the governor, the state's biennial budget cannot take effect unless \"certified\" by the Comptroller—his official finding that the budgeted amount will not exceed the amount of revenue he believes the state will collect during the budget period.",
   "(Sarah Eckhardt, a state senator from the Austin area, won the office in November 2026, defeating Don Huffines, whom Governor Abbott had appointed earlier that year to fill a mid-term vacancy.) Even if passed by the legislature and signed by the governor, the state's biennial budget cannot take effect unless \"certified\" by the Comptroller—an official finding that the budgeted amount will not exceed the amount of revenue the Comptroller believes the state will collect during the budget period.")

ed(CH5,
   "<p class=\"role\">Currently: Sid Miller (term ends January 2027 after he lost the 2026 Republican primary)</p>",
   "<p class=\"role\">Clayton Tucker (elected November 2026; succeeded Sid Miller, who lost the 2026 Republican primary)</p>")

ed(CH5,
   "The current commissioners are Wayne Christian, Christi Craddick, and James Wright.",
   "As of January 2027 the commissioners are Wayne Christian, Christi Craddick, and Jon Rosenthal, who won the seat on the 2026 ballot.")

# Non-scored context box placed just above the first plural-executive office card.
ed(CH5,
   "                <div class=\"official-card\">\n                    <h4>👔 Lieutenant Governor</h4>",
   "                <div class=\"definition-box\">\n"
   "                    <div class=\"definition-term\">🗳️ After the 2026 Election: New Officeholders, Same Structure</div>\n"
   "                    <div>In November 2026 Democratic candidates won every statewide executive office on the ballot &mdash; governor, lieutenant governor, attorney general, comptroller, land commissioner, agriculture commissioner, and one Railroad Commission seat &mdash; the first Democratic statewide victories since 1994. The names on these cards changed; the <em>structure</em> did not. Each official is still elected separately, answers to voters rather than to the governor, and can pursue an independent agenda. Two further limits apply to any new governor regardless of party: the boards and commissions that run most agencies are filled with a predecessor&#39;s appointees serving staggered terms (Chapter 18), and the Texas Senate &mdash; which kept a Republican majority in 2026 &mdash; must confirm most new appointments by a two-thirds vote. Because officeholders change, always confirm current names on the official state websites listed at the end of this chapter.</div>\n"
   "                </div>\n\n"
   "                <div class=\"official-card\">\n                    <h4>👔 Lieutenant Governor</h4>")

# ───────────────────────── Chapter 6: Courts ─────────────────────────
ed(CH6,
   "Unlike courts of appeals, the Texas Supreme Court and Court of Criminal Appeals hear all cases <strong>en banc</strong> (all nine judges together).</p>",
   "Unlike courts of appeals, the Texas Supreme Court and Court of Criminal Appeals hear all cases <strong>en banc</strong> (all nine judges together).</p>\n"
   "                <p class=\"content-text\">Partisan elections mean these courts can change with the political tide. For three decades before 2026, Republican candidates won every election for the two high courts; no Democrat had won a seat on either since 1994. In November 2026 Democratic candidates won all four Supreme Court seats on the ballot, including chief justice, and all three Court of Criminal Appeals seats on the ballot, as well as all three seats on the statewide Fifteenth Court of Appeals. Because terms are staggered, Republicans still hold a 5&ndash;4 majority on the Supreme Court and a 6&ndash;3 majority on the Court of Criminal Appeals. <strong>Supporters</strong> of partisan judicial elections see results like these as accountability at work: voters, not politicians, decide who sits on the bench. <strong>Critics</strong> note that judges in such years win or lose largely on party label rather than on their individual records &mdash; the same objection raised when the tide ran the other way. Section 8 returns to that debate.</p>")

# ───────────────────────── Chapter 7: Local Government ─────────────────────────
ed(CH7,
   "The county judge also plays an important role as head of the county's emergency management functions.</div>",
   "The county judge also plays an important role as head of the county's emergency management functions.</div>\n"
   "                </div>\n\n"
   "                <div class=\"definition-box\">\n"
   "                    <div class=\"definition-term\">🤠 Local Case Study: Focus on Fort Worth</div>\n"
   "                    <div>Want to see these institutions at work close to home? The companion trek <a href=\"Focus on Fort Worth (Trailblazer Trek).html\"><strong>Focus on Fort Worth</strong></a> follows the Tarrant County Commissioners Court, Fort Worth City Hall, Fort Worth ISD, and local civic groups through the 2025&ndash;2026 election cycle &mdash; including a county judge&#39;s race, a fight over polling places, a mid-cycle redrawing of commissioner precincts, and a state takeover of the school district.</div>")

# ───────────────────────── Chapter 8: Voting & Participation ─────────────────────────
ed(CH8,
   "with challenger Beto O'Rourke outpolling incumbent Republican Senator Ted Cruz by more than 11 points, even as Cruz was reelected statewide.</p>",
   "with challenger Beto O'Rourke outpolling incumbent Republican Senator Ted Cruz by more than 11 points, even as Cruz was reelected statewide.</p>\n"
   "                <p>Fort Bend was an early example of a pattern that later reached other large counties. In 2026, Democrats won every contested countywide race in Tarrant County (Fort Worth), which had been the largest Republican-led county in Texas. The companion trek <a href=\"Focus on Fort Worth (Trailblazer Trek).html\">Focus on Fort Worth</a> looks at that case in detail.</p>")

ed(CH8,
   "Since 1980 Texas has voted Republican in every election.</p>",
   "Since 1980 Texas has voted Republican in every presidential election. State elections can diverge from that pattern: in the 2026 midterm, Democrats won the statewide offices on the ballot for the first time since 1994.</p>")

# ───────────────────────── Chapter 9: Elections & Campaigns ─────────────────────────
ed(CH9,
   "Texas is considered a \"red state\" in that it tends to vote for the Republican candidate.",
   "Texas is considered a \"red state\" in presidential politics: it has voted for the Republican candidate in every presidential election since 1980. (State elections do not always follow the presidential pattern &mdash; in the 2026 midterm, Democrats won every statewide office on the ballot.)")

ed(CH9,
   "The 2010 election returned control of the House to Republicans after two years of a Democratic presidency.</p>",
   "The 2010 election returned control of the House to Republicans after two years of a Democratic presidency. The pattern appeared again in 2026: with Republican Donald Trump in the White House, Democrats won control of both chambers of Congress, and in Texas they won the governorship, a U.S. Senate seat, and a majority in the Texas House.</p>")

# ───────────────────────── Chapter 10: Political Parties ─────────────────────────
ed(CH10,
   "In Texas, the dominant party has shifted dramatically from Democrats (1870s-1970s) to Republicans (1990s-present).",
   "In Texas, the dominant party shifted dramatically from Democrats (1870s-1970s) to Republicans (1990s-2020s), and in 2026 Democrats won statewide again for the first time in three decades.")

ed(CH10,
   "By the 1990s, the GOP held every statewide office.",
   "By 1998 the GOP held every statewide office, a streak that lasted until the 2026 election.")

ed(CH10,
   "<div class=\"info-box-title\">🔴 Republican Dominance Today</div>",
   "<div class=\"info-box-title\">⚖️ From Republican Trifecta to Divided Government</div>")

ed(CH10,
   "Republicans gained the Texas trifecta in 2003 and have maintained it since, making Texas one of the most Republican states in the U.S. Despite overall Republican dominance, Austin, El Paso, Houston, Dallas, San Antonio, and the Rio Grande Valley remain primarily Democratic.</p>",
   "Republicans gained the Texas trifecta in 2003 and held it for 24 years, making Texas one of the most reliably Republican states in the U.S. Even then, Austin, El Paso, Houston, Dallas, San Antonio, and the Rio Grande Valley remained primarily Democratic.</p>\n"
   "                    <p style=\"margin-top:0.6rem;\">The November 2026 election ended the trifecta. Democrats won every statewide office on the ballot &mdash; including governor (Gina Hinojosa), lieutenant governor (Vikki Goodwin), and attorney general (Nathan Johnson) &mdash; along with a U.S. Senate seat (James Talarico), 14 of the state&#39;s 38 congressional seats, and a majority in the Texas House. Republicans kept a 19&ndash;12 majority in the Texas Senate, majorities on both of the state&#39;s highest courts, and 24 congressional seats. The result is <strong>divided government</strong>: neither party controls all three points of the trifecta, so each needs the other to pass laws.</p>")

ed(CH10,
   "partly because Republicans made striking gains among Hispanic voters, especially in South Texas, complicating the assumption that a growing Hispanic population automatically favors Democrats.</p>",
   "partly because Republicans made striking gains among Hispanic voters, especially in South Texas, complicating the assumption that a growing Hispanic population automatically favors Democrats.</p>\n"
   "                        <p style=\"margin-top:0.6rem;\">The 2026 midterm then swung the other way. Democrats swept the statewide ballot, and Latino voters &mdash; including many who had backed Republicans in 2024 &mdash; moved sharply back toward Democratic candidates, both in South Texas and in metropolitan areas such as Tarrant County. Analysts caution against reading any single election as a permanent realignment. This was a midterm held under a Republican president, when the president&#39;s party usually loses ground; several legislative seats were decided by a few hundred votes; and both parties expect 2028 to test whether the shift lasts. The durable lesson is the one this section keeps returning to: voters, not demographic forecasts, decide elections, and no group&#39;s loyalty to a party is guaranteed.</p>")

ed(CH10,
   "conservative white Texans migrated to the Republican Party, which now dominates statewide office.",
   "conservative white Texans migrated to the Republican Party, which dominated statewide office from the 1990s until the 2026 election, when Democrats swept the statewide ballot and won a majority in the Texas House while Republicans kept the Texas Senate.")

ed(CH10,
   "but recent elections, including sharp Republican gains among Hispanic voters, show that demographic change does not translate mechanically into partisan change.</p>",
   "but recent elections &mdash; sharp Republican gains among Hispanic voters in 2024, then a sharp swing back toward Democrats in 2026 &mdash; show that demographic change does not translate mechanically into partisan change.</p>")

# ───────────────────────── Chapter 12: Public Policy ─────────────────────────
ed(CH12,
   "If demand exceeds the cap, priority goes to students with disabilities, lower-income families, and students leaving public schools.</li>\n                        </ul>",
   "If demand exceeds the cap, priority goes to students with disabilities, lower-income families, and students leaving public schools.</li>\n                        </ul>\n"
   "                        <p style=\"margin-top: 0.5rem;\"><strong>After the 2026 election:</strong> the program&#39;s future became an open question. Governor Gina Hinojosa campaigned against it, and repealing it was among House Democrats&#39; reported early priorities; Republicans, who created the program, kept their majority in the Texas Senate. Because repealing a law requires passage by both chambers, the program stays in place unless the House, the Senate, and the governor agree on a change &mdash; a live example of how divided government shapes policy.</p>")

# ───────────────────────── Chapter 14: Finance ─────────────────────────
ed(CH14,
   "Don Huffines, appointed by Governor Abbott in 2026, currently holds the office.",
   "The office was then filled on an acting and appointed basis &mdash; Governor Abbott appointed Don Huffines in 2026 &mdash; until voters elected Sarah Eckhardt, a Democratic state senator from the Austin area, in November 2026.")

# ───────────────────────── Chapter 17: Energy, Water, Environment ─────────────────────────
ed(CH17,
   "Texas has generally competed hard for these facilities, which makes the trade-off sharp.</p>",
   "Texas has generally competed hard for these facilities, which makes the trade-off sharp.</p>\n"
   "                        <p>By 2026 the question had moved to the center of state politics, and concern crossed party lines. Governor Greg Abbott paused new data center approvals in August 2026 while the state audited their tax incentives and water use. His successor, Gina Hinojosa, campaigned on a moratorium on approvals until the Legislature passes new protections for water supplies and electricity costs and reconsiders the tax subsidies the facilities receive. How long any pause lasts, and what rules replace it, is now a question for the 2027 legislative session.</p>")

# ───────────────────────── Chapter 18: Bureaucracy ─────────────────────────
ed(CH18,
   "a power it has used in large urban districts, to considerable controversy.",
   "a power it has used in large urban districts, to considerable controversy. Because the commissioner serves at the governor&#39;s direction, a change of governor can change the agency&#39;s course quickly: after the 2026 election, Governor Gina Hinojosa pledged to replace Commissioner Mike Morath, who had ordered the takeovers of Houston ISD (2023) and Fort Worth ISD (2025). A new commissioner can replace the state-appointed boards running those districts, but a permanent appointee needs two-thirds confirmation by the Senate, and the takeover law itself remains in force unless the Legislature changes it.")


def main():
    staged = {}
    problems = []
    for fname, edits in EDITS.items():
        text = open(fname, encoding="utf-8").read()
        for old, new in edits:
            n = text.count(old)
            if n != 1:
                problems.append(f"{fname}: expected 1 match, found {n}: {old[:70]!r}")
                continue
            text = text.replace(old, new)
        staged[fname] = text
    if problems:
        print("\n".join(problems))
        sys.exit("No files written.")
    for fname, text in staged.items():
        open(fname, "w", encoding="utf-8").write(text)
        print(f"updated {fname} ({len(EDITS[fname])} edits)")


if __name__ == "__main__":
    main()
