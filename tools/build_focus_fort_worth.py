#!/usr/bin/env python3
"""Build the special trek "Focus on Fort Worth: Local Politics in Tarrant County".

Clones the Chapter 18 platform (scoring, resume, integrity, report, a11y) and
replaces the chapter-specific content. Run from the repo root:

    python3 tools/build_focus_fort_worth.py
    python3 tools/audit_points.py .

Content is current as of late December 2026. Sources are listed on the trek's
Review page and in ELECTION-2026-UPDATE.md. House style for this trek: describe
what happened and present supporters' and critics' arguments side by side;
do not characterize motives beyond what officials themselves stated.
"""
import re, sys, html as _html

TEMPLATE = "Chapter 18 - The Texas Bureaucracy and Sunset Review (Trailblazer Trek).html"
OUT = "Focus on Fort Worth (Trailblazer Trek).html"
TITLE = "Focus on Fort Worth: Local Politics in Tarrant County"
c = open(TEMPLATE, encoding="utf-8").read()


def lo_box(o):
    items = "\n".join(f"                        <li>{x}</li>" for x in o)
    return ('                <div class="learning-objectives">\n'
            '                    <h4>&#127919; Learning Objectives</h4>\n'
            f'                    <ul>\n{items}\n                    </ul>\n                </div>\n')


def P(t):
    return f'                <p class="content-text">{t}</p>\n'


def figure(src, alt, cap):
    return (f'                <figure class="chapter-image">\n'
            f'                    <img src="images/{src}" alt="{alt}" loading="lazy">\n'
            f'                    <figcaption>{cap}\n'
            f'                        <span class="img-credit">Source: Wikimedia Commons / Public Domain</span>\n'
            f'                    </figcaption>\n                </figure>\n')


def card(s, n, prompt, reveal, paras):
    b = "\n".join(f"                        <p>{p}</p>" for p in paras)
    return (f'                <div class="interactive-card" onclick="revealCard(this, \'card{s}-{n}\', 15)">\n'
            f'                    <div class="card-prompt">&#128269; Click to explore: {prompt}</div>\n'
            f'                    <div class="card-content">\n'
            f'                        <p><strong>+15 points!</strong> {reveal}</p>\n{b}\n'
            f'                    </div>\n                </div>\n')


def defbox(t, b):
    return (f'                <div class="definition-box">\n                    <div class="definition-term">{t}</div>\n'
            f'                    <div>{b}</div>\n                </div>\n')


def kc(s, n, q, opts, correct):
    o = "\n".join(
        f'                    <div class="kc-option" onclick="handleAnswer(this, {"true" if i == correct else "false"}, \'q{s}-{n}\', {50 if i == correct else 0})">{x}</div>'
        for i, x in enumerate(opts))
    return (f'                <div class="knowledge-check">\n                    <div class="kc-question">&#10067; {q}</div>\n{o}\n'
            f'                    <div class="feedback-box" id="feedback-q{s}-{n}"></div>\n                </div>\n')


# Reuse the live template's section tail (reflection box, complete button, gate
# message) so any hand fixes made to Chapter 18 carry over exactly.
_sec1 = c[c.find('<div id="section1" class="page">'):c.find('<!-- Section 2')]
_t0 = _sec1.rfind('<div style="text-align: center; margin-top: 2rem;">')
_tail1 = _sec1[_t0:]
_pm = re.search(r'(<div class="reflection-prompt">)(.*?)(</div>)', _tail1, flags=re.S)
if not _pm:
    sys.exit("template reflection prompt not found")


def tail(s, prompt):
    t = _tail1[:_pm.start(2)] + prompt + _tail1[_pm.end(2):]
    for a, b in [("reflection-section1", f"reflection-section{s}"), ("reflectionInput1", f"reflectionInput{s}"),
                 ("updateReflectionCount(1)", f"updateReflectionCount({s})"), ("reflectionCounter1", f"reflectionCounter{s}"),
                 ("reflectionSubmit1", f"reflectionSubmit{s}"), ("submitReflection(1)", f"submitReflection({s})"),
                 ("reflectionFeedback1", f"reflectionFeedback{s}"), ("completeSection(1)", f"completeSection({s})"),
                 ("Complete Section 1", f"Complete Section {s}"), ("sectionGate1", f"sectionGate{s}")]:
        if a not in t:
            sys.exit(f"template tail missing {a}")
        t = t.replace(a, b)
    return "                " + t.rstrip() + "\n"


def section(s, e, t, los, body, refl):
    head = (f'        <!-- Section {s}: {t} -->\n        <div id="section{s}" class="page">\n'
            f'            <button class="back-button" onclick="navigateToHome()">&larr; Back to Home</button>\n'
            f'            <div class="content-section">\n                <div class="section-header">\n'
            f'                    <span>{e}</span>\n                    <h2>{t}</h2>\n                </div>\n\n'
            f'{lo_box(los)}\n{body}')
    return head + tail(s, refl) + "\n"


S = {}

# ───────────────────────────── Section 1 ─────────────────────────────
S[1] = dict(emoji="&#129312;", title="Why Tarrant County Is Worth Watching",
 los=["Explain why political scientists treat Tarrant County as a bellwether for Texas.",
      "Identify the separate local governments that share authority over Fort Worth residents."],
 body=
 P("Most of this course looks at Texas from Austin. This trek looks at it from home. <strong>Fort Worth</strong> is now the tenth-largest city in the United States, and <strong>Tarrant County</strong> &mdash; Fort Worth, Arlington, and the suburbs around them &mdash; has more than 1.3 million registered voters. For decades it also held a distinction no other big Texas county could claim: while Harris, Dallas, Bexar, Travis, and El Paso counties voted Democratic, Tarrant stayed Republican. It was the largest Republican-led county in the state, and its county judge&#39;s office had been in Republican hands for forty years.")
 + P("That is why analysts call Tarrant a <strong>bellwether</strong> &mdash; a place whose results hint at where a larger electorate is heading. The county had been closely divided for years. Republican U.S. Senator Ted Cruz narrowly lost it in 2018 and 2024, and Donald Trump narrowly lost it in 2020, each by less than one percentage point, while Republicans kept winning most other races on the Tarrant ballot. Then came the 2025&ndash;2026 election cycle. In November 2026 Republicans lost all seventeen contested countywide races, and every Republican statewide candidate lost the county by more than eleven points.")
 + figure("tx7_fort_worth_city_hall.jpg",
   "Fort Worth City Hall, one of several separate local governments that make decisions for Fort Worth residents",
   "Fort Worth City Hall. A Fort Worth resident lives under several local governments at once &mdash; a city, a county, a school district, and special districts &mdash; each with its own elected leaders, budget, and election calendar.")
 + card(1, 1, "How many governments does one Fort Worth address have?", "&#127963;&#65039; More than you might think!",
   ["Chapter 7 described the layers of Texas local government. Here is what they look like from a single Fort Worth address:",
    "<strong>City of Fort Worth</strong> &mdash; a home-rule city with a council-manager government: a mayor and ten council members elected from districts, plus a professional city manager. City elections are <em>nonpartisan</em> and held in May of odd-numbered years.",
    "<strong>Tarrant County</strong> &mdash; governed by the <strong>commissioners court</strong>: a county judge elected countywide and four commissioners elected from precincts. County elections are <em>partisan</em> and held in November of even-numbered years.",
    "<strong>A school district</strong> &mdash; for much of the city, Fort Worth ISD. Trustees are normally elected in nonpartisan races, though as Section 6 explains, the district is currently run by a state-appointed board.",
    "<strong>Special districts</strong> &mdash; including the Tarrant County College District, the hospital district, and the regional water district, each with its own elected or appointed board and its own line on your property-tax bill."])
 + card(1, 2, "What makes a county a bellwether?", "&#129517; A preview, not a prophecy!",
   ["A bellwether is useful because it is <em>mixed</em>. Tarrant County combines a large central city, fast-growing suburbs, older inner-ring neighborhoods, and semi-rural edges. It has substantial Black and Latino communities, a large evangelical population, a major university in Arlington, and a defense and logistics economy. A candidate who wins here has usually assembled a coalition that resembles the state as a whole.",
    "Two cautions apply. First, bellwethers stop being bellwethers &mdash; counties change, and a place that once mirrored the state can drift away from it. Second, one election is one data point. Whether 2026 marks a lasting change in Tarrant County or a single strong year for one party is a question only later elections can answer, and both parties are already planning for 2028."])
 + kc(1, 1, "Why has Tarrant County often been described as a bellwether?",
   ["It always votes for the losing candidate.",
    "Its mix of urban, suburban, and rural voters has produced closely divided results that hint at statewide trends.",
    "State law requires it to report election results first.",
    "It has the smallest population of any Texas county."], 1)
 , refl="List the local governments that make decisions for the address where you live (city, county, school district, and at least one special district). For one of them, explain when its officials are elected and whether the election is partisan or nonpartisan. Why might it matter that these governments hold their elections at different times of year?")

# ───────────────────────────── Section 2 ─────────────────────────────
S[2] = dict(emoji="&#127963;&#65039;", title="County Government in Action: The Commissioners Court, 2023&ndash;2026",
 los=["Describe the powers a Texas commissioners court holds over elections, budgets, and its own precinct lines.",
      "Analyze the competing arguments in Tarrant County&#39;s disputes over redistricting and polling places."],
 body=
 P("County government rarely makes headlines. In Tarrant County between 2023 and 2026 it did, repeatedly &mdash; and the disputes are a compact lesson in what a commissioners court can actually do. Republican <strong>Tim O&#39;Hare</strong>, a former mayor of Farmers Branch, became county judge in 2023 and led a court with a 3&ndash;2 Republican majority. Remember from Chapter 7 that a county judge in a large county is not mainly a courtroom judge: he or she presides over the commissioners court, which sets the county tax rate and budget, draws the commissioners&#39; own precinct boundaries, and approves the county&#39;s polling locations.")
 + P("The court used each of those powers in ways that drew both strong support and strong opposition. It lowered the county tax rate. It reduced its regular meetings to one a month. In 2024 the county judge pushed, unsuccessfully, to close early-voting sites on college campuses, and the court ended county funding for free bus rides to the polls for low-income residents. The two Democratic commissioners, <strong>Alisa Simmons</strong> and Roderick Miles Jr., were frequently on the losing end of 3&ndash;2 votes, and exchanges between the county judge and Commissioner Simmons were often sharp.")
 + figure("tx7_commissioners_court.jpg",
   "A Texas county commissioners court in session, the five-member body that governs each Texas county",
   "A commissioners court in session. Five officials &mdash; the county judge and four commissioners &mdash; decide the county&#39;s tax rate, budget, precinct lines, and polling places. A 3&ndash;2 majority controls all of it.")
 + card(2, 1, "The 2025 mid-cycle redistricting", "&#128506;&#65039; Local lines, same fight!",
   ["Chapter 4 covered the Legislature&#39;s 2025 mid-decade redraw of congressional districts. Tarrant County had its own version. In June 2025 the commissioners court voted 3&ndash;2, along party lines, to redraw the four commissioner precincts in the middle of the decade rather than after a census.",
    "The county judge was candid that the purpose was partisan: the new lines were intended to make Precinct 2, then held by a Democrat, more favorable to Republican candidates and to turn a 3&ndash;2 court into a 4&ndash;1 court. <strong>Supporters</strong> argued that parties in power routinely draw favorable maps, that the U.S. Supreme Court has held partisan gerrymandering claims are not for federal courts to decide (<em>Rucho v. Common Cause</em>, 2019), and that voters remain free to reject the candidates. <strong>Critics</strong> argued the map diluted the voting strength of Black and Latino residents and that redrawing lines mid-decade to pick up a seat erodes trust in local government.",
    "Section 4 describes what voters did with the new map."])
 + card(2, 2, "The 2026 polling-place fight", "&#128499;&#65039; Who decides where you vote?",
   ["In August 2026 the county&#39;s appointed elections administrator proposed cutting Election Day polling sites from 316 in the 2022 midterm to 176. Hundreds of residents came to the August 4 meeting, which ran about six hours. Speakers were limited to one minute each, the county judge had the chamber cleared after applause and shouting, and at least one person was arrested. The court unanimously set the plan aside and asked for more sites.",
    "On September 1 the court approved a revised list 3&ndash;2 along party lines: 224 Election Day sites, 92 fewer than in 2022, and 47 early-voting sites instead of 50. The Fort Worth City Council had unanimously passed a resolution opposing the cuts, and about thirty civic groups rallied against them.",
    "<strong>The case for the plan:</strong> Tarrant County uses countywide vote centers, so voters may cast a ballot at any site rather than only in their home precinct; the elections administrator said that makes some locations redundant, that several earlier sites were unavailable or did not meet legal requirements, and that the map reflected where people actually vote. Commissioners in the majority also cited the cost to taxpayers.",
    "<strong>The case against:</strong> opponents argued that fewer sites mean longer trips and longer lines, that the losses fell hardest on lower-income neighborhoods and on students at UT Arlington, and that the purpose was political. As Commissioner Simmons put it during the debate, &ldquo;It&#39;s not about cost. This is about power.&rdquo;"])
 + defbox("&#9878;&#65039; Rules of the Room",
   "Under the Texas Open Meetings Act the public is entitled to watch a commissioners court deliberate and, at an open meeting, to address it on agenda items. The presiding officer may set reasonable rules &mdash; time limits, order of speakers, decorum &mdash; and may have people removed for disrupting the meeting. Where a reasonable rule ends and suppression of criticism begins is a recurring dispute in local government everywhere, not only in Tarrant County.")
 + kc(2, 1, "Which body approved Tarrant County&#39;s list of polling places for the November 2026 election?",
   ["The Texas Legislature",
    "The Fort Worth City Council",
    "The Tarrant County Commissioners Court",
    "The Texas Education Agency"], 2)
 + kc(2, 2, "Tarrant County&#39;s 2025 redrawing of commissioner precincts was unusual mainly because it:",
   ["Was ordered by a federal court",
    "Took place mid-decade rather than after a census",
    "Eliminated the office of county judge",
    "Required approval by the governor"], 1)
 , refl="Choose either the 2025 precinct redistricting or the 2026 polling-place decision. In your own words, state the strongest argument made by supporters and the strongest argument made by critics. Then explain which concern you weigh more heavily and why. What information would you want before making a final judgment?")

# ───────────────────────────── Section 3 ─────────────────────────────
S[3] = dict(emoji="&#128499;&#65039;", title="A Special Election Surprise: Senate District 9",
 los=["Explain how special elections and runoffs work in Texas and why their results are hard to predict.",
      "Evaluate what the Senate District 9 result did and did not reveal about Tarrant County voters."],
 body=
 P("The first sign of change came in a race few people expected to matter. <strong>Senate District 9</strong>, covering much of northern Tarrant County, was a safely Republican seat: its Republican incumbent had won by about twenty points in 2022, and Donald Trump carried the district by about seventeen points in 2024. In 2025 the senator left to become the state&#39;s acting comptroller, and the governor called a <strong>special election</strong> to fill the rest of the term.")
 + P("Texas special elections put every candidate on one ballot regardless of party. If no one wins a majority, the top two meet in a <strong>runoff</strong>. In November 2025 a single Democrat, <strong>Taylor Rehmet</strong> &mdash; an Air Force veteran, machinists&#39; union leader, and first-time candidate &mdash; faced two Republicans. He finished first with 47 percent, about three points short of winning outright. In the runoff on January 31, 2026, he defeated Republican activist <strong>Leigh Wambsganss</strong> by roughly 57 to 43 percent.")
 + figure("tx8_i_voted.jpg",
   "An I Voted sticker, representing the low-turnout special elections in which a small number of motivated voters can decide an outcome",
   "Special elections are held at odd times and draw far fewer voters than November general elections &mdash; which makes them unpredictable and gives extra weight to the voters who do show up.")
 + card(3, 1, "Money, endorsements, and the limits of both", "&#128176; Outspent ten to one!",
   ["On paper the Republican candidate had every advantage. Heading into the runoff she reported spending roughly ten times what Rehmet had, with large contributions from statewide conservative political committees, and both the lieutenant governor and the president urged Republicans to vote &mdash; the president posted three get-out-the-vote messages in the final two days. Rehmet&#39;s campaign was funded largely by a Democratic political committee and backed by a veterans&#39; group that spent about half a million dollars on his behalf.",
    "Chapter 9 explained that money buys the ability to be heard, not a guarantee of being agreed with. Senate District 9 is a clean example: spending and high-profile endorsements matter most when voters know little about a race, and matter less when voters are already motivated."])
 + card(3, 2, "Who moved? The precinct evidence", "&#128202; Read the returns, not the headlines!",
   ["A Texas Tribune analysis of precinct results found that about 83 percent of the district&#39;s precincts (301 of 364) shifted toward the Democratic candidate compared with 2022. The largest movement came in heavily Hispanic precincts, where the Democratic margin grew by an average of 34 points. One outside estimate put Rehmet&#39;s share of the district&#39;s Hispanic vote near 79 percent, about 26 points higher than the Democratic presidential ticket received there in 2024. Hispanic Texans are a little more than one in five eligible voters in the district.",
    "How much should anyone read into that? <strong>Reasons for caution:</strong> turnout in a January runoff is a fraction of November turnout, so the result reflects who showed up as much as who changed their mind, and special elections have a long record of misleading forecasters. <strong>Reasons to take it seriously:</strong> the shift appeared across most precincts, not just a few, and it was large even by the standards of special elections. In this case November supplied the answer: Rehmet won a full four-year term in the 2026 general election, again defeating Wambsganss."])
 + kc(3, 1, "In a Texas special election, what happens if no candidate receives a majority of the vote?",
   ["The governor appoints the winner.",
    "The candidate with the most votes wins automatically.",
    "The top two finishers advance to a runoff.",
    "The seat stays vacant until the next general election."], 2)
 , refl="Special elections usually draw low turnout. Explain why that makes their results both easier for a motivated group to influence and harder to use as predictions. Then describe one piece of evidence from the Senate District 9 race that you find persuasive and one reason to be cautious about it.")

# ───────────────────────────── Section 4 ─────────────────────────────
S[4] = dict(emoji="&#128200;", title="November 2026: The County Changes Hands",
 los=["Summarize the results of the November 2026 election in Tarrant County.",
      "Compare explanations for the outcome, including national conditions, local decisions, and redistricting."],
 body=
 P("On November 3, 2026, Tarrant County voters replaced most of their county leadership. Commissioner <strong>Alisa Simmons</strong> defeated County Judge Tim O&#39;Hare by about 56 to 44 percent, becoming the first Democrat elected Tarrant County judge since the 1980s and the first woman and first Black Texan to hold the office. Democrat Tiffany Burks defeated the Republican district attorney. Democrats won every contested countywide race &mdash; seventeen in all.")
 + P("The commissioners court went from a 3&ndash;2 Republican majority to a 4&ndash;1 Democratic majority. In Precinct 2, the seat the 2025 map had been redrawn to favor Republicans, former Fort Worth council member Jared Williams defeated former state Representative Tony Tinderholt. In Precinct 4, Nydia Cardenas defeated the Republican incumbent, who had won the seat four years earlier by more than eighteen points. Commissioner Matt Krause, who was not on the ballot, became the court&#39;s only Republican. The incoming county judge said the court would return to meeting at least twice a month.")
 + P("The change reached the county&#39;s legislative delegation too. State Senator Taylor Rehmet won a full term. Democrats flipped three Republican-held Texas House seats based in Tarrant County, one of them won by a longtime Fort Worth ISD educator over a Republican incumbent who had won by sixteen points two years earlier. Those seats were part of the statewide shift that gave Democrats a Texas House majority (Chapter 4).")
 + card(4, 1, "When a gerrymander backfires", "&#128260; Political scientists call it a &lsquo;dummymander&rsquo;!",
   ["The 2025 precinct map was drawn to produce a 4&ndash;1 Republican court. It produced a 4&ndash;1 Democratic one. How does that happen?",
    "To win more seats, mapmakers must spread their own party&#39;s voters across more districts. That makes each district less safe. In a normal year the thinner margins hold. In a year when the electorate moves several points toward the other party, they collapse together. Political scientists nickname the result a <strong>dummymander</strong>: a gerrymander that ends up helping the party it was meant to hurt. The redrawn Precinct 2 had favored the Republican presidential ticket by about six points in 2024 &mdash; a cushion, but not a large one.",
    "People who drew or defended the map read the result differently. Commissioner Krause said the redistricting did not influence voters. That is a fair point to weigh: the same night, Republicans lost races across the state on maps that had not changed."])
 + card(4, 2, "Three explanations &mdash; and why they are not mutually exclusive", "&#129300; Avoid the single-cause trap!",
   ["<strong>National conditions.</strong> 2026 was a midterm with a Republican president. As Chapter 9 explains, the president&#39;s party usually loses ground in midterms, and Democrats won across Texas and the country. On this view Tarrant County was carried by a tide that had little to do with Tarrant County.",
    "<strong>Local decisions.</strong> Others point to choices made close to home: the precinct redistricting, the polling-place cuts, and the conduct of commissioners court meetings. After the election, eighteen Republicans, including former Fort Worth Mayor Betsy Price, signed an open letter arguing that county party leaders had driven away persuadable voters. Two days later, seventy-six party leaders and volunteers answered with their own letter defending the leadership and pointing to record turnout and fundraising.",
    "<strong>A changing county.</strong> A third view stresses long-term growth and demographic change that had been narrowing Republican margins for a decade.",
    "Careful analysts resist picking just one. Elections have many causes at once, and the honest answer to &ldquo;why did this happen?&rdquo; is usually a weighted combination. Commissioner Krause called the result a &ldquo;wake-up call&rdquo; for his party; whether it is a turning point or a one-year swing is exactly what the 2028 elections will test."])
 + defbox("&#128221; A Loose End: House District 93",
   "One Tarrant County race produced a civics lesson of its own. In House District 93 the Democratic nominee suspended her campaign in September 2026 after questions arose about whether a past felony conviction made her ineligible to serve. Her name stayed on the ballot, and she won. In December the Texas Supreme Court held that the secretary of state could determine her eligibility; the secretary of state ruled her ineligible; and the governor ordered a special election for February 2, 2027. The episode shows that winning the most votes is necessary but not sufficient: candidates must also meet the legal qualifications for office.")
 + kc(4, 1, "After the November 2026 election, what was the partisan makeup of the Tarrant County Commissioners Court?",
   ["Five Republicans and no Democrats",
    "Three Republicans and two Democrats",
    "Four Democrats and one Republican",
    "Five Democrats and no Republicans"], 2)
 + kc(4, 2, "What do political scientists mean by a &lsquo;dummymander&rsquo;?",
   ["A district map drawn by a nonpartisan commission",
    "A gerrymander that ends up helping the party it was designed to hurt",
    "A district with no registered voters",
    "A map that a court has ordered redrawn"], 1)
 , refl="Section 4 offered three explanations for the 2026 result in Tarrant County: national conditions, local decisions, and long-term change in the county. Which do you find most convincing, and what evidence supports it? What kind of evidence from future elections would make you change your mind?")

# ───────────────────────────── Section 5 ─────────────────────────────
S[5] = dict(emoji="&#127961;&#65039;", title="City Hall: Nonpartisan Elections and an Open Mayor&#39;s Race",
 los=["Explain how Fort Worth&#39;s council-manager government and nonpartisan elections work.",
      "Assess how nonpartisan city elections differ in practice from partisan county and state elections."],
 body=
 P("Walk a few blocks from the county courthouse to City Hall and the rules of politics change. Fort Worth city elections are <strong>nonpartisan</strong>: no party label appears beside a candidate&#39;s name, there are no party primaries, and elections are held in May of odd-numbered years rather than in November. The city uses the <strong>council-manager</strong> system described in Chapter 7. Voters elect a mayor citywide and ten council members from districts, all to two-year terms with no term limits. The council sets policy and hires a professional city manager to run day-to-day operations.")
 + P("<strong>Mattie Parker</strong> has been mayor since June 2021. A former chief of staff to her predecessor, Betsy Price, she was elected at age 37 and reelected in 2023 and 2025, the last time with about two-thirds of the vote against seven challengers. She is a Republican &mdash; one of the few leading a large American city &mdash; but has said she does not think emphasizing party identity makes a mayor more effective. On December 3, 2026, she announced she would not seek a fourth term, saying the decision was about family rather than politics. The next mayoral election is May 1, 2027, and all ten council seats will be on the same ballot.")
 + figure("tx7_city_council.jpg",
   "A Texas city council meeting in session, representing the council-manager form of government used in Fort Worth",
   "In a council-manager city the mayor is one vote among the council. Executive work &mdash; hiring department heads, preparing the budget, running services &mdash; belongs to an appointed city manager.")
 + card(5, 1, "What a Fort Worth mayor can and cannot do", "&#127908; A big microphone, one vote!",
   ["Fort Worth&#39;s mayor presides over council meetings, represents the city, and sets much of its public agenda &mdash; but casts one vote, has no veto, and does not run city departments. Influence comes from persuasion and coalition-building.",
    "Parker&#39;s tenure illustrates the range. Fort Worth passed two cities to become the nation&#39;s tenth largest. The city saw the opening of a Texas A&amp;M campus downtown and the start of flood-control construction on Panther Island, launched an open-space program aiming to conserve 10,000 acres, and hired a new city manager in 2024 through a process two council members criticized.",
    "On divided votes the record shows the ordinary give-and-take of a council: she voted against creating a community police advisory board in 2022 (it failed 5&ndash;4), with a 7&ndash;4 majority in 2025 to suspend the city&#39;s diversity, equity, and inclusion programs to protect federal funding, and with the majority in 2026 for a higher tax rate to fund a $1.16 billion budget. The council also acted unanimously at times &mdash; adopting a moratorium on data centers and passing the resolution opposing the county&#39;s polling-place cuts."])
 + card(5, 2, "Does &lsquo;nonpartisan&rsquo; mean &lsquo;no politics&rsquo;?", "&#127917; Labels off, differences on!",
   ["Reformers introduced nonpartisan city elections a century ago on the theory that there is no Republican or Democratic way to pave a street. <strong>Supporters</strong> say the system still delivers what it promised: council members who can vote issue by issue, less of the national tug-of-war, and room for cooperation across party lines.",
    "<strong>Critics</strong> make two points. Without party labels, voters lose an information shortcut, so name recognition, endorsements, and money matter more. And turnout in May elections is a small fraction of November turnout, which means a few thousand habitual voters often choose the leadership of a city of roughly a million people.",
    "An <strong>open-seat</strong> race tests both arguments. With no incumbent, more candidates run, more money is spent, and party organizations on both sides have an incentive to get involved even though no label will appear on the ballot. Watch how the 2027 candidates describe themselves &mdash; and who endorses them."])
 + kc(5, 1, "Which statement accurately describes Fort Worth city elections?",
   ["Candidates are nominated in party primaries held in March.",
    "They are nonpartisan and held in May of odd-numbered years.",
    "They are held in November alongside the election for governor.",
    "Only the city manager is elected; the council is appointed."], 1)
 , refl="Fort Worth elects its mayor and council in nonpartisan May elections, while Tarrant County elects its officials in partisan November elections. Explain one advantage and one disadvantage of the city&#39;s approach. If you were designing a local election system from scratch, which features would you keep, and why?")

# ───────────────────────────── Section 6 ─────────────────────────────
S[6] = dict(emoji="&#127979;", title="Who Runs the Schools? The Fort Worth ISD Takeover",
 los=["Explain the legal basis and process for a state takeover of a Texas school district.",
      "Weigh the arguments about local democratic control and state accountability in the Fort Worth ISD case."],
 body=
 P("School districts are the local governments that touch the most families, and Texans normally govern them through elected boards of trustees. In October 2025 the state set that arrangement aside in Fort Worth. Texas Education Commissioner <strong>Mike Morath</strong> ordered a <strong>state takeover</strong> of Fort Worth ISD, a district with more than 60,000 students and a budget near $1 billion. He replaced the elected trustees with a state-appointed <strong>board of managers</strong> and, in March 2026, named a new superintendent, Peter Licata, a longtime Florida educator who had briefly led the Broward County schools &mdash; the district&#39;s fourth superintendent in four years.")
 + P("The legal trigger was narrow. Texas law requires the commissioner to act when a single campus receives five consecutive failing accountability ratings: he must either close the campus or replace the district&#39;s elected board. One Fort Worth campus crossed that line. The district&#39;s wider record gave the intervention its supporters. In 2016, 57 percent of Fort Worth ISD students met grade-level standards across subjects; by 2025 the figure was 34 percent. About one-third of students read on grade level. Nearly four in five students come from low-income families, and about two-thirds are Latino.")
 + figure("tx7_school_district.jpg",
   "A Texas public school building, representing the independent school districts normally governed by locally elected trustees",
   "Texas school districts are &lsquo;independent&rsquo; &mdash; separate local governments with their own elected trustees and taxing power. But they are created by state law, and the state can step in.")
 + card(6, 1, "Accountability or disenfranchisement? The two cases", "&#9878;&#65039; Both sides claim the students!",
   ["<strong>The case for intervention.</strong> Supporters, including some local business and education leaders, argued that years of declining results showed ordinary local governance was not working, that children get only one chance at third grade, and that an appointed board free of electoral pressure could make hard decisions faster. District officials reported gains on a fall 2026 benchmark exam in every tested grade.",
    "<strong>The case against.</strong> Opponents &mdash; many parents, teachers, and community leaders &mdash; argued that removing an elected board over one campus&#39;s ratings disenfranchises the voters of a majority-Latino and Black district, that state-run Houston ISD has seen teacher turnover well above the state average, and that decisions about a community&#39;s schools should be made by people that community can vote out. The appointed board&#39;s own public survey showed the tension: nearly half of respondents who reported their race were white, in a district where about one in eight students is.",
    "Notice the structure of the disagreement. Neither side is against accountability, and neither is against local control. They disagree about which value should yield when the two collide."])
 + card(6, 2, "What the appointed board set out to do", "&#127919; Goals and guardrails!",
   ["In the fall of 2026 the board of managers drafted measurable goals for the superintendent &mdash; for example, raising the share of third graders meeting reading and math standards by five percentage points a year &mdash; along with limits on how he may pursue them. Draft limits included no major curriculum changes without a process for teacher feedback, no reduction in access to advanced programs or school choice, and no financially unsound operation. The district was also facing falling enrollment and a budget gap of nearly $50 million.",
    "Setting goals and constraints and then holding a chief executive to them is the same governance model an elected board uses. The difference is who chose the board &mdash; and to whom it answers."])
 + card(6, 3, "The 2026 election changes the question", "&#128260; New governor, same statute!",
   ["Governor Gina Hinojosa campaigned on replacing Commissioner Morath on her first day in office and on ending state takeovers. Eight Texas districts were under state control when she was elected, including Houston ISD (since 2023) and Fort Worth ISD. The president of Fort Worth&#39;s appointed board said he expected the managers to be replaced and would respect the new commissioner&#39;s decision.",
    "Here the separation of powers matters. A governor can change the <em>commissioner</em>: she may name an acting commissioner at once, though a permanent appointee needs two-thirds confirmation from a Senate that kept its Republican majority. A new commissioner can change <em>how the law is applied</em>, including who sits on a board of managers. But only the Legislature can change <em>the law</em> that requires intervention after five failing ratings. A legislative commission has recommended raising the trigger from one campus to ten percent of a district&#39;s campuses; not every member agreed.",
    "So Fort Worth ISD enters 2027 with its direction uncertain &mdash; a real-time case of how an election, an appointment, a confirmation vote, and a statute interact."])
 + kc(6, 1, "What triggered the state takeover of Fort Worth ISD under Texas law?",
   ["A vote of the Fort Worth City Council",
    "A single campus receiving five consecutive failing accountability ratings",
    "A petition signed by ten percent of district voters",
    "A decision by the Tarrant County Commissioners Court"], 1)
 + kc(6, 2, "Which action would require a change in state law by the Legislature, rather than a decision by the governor or education commissioner?",
   ["Appointing a new commissioner of education",
    "Replacing members of a district&#39;s board of managers",
    "Changing the rule that five consecutive failing ratings at one campus require state intervention",
    "Naming an acting commissioner"], 2)
 , refl="State takeovers set two democratic values against each other: local control by elected trustees, and the state&#39;s responsibility to make sure every child receives an adequate education. Explain in your own words the strongest argument on each side of the Fort Worth ISD takeover. Then say what conditions, if any, you think should be met before the state replaces an elected school board.")

# ───────────────────────────── Section 7 ─────────────────────────────
S[7] = dict(emoji="&#129309;", title="Civil Society: From a Facebook Group to Civic Life",
 los=["Explain how voluntary associations build social capital and draw people into political participation.",
      "Distinguish among the legal forms civic groups take and what each may do in politics."],
 body=
 P("Not everything that shapes a community&#39;s politics is a government or a campaign. Political scientists use the term <strong>civil society</strong> for the voluntary associations &mdash; congregations, clubs, unions, neighborhood associations, parent groups &mdash; that sit between the individual and the state. Robert Putnam&#39;s research popularized a related idea, <strong>social capital</strong>: the networks of trust and reciprocity that form when people do things together. Communities rich in social capital tend to have higher turnout and more people willing to show up at a public meeting.")
 + P("A Fort Worth example shows how the process works, starting from something with no political purpose at all. In 2018 a mother new to the city started a Facebook group to make friends, half-jokingly naming it the <strong>Fort Worth Weird Moms Club</strong>. It began with a handful of women swapping outgrown children&#39;s clothes. Eight years later the online community has more than 3,000 members.")
 + figure("tx15_social_media_politics.jpg",
   "A smartphone showing social media applications, representing online communities that grow into offline civic organizations",
   "Many of today&#39;s civic groups start online. What matters for civic life is what happens next: whether members meet face to face, take on shared projects, and build an organization that outlasts a comment thread.")
 + card(7, 1, "From clothing swaps to a community organization", "&#128087; Solidary benefits at work!",
   ["Chapter 11 distinguished the reasons people join groups. The Weird Moms began with purely <strong>solidary benefits</strong> &mdash; friendship and belonging. Service followed. The clothing swaps grew into public pop-up clothing drives open to anyone, organized through a nonprofit the founders created in 2022, with a donation station at a public library. Local news coverage reported the drives serving hundreds of people within a few months.",
    "The group added an annual fundraiser, the &lsquo;Weird Mom Prom,&rsquo; held each year since 2019; the 2026 event sold out and, according to the Fort Worth Report, raised a little over $7,000. It runs a holiday program that matches families in need with donors, and Thanksgiving meal assistance that the group says reached 127 people in 2025. It is now working toward a permanent building that would house a food pantry, a clothing closet, and low-cost meeting space.",
    "None of that is political in the campaign sense. All of it builds the habits &mdash; organizing volunteers, raising money, running meetings &mdash; that political participation depends on."])
 + card(7, 2, "When a social group becomes a civic one", "&#128483;&#65039; Purposive benefits arrive!",
   ["Over time the group took on what Chapter 11 called <strong>purposive</strong> goals. It describes its mission as including advocacy and inclusion, supports LGBTQ+ residents, hosts voter-education events and meet-and-greets with local candidates, and describes itself as left-leaning. It has organized as a Texas nonprofit under Section <strong>501(c)(4)</strong> of the tax code.",
    "That legal choice matters. A <strong>501(c)(3)</strong> charity may accept tax-deductible donations but may not support or oppose candidates and may lobby only in limited ways. A <strong>501(c)(4)</strong> &lsquo;social welfare&rsquo; organization may lobby freely and engage in some political activity, but gifts to it are not tax-deductible. Many civic networks, on the left and the right, operate one of each.",
    "The same path is open to people of every political view, and Tarrant County offers examples across the spectrum. Conservative parents and activists organized effectively around suburban school board elections here in 2022. The nonpartisan League of Women Voters of Tarrant County registers voters and monitors local government. Churches, unions, chambers of commerce, and neighborhood associations all do versions of the same work. The lesson is not about any one group&#39;s politics; it is that organized people have more influence over local government than unorganized ones."])
 + kc(7, 1, "Which statement about a 501(c)(4) organization is accurate?",
   ["Donations to it are tax-deductible, and it may not lobby at all.",
    "It may lobby and engage in some political activity, but donations to it are not tax-deductible.",
    "It is a government agency created by the commissioners court.",
    "It may operate only during election years."], 1)
 , refl="Think of a voluntary group you belong to or know well &mdash; a congregation, team, club, union, parent group, or online community. What benefits draw people to it (material, solidary, or purposive)? Has it ever taken a position on a public issue or helped members participate in government? Explain how membership in a group like it could make someone more likely to vote or attend a public meeting.")

# ───────────────────────────── Section 8 ─────────────────────────────
S[8] = dict(emoji="&#128205;", title="Your Turn: Taking Part in Tarrant County",
 los=["Identify where and when Tarrant County residents can take part in local decisions.",
      "Plan a concrete act of local participation and explain its likely effect."],
 body=
 P("Everything in this trek happened in rooms that are open to you. A few hundred people at a commissioners court meeting sent a polling-place plan back for revision in a single afternoon. A low-turnout runoff decided a state Senate seat. A city council race in May can be decided by a few hundred votes. Local government is where an individual&#39;s effort goes furthest &mdash; and it is where the fewest people show up.")
 + P("The calendar matters, because local elections are scattered across the year. As this trek is written, voters in House District 93 are choosing a representative in a special election on February 2, 2027. Fort Worth elects a new mayor and all ten council members on May 1, 2027; candidates file between mid-January and mid-February, and the voter-registration deadline is April 1. Tarrant County uses countywide vote centers, so a registered voter may use any polling place in the county. Dates and locations change, so always confirm them with the Tarrant County Elections Administration before you go.")
 + figure("tx8_voter_registration.jpg",
   "A voter registration form, the first step toward participating in local, state, and national elections in Texas",
   "Texas requires voters to register at least 30 days before an election. Registration is handled by the county &mdash; in Tarrant County, by the Elections Administration.")
 + card(8, 1, "Five rooms where local decisions get made", "&#128682; All of them are open to the public!",
   ["<strong>Tarrant County Commissioners Court.</strong> Sets the county budget and tax rate, approves polling places, and oversees county services. Meetings are public and allow comment on agenda items.",
    "<strong>Fort Worth City Council</strong> (or your own city&#39;s council). Zoning, police and fire, streets, water, and the city budget. Council members hold district meetings as well as regular sessions.",
    "<strong>Your school board.</strong> In Fort Worth ISD that currently means the state-appointed board of managers, which still meets in public and takes public comment.",
    "<strong>Tarrant County College District Board of Trustees.</strong> The elected board that sets tuition and the tax rate for the college you attend.",
    "<strong>Appraisal and special districts.</strong> The appraisal district that values your property, the hospital district, and the water district all hold public meetings, and several elect their boards."])
 + card(8, 2, "A participation ladder", "&#129692; Start on any rung!",
   ["<strong>Know.</strong> Find out who represents your address on the city council, commissioners court, school board, and in the Legislature. Follow a local news source that covers them.",
    "<strong>Vote &mdash; in every election.</strong> Not just in November of presidential years. Check your registration, and put the May and special-election dates on your calendar.",
    "<strong>Speak.</strong> Sign up to comment at a meeting, or send a short, specific message to the official who represents you. Local officials hear from far fewer constituents than you would guess.",
    "<strong>Join.</strong> Section 7&#39;s lesson applies: people who act through an organization &mdash; of whatever viewpoint &mdash; are heard more clearly than people who act alone.",
    "<strong>Serve.</strong> Cities and counties fill dozens of volunteer boards and commissions, and every election needs poll workers from both parties. Students are eligible for many of these roles."])
 + kc(8, 1, "Because Tarrant County uses countywide vote centers, a registered Tarrant County voter may vote:",
   ["Only at the single polling place assigned to his or her home precinct",
    "At any polling place in the county",
    "At any polling place in Texas",
    "Only by mail"], 1)
 , refl="Choose one local decision-making body from this section and describe a specific issue you would raise with it. Who would you contact, what would you ask for, and what would make your request persuasive? Then identify the next local election in which you are eligible to vote and what you would need to do to be ready for it.")


def pts(s):
    b = S[s]["body"]
    return (sum(int(x) for x in re.findall(r"revealCard\([^,]+,\s*'[^']+',\s*(\d+)", b))
            + sum(int(x) for x in re.findall(r"handleAnswer\([^,]+,\s*true,\s*'[^']+',\s*(\d+)", b)) + 75)


points = {s: pts(s) for s in S}
plain = {s: _html.unescape(S[s]["title"]) for s in S}

desc = {
 1: "Why a closely divided county of two million people is a preview of Texas &mdash; and how many governments one address has.",
 2: "A county judge, a 3&ndash;2 court, a mid-cycle redistricting, and a fight over polling places.",
 3: "How a first-time candidate won a safely Republican state Senate seat, and what the precincts showed.",
 4: "The November 2026 results, a gerrymander that backfired, and three ways to explain what happened.",
 5: "Council-manager government, nonpartisan May elections, and an open race for mayor in 2027.",
 6: "The state takeover of Fort Worth ISD: the law, the arguments, and what a new governor can change.",
 7: "How a social group becomes a civic one &mdash; social capital, solidary benefits, and 501(c)(4)s.",
 8: "Where local decisions are made, when the next elections are, and how to take part.",
}
cards_html = "\n".join(
    f'                <div class="section-card" id="card{s}" onclick="navigateToSection({s})">\n'
    f'                    <div class="section-number">{s}</div>\n                    <h3>{S[s]["title"]}</h3>\n'
    f'                    <p>{desc[s]}</p>\n'
    f'                    <div class="points-indicator">&#127775; {points[s]} points available</div>\n                </div>\n' for s in S)


def sub1(pattern, repl, text, flags=0):
    new, n = re.subn(pattern, lambda m: repl, text, count=1, flags=flags)
    if n != 1:
        sys.exit(f"template pattern not found: {pattern[:60]}")
    return new


def rep1(old, new, text):
    if text.count(old) != 1:
        sys.exit(f"template string count != 1: {old[:60]}")
    return text.replace(old, new)


c = sub1(r"<title>[^<]*</title>", f"<title>{TITLE} - Tarrant County College Texas Government Trailblazer Trek</title>", c)
c = rep1("Tarrant County College Texas Government Trailblazer Trek: The Texas Bureaucracy &amp; Sunset Review</span>",
         "Tarrant County College Texas Government Trailblazer Trek: Focus on Fort Worth</span>", c)
c = c.replace('<span class="hdr-full">&#127970; ', '<span class="hdr-full">&#129312; ').replace(
    '<span class="hdr-short">&#127970; ', '<span class="hdr-short">&#129312; ')
c = rep1("<h2>&#127970; Chapter 18: The Texas Bureaucracy and Sunset Review &#127749;</h2>",
         "<h2>&#129312; Focus on Fort Worth: Local Politics in Tarrant County &#127963;&#65039;</h2>", c)
c = rep1("<p>Meet the agencies that actually carry out Texas law &mdash; and the tools Texans use to hold them accountable!</p>",
         "<p>A special trek: see the institutions from this course at work in your own county, city, and school district during the 2025&ndash;2026 election cycle.</p>", c)
m = re.search(r'<div class="stat-icons">.*?</div>\s*</div>\s*</div>', c, flags=re.S)
if not m:
    sys.exit("stat icons not found")
icons = ('<div class="stat-icons">\n'
         '                    <div class="stat-icon">\n                        <span>&#127963;&#65039;</span>\n                        <div>County</div>\n                    </div>\n'
         '                    <div class="stat-icon">\n                        <span>&#127961;&#65039;</span>\n                        <div>City</div>\n                    </div>\n'
         '                    <div class="stat-icon">\n                        <span>&#127979;</span>\n                        <div>Schools</div>\n                    </div>\n'
         '                </div>')
c = c[:m.start()] + icons + c[m.end():]
c = rep1("<p>Enter your name to begin your journey through the Texas bureaucracy and Sunset review:</p>",
         "<p>Enter your name to begin your journey through Fort Worth and Tarrant County politics:</p>", c)
c = rep1("Your journey through the Texas bureaucracy and Sunset review begins now!",
         "Your journey through Fort Worth and Tarrant County politics begins now!", c)
g = re.search(r'(<div class="section-grid">\n)(.*?)(\n\s*</div>\s*\n\s*<div style="text-align: center; margin-top: 2rem;">)', c, flags=re.S)
if not g:
    sys.exit("grid not found")
c = c[:g.start(2)] + cards_html.rstrip("\n") + c[g.end(2):]

st = c.find('<!-- Section 1')
en = c.find('<div id="chapterReview" class="page">')
if st == -1 or en == -1:
    sys.exit("section anchors missing")
c = c[:st] + "".join(section(s, S[s]["emoji"], S[s]["title"], S[s]["los"], S[s]["body"], S[s]["refl"]) for s in S) + "        " + c[en:]

blk = "\n".join(f"                {s}: {{ earned: 0, max: {points[s]} }}{',' if s < len(S) else ''}" for s in S)
c, n = re.subn(r"(\n\s+1: \{ earned: 0, max: \d+ \},\n(?:\s+\d+: \{ earned: 0, max: \d+ \},?\n)+)", lambda m: "\n" + blk + "\n", c, count=1)
if n != 1:
    sys.exit("sectionPoints block not found")

# Completion-report: subtitle, per-section table rows, description line.
c = rep1('<p class="report-subtitle">Chapter 18: The Texas Bureaucracy and Sunset Review</p>',
         f'<p class="report-subtitle">{TITLE}</p>', c)
c = rep1("completion of Chapter 18: The Texas Bureaucracy and Sunset Review.", f"completion of {TITLE}.", c)
rows = re.findall(r'[ \t]*<tr><td>\d+</td><td>[^<]*</td><td id="status\d+">.*?</tr>\n', c)
if len(rows) != 8:
    sys.exit(f"expected 8 report rows, found {len(rows)}")
first = c.find(rows[0]); last = c.find(rows[-1]) + len(rows[-1])
indent = re.match(r"[ \t]*", rows[0]).group(0)
status = re.search(r'<td id="status1">(.*?)</td>', rows[0]).group(1)
new_rows = "".join(
    f'{indent}<tr><td>{s}</td><td>{S[s]["title"]}</td><td id="status{s}">{status}</td><td id="points{s}">0/{points[s]}</td><td id="time{s}">--:--</td></tr>\n'
    for s in S)
c = c[:first] + new_rows + c[last:]

terms = [
 ("Bellwether", "A place whose election results tend to signal where a larger electorate is heading."),
 ("Commissioners court", "The governing body of a Texas county: a county judge elected countywide and four commissioners elected from precincts."),
 ("County judge", "The presiding officer of the commissioners court; in large counties the role is executive and legislative rather than judicial."),
 ("Mid-cycle (mid-decade) redistricting", "Redrawing district lines between censuses, usually to gain partisan advantage."),
 ("Dummymander", "A gerrymander that backfires and helps the party it was designed to hurt, typically because margins were spread too thin."),
 ("Countywide vote centers", "A system in which a voter may cast a ballot at any polling place in the county rather than only in a home precinct."),
 ("Texas Open Meetings Act", "The law requiring governmental bodies to post notice and conduct business in public."),
 ("Special election", "An election held outside the regular schedule, often to fill a vacancy."),
 ("Runoff", "A second election between the top two finishers when no candidate wins a majority."),
 ("Nonpartisan election", "An election in which candidates appear on the ballot without party labels, as in Texas city and school board races."),
 ("Council-manager government", "A city structure in which an elected council sets policy and an appointed professional manager runs daily operations."),
 ("Open seat", "A race with no incumbent running."),
 ("State takeover", "Replacement of a school district&#39;s elected trustees by a state-appointed board, triggered under Texas law by five consecutive failing ratings at a campus."),
 ("Board of managers", "The state-appointed body that governs a school district during a takeover."),
 ("Civil society", "The voluntary associations that stand between individuals and government."),
 ("Social capital", "Networks of trust and reciprocity built through shared activity, associated with higher civic participation."),
 ("501(c)(3) / 501(c)(4)", "Tax-code categories for nonprofits: (c)(3) charities take deductible gifts but may not back candidates; (c)(4) social welfare groups may lobby freely and do limited political work, without deductible gifts."),
]
gloss = "\n".join(f'                    <dt style="font-weight:700; margin-top:0.6rem;">{t}</dt>\n                    <dd style="margin:0.1rem 0 0 1rem;">{d}</dd>' for t, d in terms)
reviews = [
 ("Why is Tarrant County considered a bellwether?", "Its mix of urban, suburban, and semi-rural voters produced closely divided results for years, and it was the largest Republican-led county in Texas until Democrats won every contested countywide race in 2026."),
 ("What three powers of the commissioners court were central to the 2023&ndash;2026 disputes?", "Drawing its own precinct lines (the 2025 mid-cycle redistricting), approving polling places (the 2026 cuts), and setting the county&#39;s budget and tax rate."),
 ("What were the main arguments for and against the 2026 reduction in polling sites?", "For: countywide vote centers make some sites redundant, some sites were unavailable or noncompliant, and fewer sites cost less. Against: longer trips and lines, disproportionate effects on lower-income areas and students, and a suspected political motive."),
 ("How did a Democrat win Senate District 9?", "In a low-turnout special election and runoff, a first-time candidate won 57 percent in a district Republicans had carried by about 17 to 20 points; most precincts shifted, with the largest swings in heavily Hispanic precincts. He won a full term in November 2026."),
 ("What is a dummymander, and how does Precinct 2 illustrate it?", "A gerrymander that backfires. The 2025 map moved voters to make Precinct 2 lean Republican, but the thinner margins fell in a strong Democratic year, producing a 4&ndash;1 Democratic court instead of a 4&ndash;1 Republican one."),
 ("How do Fort Worth city elections differ from county elections?", "City elections are nonpartisan, held in May of odd-numbered years, under a council-manager system; county elections are partisan and held in November of even-numbered years."),
 ("What can a governor change about a school takeover, and what requires the Legislature?", "A governor can replace the education commissioner (a permanent appointee needs two-thirds Senate confirmation), and a commissioner can replace board managers. Changing the five-failing-ratings trigger requires a new law."),
 ("How can a social group increase political participation?", "By building social capital &mdash; trust, networks, and organizing skills &mdash; that members later apply to civic and political activity."),
]
rev_html = "\n".join(f'                <details style="margin:0.4rem 0; padding:0.5rem 0.85rem; background:#eef3f8; border-radius:6px;">\n                    <summary style="cursor:pointer; font-weight:600;">{i}. {q}</summary>\n                    <p style="margin:0.4rem 0 0;"><strong>Answer:</strong> {a}</p>\n                </details>' for i, (q, a) in enumerate(reviews, 1))
crit = [
 "The officials who redrew Tarrant County&#39;s precinct lines in 2025 said openly that the goal was partisan advantage. Is candor about that purpose better or worse than the alternative? Should mid-decade redistricting be allowed at the local level?",
 "Countywide vote centers let anyone vote anywhere. Does that justify having fewer polling places? What data would you need to decide where sites should go?",
 "Was the 2026 result in Tarrant County mainly about national politics, local decisions, or long-term change? How would you design a study to tell the difference?",
 "Nonpartisan May elections draw low turnout. Would moving city elections to November, or adding party labels, improve city government or damage it?",
 "Under what conditions, if any, should a state replace a locally elected school board? Who should decide when local control is restored?",
 "Civic groups on the left and right use the same tools: social media, meet-ups, endorsements, turnout drives. Does the growth of ideologically aligned community groups strengthen local democracy or deepen polarization?",
]
crit_html = "\n".join(f'                    <li style="margin:0.35rem 0;">{q}</li>' for q in crit)


def link(label, url):
    return f'{label} <a href="{url}" target="_blank" rel="noopener">{url.split("//")[1].split("/")[0].replace("www.", "")}</a>'


refs = [
 link("&ldquo;Tarrant County results, 2026 election.&rdquo; <em>The Texas Tribune</em>, Nov. 3, 2026.", "https://www.texastribune.org/2026/11/03/texas-tarrant-county-results-election-2026/"),
 link("&ldquo;Tarrant County Republicans weigh their future.&rdquo; <em>The Texas Tribune</em>, Nov. 20, 2026.", "https://www.texastribune.org/2026/11/20/texas-tarrant-county-republicans-future-matt-krause/"),
 link("Natalia Contreras, report on the Aug. 4, 2026 commissioners court meeting. Votebeat / <em>The Texas Tribune</em>, Aug. 6, 2026.", "https://www.texastribune.org/2026/08/06/tarrant-county-tim-ohare-polling-place-voting-access-public-meeting-arrests/"),
 link("&ldquo;Tarrant County removes polling sites.&rdquo; <em>The Texas Tribune</em>, Sept. 1, 2026.", "https://www.texastribune.org/2026/09/01/tarrant-county-removes-polling-sites/"),
 link("Senate District 9 special-election runoff coverage. <em>The Texas Tribune</em>, Jan. 30&ndash;31, 2026.", "https://www.texastribune.org/2026/01/30/texas-senate-district-9-runoff-rehmet-wambsganss-special-election/"),
 link("Alejandro Serrano and Apurva Mahajan, precinct analysis of the Senate District 9 runoff. <em>The Texas Tribune</em>, Feb. 6, 2026.", "https://www.texastribune.org/2026/02/06/texas-senate-district-9-taylor-rehmet-latino-voters-swing-democrats/"),
 link("&ldquo;Texas House and Legislature outcomes, 2026.&rdquo; <em>The Texas Tribune</em>, Nov. 3, 2026.", "https://www.texastribune.org/2026/11/03/texas-house-legislature-outcomes-control-republicans-democrats-2026/"),
 link("&ldquo;Fort Worth Mayor Mattie Parker will not seek reelection.&rdquo; <em>The Texas Tribune</em>, Dec. 3, 2026.", "https://www.texastribune.org/2026/12/03/fort-worth-mayor-mattie-parker-will-not-seek-reelection/"),
 link("&ldquo;Fort Worth ISD superintendent and state takeover.&rdquo; Fort Worth Report / <em>The Texas Tribune</em>, March 24, 2026.", "https://www.texastribune.org/2026/03/24/texas-fort-worth-isd-superintendent-takeover/"),
 link("Jacob Sanchez, &ldquo;Fort Worth ISD board weighs superintendent goals and limits.&rdquo; Fort Worth Report / <em>The Texas Tribune</em>, Oct. 1, 2026.", "https://www.texastribune.org/2026/10/01/fort-worth-isd-school-superintendent-takeover-limits-goals/"),
 link("Megan Menchaca, &ldquo;State-appointed managers in Texas takeover school districts brace for imminent removal.&rdquo; <em>The Texas Tribune</em>, Nov. 6, 2026.", "https://www.texastribune.org/2026/11/06/texas-school-takeovers-board-managers-gina-hinojosa/"),
 link("Fort Worth Weird Moms, organization website.", "https://www.fwwmc.org/"),
 link("&ldquo;Sold-out Weird Mom Prom raises $7,277.60 for Fort Worth Weird Moms.&rdquo; <em>Fort Worth Report</em>, Sept. 29, 2026.", "https://fortworthreport.org/2026/09/29/sold-out-weird-mom-prom-raises-7277-60-for-fort-worth-weird-moms/"),
 link("&ldquo;Fort Worth Weird Moms nonprofit brings Thanksgiving meals to families in need.&rdquo; <em>Fort Worth Report</em>, Nov. 24, 2026.", "https://fortworthreport.org/2026/11/24/fort-worth-weird-moms-nonprofit-brings-thanksgiving-meals-to-families-in-need/"),
 link("&ldquo;How a Fort Worth moms group is making a difference in the community.&rdquo; NBC 5 Dallas-Fort Worth.", "https://www.nbcdfw.com/news/local/how-a-fort-worth-moms-group-is-making-a-difference-in-the-community-from-a-social-group-to-service-work/3331654/"),
 link("Tarrant County Elections Administration &mdash; registration, polling places, sample ballots, and results.", "https://www.tarrantcountytx.gov/en/elections.html"),
 "Robert D. Putnam, <em>Bowling Alone: The Collapse and Revival of American Community</em> (2000) &mdash; the standard source on social capital.",
 "Image credits: Wikimedia Commons (public domain), as noted on each image.",
]
refs_html = "\n".join(f'                    <li style="margin:0.35rem 0;">{r}</li>' for r in refs)
summary = ("This special trek applies the course to one place. <strong>Tarrant County</strong> was long the largest Republican-led county in Texas and a closely divided <strong>bellwether</strong>. Between 2023 and 2026 its <strong>commissioners court</strong> used its ordinary powers &mdash; over precinct lines, polling places, meetings, and the budget &mdash; in ways that became countywide controversies, including a <strong>mid-cycle redistricting</strong> in 2025 and a reduction in polling sites in 2026. A January 2026 <strong>special election runoff</strong> in Senate District 9 gave an early signal of change, and in November 2026 Democrats won every contested countywide race and a 4&ndash;1 majority on the court &mdash; an outcome analysts attribute to some mix of national conditions, local decisions, and long-term change. At City Hall, Fort Worth&#39;s <strong>nonpartisan</strong>, <strong>council-manager</strong> government faces an <strong>open-seat</strong> mayoral election in May 2027. Fort Worth ISD has been under a <strong>state takeover</strong> since 2025, a case that sets local democratic control against state accountability and shows what a governor, a commissioner, and the Legislature can each change. Beneath all of it sits <strong>civil society</strong>: voluntary groups that build the <strong>social capital</strong> on which participation depends. Throughout, the aim is to describe what happened and lay out the competing arguments, not to tell you which side is right.")
page = f'''<div id="chapterReview" class="page">
            <button class="back-button" onclick="navigateToHome()">&larr; Back to Home</button>
            <div class="content-section">
                <div class="section-header">
                    <span>&#128214;</span>
                    <h2>Review &amp; Resources</h2>
                </div>
                <p>Use this page to review Focus on Fort Worth. It gathers the summary, key terms, self-check review questions, critical-thinking prompts, and sources. This page is for study only and is not scored. Content is current as of late December 2026; officeholders and election dates change, so confirm current details with the sources below.</p>

                <h3>&#128221; Summary</h3>
                <p>{summary}</p>

                <h3>&#128273; Key Terms</h3>
                <div class="info-box">
                    <dl style="margin:0;">
{gloss}
                    </dl>
                </div>

                <h3>&#9989; Review Questions</h3>
                <p>Test your recall, then click each question to reveal the answer.</p>
{rev_html}

                <h3>&#129300; Critical-Thinking Questions</h3>
                <p>These open-ended questions have no single correct answer; use them for discussion or writing.</p>
                <ul>
{crit_html}
                </ul>

                <h3>&#128218; Sources &amp; Further Study</h3>
                <ul>
{refs_html}
                </ul>
            </div>
        </div>

        '''
rs = c.find('<div id="chapterReview" class="page">'); rr = c.find('<div id="reportPage" class="page">')
if rs == -1 or rr == -1:
    sys.exit("review anchors missing")
c = c[:rs] + page + c[rr:]


def words(h):
    return len(_html.unescape(re.sub(r"<[^>]+>", " ", h)).split())


lines = []
for s in S:
    b = S[s]["body"]
    cards = re.findall(r"revealCard\(this, '([^']+)'", b)
    qs = []
    for q in re.findall(r"handleAnswer\(this, (?:true|false), '([^']+)'", b):
        if q not in qs:
            qs.append(q)
    lines.append(f"            '{s}': {{ cards: [{','.join(repr(x) for x in cards)}], questions: [{','.join(repr(x) for x in qs)}], minSeconds: {max(90, min(240, round(words(b) * 0.3)))} }}")
m = re.search(r"        const sectionElements = \{.*?\n        \};", c, flags=re.S)
if not m:
    sys.exit("sectionElements not found")
c = c[:m.start()] + "        const sectionElements = {\n" + ",\n".join(lines) + "\n        };" + c[m.end():]

for leftover in ("Chapter 18", "Sunset", "ureaucracy"):
    hits = [x.start() for x in re.finditer(leftover, c)]
    if hits:
        ctx = " | ".join(re.sub(r"\s+", " ", c[h - 60:h + 60]) for h in hits[:4])
        sys.exit(f"template text left behind ({leftover}, {len(hits)}): {ctx}")

open(OUT, "w", encoding="utf-8").write(c)
print("Built", OUT)
print("points:", points, "total:", sum(points.values()))
print("words:", sum(words(S[s]["body"]) for s in S))
