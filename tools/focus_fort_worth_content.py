# Content for "Focus on Fort Worth" (exec'd by tools/build_focus_fort_worth.py,
# which supplies lo_box, P, figure, card, defbox, kc, stew, gamebox, link, S).
#
# House rules for this trek:
#   * Describe what happened, with dates, votes, and numbers.
#   * Give each official's stated reasons, then supporters' and critics'
#     arguments side by side. Report court rulings as they came out.
#   * Characterizations ("suppression," "election integrity") belong to the
#     people who made them; the text does not adopt either side's label.
#   * Private individuals who were removed or arrested are not named.
# Current as of late December 2026.

# ───────────────────────────── Section 1 ─────────────────────────────
S[1] = dict(emoji="&#11088;", title="Why Tarrant County Is Worth Watching",
 los=["Explain why political scientists treat Tarrant County as a bellwether for Texas.",
      "Identify the separate local governments that share authority over Fort Worth residents, and the people who led them in 2023&ndash;2026."],
 body=
 P("Most of this course looks at Texas from Austin. This trek looks at it from home. Think of it as a crash course in Fort Worth politics: who holds power here, how they got it, what they did with it, and how ordinary residents pushed back or pitched in. <strong>Fort Worth</strong> is now the tenth-largest city in the United States, and <strong>Tarrant County</strong> &mdash; Fort Worth, Arlington, and the suburbs around them &mdash; has more than 1.3 million registered voters.")
 + P("For decades the county held a distinction no other big Texas county could claim. While Harris, Dallas, Bexar, Travis, and El Paso counties voted Democratic, Tarrant stayed Republican. It was the largest Republican-led county in the state, and its county judge&#39;s office had been in Republican hands for forty years. That is why analysts call Tarrant a <strong>bellwether</strong> &mdash; a place whose results hint at where a larger electorate is heading.")
 + P("The county had been closely divided for years. Republican U.S. Senator Ted Cruz narrowly lost it in 2018 and 2024, and Donald Trump narrowly lost it in 2020, each by less than one percentage point, while Republicans kept winning nearly everything else on the Tarrant ballot. Then came the 2025&ndash;2026 election cycle. In November 2026 Republicans lost all seventeen contested countywide races, and every Republican statewide candidate lost the county by more than eleven points. The sections that follow explain how the county got from one of those facts to the other.")
 + figure("fw_skyline", "tx7_fort_worth_city_hall.jpg",
   "The Fort Worth Stock Yards sign spanning Exchange Avenue, with brick buildings and a Texas flag",
   "The Fort Worth Stockyards. &lsquo;Cowtown&rsquo; grew up around cattle and railroads; today it is the tenth-largest city in the United States and the seat of a county of more than two million people.",
   credit="Photo: Wikimedia Commons")
 + figure("fw_stockyards_postcard", None,
   "An early twentieth-century color postcard showing acres of wooden cattle pens at the Stock Yards in North Fort Worth",
   "The stockyards in the early 1900s. The meatpacking plants that opened here just after 1900 made Fort Worth a city, and the working-class neighborhoods of the North Side that grew up around them are still at the center of fights over representation (see Section 7).",
   credit="Postcard: Curt Teich &amp; Co., public domain")
 + stew("Howdy. I&#39;m Ol&#39; Stew. I taught Texas Government until my pigeons started paying better attention than my 8 a.m. section. I&#39;ll ride along and point out what to watch for. First tip: local politics is the only politics where you can walk into the room, sign a card, and talk to the people in charge. Keep that in mind as we go.")
 + flock_roster("Ol&#39; Stew does not cover this county alone. He raises messenger pigeons, and every one of them has a beat. They sit in rafters, on stoplights, and on courthouse ledges where reporters are not allowed, and they file dispatches you will find throughout this trek under the heading <strong>Pigeon Post</strong>. Everything they report is true. The commentary is their own.",
   [("Ma Ferguson", "Named after the cactus, not the governor. Has never lost a staring contest. Do not touch the hair."),
    ("Roberta", "Named for the Rules of Order. Will call a point of order on a squirrel."),
    ("Scout", "Sees district lines from 400 feet. Holds frequent-flyer status in three rival cities."),
    ("Farm-to-Market Fred", "Files from the top of a stoplight. Has opinions about every four-way stop in Texas."),
    ("Penny", "Can spot a deficit from 400 feet. Balances the coop&#39;s books to the last sunflower seed."),
    ("Stormy", "Has evacuated for 41 storms. Eleven were real."),
    ("Spindletop", "Attends the chamber luncheon for the rolls. Struck oil once. It was salad dressing."),
    ("Sam Houston", "Has never met a rooftop he didn&#39;t like."),
    ("Dewey", "Overdue fines: zero. Opinions about overdue fines: many."),
    ("Mockingbird", "Listens in on the neighborhoods. She is a pigeon. The name is aspirational."),
    ("Lady Bird", "Has opinions about your pipes. It is &lsquo;messenger pigeon.&rsquo; Do not say &lsquo;carrier.&rsquo;")])
 + card(1, 1, "How many governments does one Fort Worth address have?", "&#127963;&#65039; More than you might think!",
   ["Chapter 7 described the layers of Texas local government. Here is what they look like from a single Fort Worth address:",
    "<strong>City of Fort Worth</strong> &mdash; a home-rule city with a council-manager government: a mayor and ten council members elected from districts, plus a professional city manager. City elections are <em>nonpartisan</em> and held in May of odd-numbered years.",
    "<strong>Tarrant County</strong> &mdash; governed by the <strong>commissioners court</strong>: a county judge elected countywide and four commissioners elected from precincts. County elections are <em>partisan</em> and held in November of even-numbered years.",
    "<strong>A school district</strong> &mdash; for much of the city, Fort Worth ISD. Trustees are normally elected in nonpartisan races, though as Section 8 explains, the district is currently run by a state-appointed board.",
    "<strong>Special districts</strong> &mdash; including the Tarrant County College District, the hospital district, and the regional water district, each with its own elected or appointed board and its own line on your property-tax bill."])
 + card(1, 2, "Who&#39;s who: the cast of this story", "&#127917; Keep this list handy!",
   ["<strong>Tim O&#39;Hare (R)</strong> &mdash; Tarrant County judge, 2023&ndash;2026. Former mayor of Farmers Branch and former county Republican chair.",
    "<strong>Alisa Simmons (D)</strong> &mdash; Precinct 2 commissioner who defeated O&#39;Hare in 2026 to become county judge.",
    "<strong>Matt Krause (R), Manny Ramirez (R), Roderick Miles Jr. (D)</strong> &mdash; the other commissioners during those years. After 2026 the court includes Krause, Miles, Jared Williams (D), and Nydia Cardenas (D).",
    "<strong>Taylor Rehmet (D)</strong> &mdash; union machinist and Air Force veteran who won state Senate District 9 in a January 2026 special election. <strong>Leigh Wambsganss (R)</strong> &mdash; conservative activist he defeated twice.",
    "<strong>Mattie Parker</strong> &mdash; Fort Worth mayor since 2021; not seeking reelection in 2027. <strong>Jay Chapa</strong> &mdash; Fort Worth city manager since January 2025.",
    "<strong>Mike Morath</strong> &mdash; state education commissioner who ordered the takeover of Fort Worth ISD. <strong>Peter Licata</strong> &mdash; the superintendent the state installed. <strong>Pete Geren</strong> &mdash; president of the appointed board of managers.",
    "<strong>Clint Ludwig</strong> &mdash; the county&#39;s appointed elections administrator, a nonpartisan staff position."])
 + card(1, 3, "A five-year timeline", "&#128197; From one election to the next!",
   ["<strong>Nov. 2022</strong> &mdash; O&#39;Hare elected county judge. <strong>2023</strong> &mdash; county adopts its first homestead exemption and cuts its tax rate; an election integrity task force is formed; the elections administrator resigns.",
    "<strong>2024</strong> &mdash; speakers are banned from commissioners court; a push to close campus early-voting sites fails 4&ndash;1. <strong>Dec. 2024</strong> &mdash; Fort Worth hires Jay Chapa as city manager.",
    "<strong>Jan. 2025</strong> &mdash; new meeting-decorum policy, 3&ndash;2. <strong>June 2025</strong> &mdash; commissioner precincts redrawn mid-decade, 3&ndash;2. <strong>Aug. 2025</strong> &mdash; Election Day polling sites cut for the November 2025 election. <strong>Oct. 2025</strong> &mdash; state orders takeover of Fort Worth ISD.",
    "<strong>Jan. 31, 2026</strong> &mdash; Rehmet wins Senate District 9. <strong>Aug.&ndash;Sept. 2026</strong> &mdash; polling-place fight. <strong>Nov. 3, 2026</strong> &mdash; Democrats win every contested countywide race. <strong>Dec. 3, 2026</strong> &mdash; Parker announces she will not run again.",
    "<strong>2027</strong> &mdash; new commissioners court seated in January; House District 93 special election Feb. 2; city election May 1."])
 + kc(1, 1, "Why has Tarrant County often been described as a bellwether?",
   ["It always votes for the losing candidate.",
    "Its mix of urban, suburban, and rural voters has produced closely divided results that hint at statewide trends.",
    "State law requires it to report election results first.",
    "It has the smallest population of any Texas county."], 1)
 , refl="List the local governments that make decisions for the address where you live (city, county, school district, and at least one special district). For one of them, explain when its officials are elected and whether the election is partisan or nonpartisan. Why might it matter that these governments hold their elections at different times of year?")

# ───────────────────────────── Section 2 ─────────────────────────────
S[2] = dict(emoji="&#127963;&#65039;", title="The County Judge and the Rules of the Room",
 los=["Describe the powers of a Texas county judge and commissioners court.",
      "Analyze the dispute over public comment at Tarrant County meetings using First Amendment and open-meetings principles."],
 body=
 P("Remember from Chapter 7 that a county judge in a large county is not mainly a courtroom judge. He or she presides over the <strong>commissioners court</strong>, the five-member body that sets the county tax rate and budget, draws the commissioners&#39; own precinct boundaries, approves polling locations, and oversees county departments. Each member has one vote, so three votes control everything. The county judge&#39;s extra power is procedural: setting the agenda and running the meeting.")
 + P("Republican <strong>Tim O&#39;Hare</strong> won the office in November 2022 after defeating former Fort Worth Mayor Betsy Price in the Republican primary, and took office in January 2023 at the head of a 3&ndash;2 Republican court. He was a known quantity. As a council member and then mayor of Farmers Branch (2008&ndash;2011) he had championed hard-line local immigration ordinances that drew national attention and years of litigation, and he later chaired the Tarrant County Republican Party. He ran for county judge on a promise to cut property taxes, back law enforcement, and govern as an unapologetic conservative, describing his mission in terms of &ldquo;faith, family and freedom.&rdquo;")
 + figure("fw_ohare", None,
   "Tarrant County Judge Tim O&#39;Hare, in a dark suit and red tie, points from the dais during a commissioners court meeting",
   "Tim O&#39;Hare presiding over the Tarrant County Commissioners Court. As county judge from 2023 through 2026 he set the agenda, ran the meetings, and decided who was out of order.",
   credit="Used with permission")
 + figure("fw_commissioners_court", "tx7_commissioners_court.jpg",
   "Three sheriff&#39;s deputies carry a white-haired man in a civil rights T-shirt out of the Tarrant County Commissioners Court chamber on August 4, 2026, with the dais and flags behind them",
   "Sheriff&#39;s deputies carry a speaker out of the Tarrant County Commissioners Court after County Judge O&#39;Hare ordered him removed. The screen behind them shows the meeting date, August 4, 2026, the day of the hearing on polling places. Scenes like this one became the defining image of the dispute over public comment.",
   credit="Used with permission")
 + card(2, 1, "The record supporters point to", "&#128181; Taxes, budgets, and public safety!",
   ["O&#39;Hare delivered on the promise at the center of his campaign. In 2023 the court adopted the first homestead exemption in county history and cut the tax rate, a package that passed unanimously, Democrats included. The exemption was later raised to the maximum state law allows. His office says the county&#39;s operating budget was reduced by more than $70 million and that funding and pay for law enforcement went up.",
    "Supporters saw a county judge doing what he said he would: shrinking government, lowering tax bills during a period of soaring appraisals, and using the office to advance the values of the voters who elected him. He described it as changing the direction of the county.",
    "Critics, including the two Democratic commissioners, argued the court cut taxes beyond what the county needs to operate, and pressed for more oversight of the county jail, where a series of deaths in custody had drawn scrutiny. The incoming county judge has said she will revisit the budget."])
 + card(2, 2, "Fewer meetings, tighter rules, and people removed from the room", "&#128483;&#65039; Where the fight started!",
   ["Under earlier county judges the court met weekly. Under O&#39;Hare it moved to every other week and then to once a month, which meant fewer chances for the public to speak.",
    "Enforcement of the rules for public comment also tightened. In July 2024 a pastor who spoke eight seconds past the three-minute limit was removed and barred from the building for a year by a sheriff&#39;s trespass warning; a former state legislator who approached the judge after the same meeting was barred as well. O&#39;Hare noted that trespass warnings are issued by the sheriff, not the court.",
    "In January 2025, amid arrests at consecutive meetings, the court adopted a written <strong>decorum policy</strong> on a 3&ndash;2 party-line vote. It prohibits clapping, cheering, and &lsquo;profane&rsquo; or &lsquo;impertinent&rsquo; remarks; requires speakers to sign up by 5 p.m. the day before; lets the county judge set the order of speakers and cut speaking time from three minutes to two or one when many people sign up; and caps bans at 180 days.",
    "Removals and arrests continued. Among those removed or arrested in 2025 and 2026 were a university lecturer, a gun-rights activist who used profanity at the microphone, a pastor who objected to the no-clapping rule, a podcast host arrested a week after the meeting at which he swore, and, in August 2026, a former state representative who was carried out by deputies."])
 + pigeon("Roberta", "Filed from the rafters, commissioners court",
   "Point of order. I have sat through every one of these meetings, which is more than I can say for most of the county. My findings. The limit is three minutes. One gentleman used three minutes and eight seconds and was barred from the building for a year. Under the 2025 policy, if you wish to appeal a ban, the county sends you to its Sexually Oriented Business Board, the panel that ordinarily hears permit appeals from strip clubs. I did not make that up. I lack the imagination. Finally, applause is prohibited. I have wings. I have been keeping them very still.")
 + card(2, 3, "Free speech or orderly meetings? The legal question", "&#9878;&#65039; Both sides cite the First Amendment!",
   ["<strong>The law.</strong> The Texas Open Meetings Act requires local governing bodies to let the public comment on agenda items. Courts treat the comment period as a <strong>limited public forum</strong>: government may impose reasonable rules about time, order, and disruption, but it may not punish speakers because of their <em>viewpoint</em>.",
    "<strong>The case for the rules.</strong> O&#39;Hare said the policy only wrote down powers a presiding officer already has, and that he was committed to fair meetings. A Republican commissioner argued that clear rules and shorter comment periods make meetings more accessible to people who cannot take a full day off work. Every public body limits speaking time, and nobody has a right to shout down a meeting.",
    "<strong>The case against.</strong> Opponents said the policy gave one official too much discretion, that the early sign-up deadline burdened people without internet access, that bans lasting months were out of proportion to offenses measured in seconds, and that enforcement fell hardest on the judge&#39;s critics. A First Amendment clinic director told reporters that even valid rules require penalties proportionate to the violation.",
    "<strong>What courts have said so far.</strong> Speakers have not won. A federal judge dismissed the gun-rights activist&#39;s lawsuit, and another granted O&#39;Hare <strong>qualified immunity</strong> in the pastor&#39;s suit, leaving the county as the defendant; an appeal was pending at the Fifth Circuit in late 2026. The legal question is unresolved. The political question was answered in November 2026."])
 + figure("fw_free_speech_sign", None,
   "Audience members seated in the commissioners court chamber; one holds a printed sign reading Hands Off! Free Speech",
   "Residents in the audience at a commissioners court meeting. Under the decorum policy, silent signs were one of the few ways left for the audience to express a view; clapping and cheering were prohibited.",
   credit="Used with permission")
 + stew("Read a decorum policy the way you&#39;d read a contract: look for who gets discretion. &lsquo;Three minutes per speaker&rsquo; is a rule. &lsquo;At the discretion of the presiding officer&rsquo; is a power. Rules bind everybody the same. Powers depend on who is holding them, so ask yourself how you&#39;d feel about that sentence if the other party held the gavel.")
 + kc(2, 1, "Under First Amendment doctrine, what may a local government NOT do during a public comment period?",
   ["Limit each speaker to three minutes",
    "Require speakers to sign up in advance",
    "Remove a person who is shouting over other speakers",
    "Punish a speaker because officials dislike the viewpoint expressed"], 3)
 + kc(2, 2, "What gives a Texas county judge more influence than the four commissioners?",
   ["Two votes instead of one",
    "The power to veto the court&#39;s decisions",
    "Presiding over meetings and shaping the agenda, while still casting only one vote",
    "The power to appoint the commissioners"], 2)
 , refl="Tarrant County&#39;s decorum policy bans clapping and lets the county judge shorten speaking time when many people sign up. In your own words, give the strongest argument that these rules protect orderly public business, and the strongest argument that they chill criticism of officials. Where would you draw the line between a reasonable rule and suppression of speech?")

# ───────────────────────────── Section 3 ─────────────────────────────
S[3] = dict(emoji="&#128506;&#65039;", title="Drawing the Lines: The 2025 Precinct Redistricting",
 los=["Explain how packing and cracking work and why mid-decade redistricting is unusual.",
      "Evaluate the legal and political arguments over Tarrant County&#39;s 2025 commissioner precinct map."],
 body=
 P("Chapter 4 covered the Legislature&#39;s 2025 mid-decade redraw of congressional districts. Tarrant County ran its own version the same year, and because the map covers ground you know, it is one of the clearest examples of <strong>gerrymandering</strong> you will ever study.")
 + P("Start with the baseline. Counties normally redraw commissioner precincts once a decade, after the census, to keep populations roughly equal. After the 2020 census the Tarrant court adopted written criteria and then voted 4&ndash;1 to keep the map it already had. That map had produced two Democratic precincts and two Republican ones, with the countywide county judge deciding control.")
 + P("On April 2, 2025, the court voted 3&ndash;2 to hire the Public Interest Legal Foundation, a conservative legal group based in Virginia, to manage a new redistricting before the 2026 election. No criteria were adopted this time. The county posted several proposed maps and held a hearing in each precinct. A final version, Map 7, appeared days before the vote. On June 3, 2025, the court adopted it 3&ndash;2 along party lines after hours of public testimony, nearly all of it opposed.")
 + figure("fw_precinct_maps", "tx4_redistricting_map.jpg",
   "A redistricting map, representing the 2025 redrawing of Tarrant County commissioner precincts",
   "District lines decide which voters are grouped together. Moving a boundary a few miles can change who wins without changing a single voter&#39;s mind.")
 + card(3, 1, "Packing, cracking, and what Map 7 did", "&#129513; The two tools of every gerrymander!",
   ["Mapmakers have two basic moves. <strong>Packing</strong> concentrates the other side&#39;s voters into as few districts as possible, so they win those seats by huge margins and waste votes. <strong>Cracking</strong> splits the other side&#39;s voters among several districts so they fall short everywhere.",
    "Map 7 used both. It moved heavily Democratic neighborhoods, many of them majority Black and Latino, out of Precinct 2 and into Precinct 1, which was already safely Democratic. That packed Precinct 1 and left Precinct 2, the seat held by Commissioner Alisa Simmons, more Republican. The intended result was a court with three Republican commissioners and a Republican judge: 4&ndash;1 instead of 3&ndash;2.",
    "There was a side effect. Commissioners serve staggered four-year terms, so residents moved from a precinct voting in 2026 into one that had voted in 2024 would wait six years between chances to vote for a commissioner."])
 + pigeon("Scout", "Aerial report, somewhere over Precinct 2",
   "I flew the old Precinct 2 boundary and the new one on the same afternoon. Bulletin from 400 feet: you cannot see a precinct line. There is no fence and no paint. And yet whole neighborhoods down there changed commissioners without moving an inch, and some of those residents now wait six years between chances to vote for one. The final map, number seven, turned up less than a week before the vote. I have had migrations with more notice.")
 + card(3, 2, "The stated purpose, and the arguments", "&#128483;&#65039; Unusually candid!",
   ["Most officials who draw favorable maps offer a neutral explanation. O&#39;Hare did not. He said publicly that the aim was partisan, telling one interviewer the point was &ldquo;to put another Republican on the commissioners court. Period.&rdquo; Republican commissioners also cited population growth and imbalance among precincts.",
    "<strong>Supporters</strong> argued that this is how redistricting has always worked: Democrats drew favorable maps when they ran Texas, the party that wins elections draws the lines, and voters can punish overreach at the ballot box. They also noted that the U.S. Supreme Court held in <em>Rucho v. Common Cause</em> (2019) that claims of partisan gerrymandering cannot be decided by federal courts.",
    "<strong>Critics</strong> argued that redrawing lines mid-decade, with no new census data and no written criteria, solely to defeat a sitting commissioner, treats voters as pieces to be moved; that the burden fell on Black and Latino neighborhoods; and that the process was rushed, with the hired firm declining to answer questions at public hearings."])
 + card(3, 3, "What the courts decided", "&#127963;&#65039; Partisan, therefore legal!",
   ["Residents sued in federal court the day after the vote, arguing the map violated the Voting Rights Act and the Fourteenth and Fifteenth Amendments by discriminating against voters of color. The League of Women Voters of Tarrant County and a local LULAC council filed a separate suit in state court.",
    "The challengers lost. A federal district judge declined to block the map in September 2025, and on October 29, 2025, the Fifth Circuit Court of Appeals agreed. The appeals court accepted that race and party are closely correlated but found the evidence showed a partisan motive, not a racial one, and partisan motives are beyond the reach of federal courts. On the six-year wait, it reasoned that the Constitution protects the right to vote but not on any particular schedule. The plaintiffs dropped the federal case in December 2025, and the state court also sided with the county.",
    "Here is the irony worth noticing. Officials&#39; candor about partisanship, which critics found most offensive, was also the map&#39;s best legal defense. Under current law, &lsquo;we did it for party advantage&rsquo; is an answer courts will accept, while &lsquo;we did it because of race&rsquo; is not.",
    "Section 6 describes what voters did with the new map."])
 + stew("My pigeons can&#39;t read a district map, but they understand territory. Here&#39;s the trick with any gerrymander: to win more seats you have to spread your own voters thinner. That works fine in a normal year. In a bad year it means you lose the close ones all at once. Hold that thought until Section 6.")
 + kc(3, 1, "Moving large numbers of one party&#39;s voters into a district that party already wins easily is called:",
   ["Cracking",
    "Packing",
    "Reapportionment",
    "Annexation"], 1)
 + kc(3, 2, "Why did federal courts allow Tarrant County&#39;s 2025 map to stand?",
   ["They found the map improved minority representation.",
    "They found the motive was partisan rather than racial, and partisan gerrymandering claims cannot be decided by federal courts.",
    "The plaintiffs filed after the legal deadline.",
    "The governor had approved the map."], 1)
 , refl="County officials said openly that the 2025 map was drawn to elect another Republican commissioner, and federal courts ruled that a partisan purpose is not something they can overturn. Explain in your own words why supporters consider that outcome legitimate and why critics consider it a problem. If you could change one rule about how local districts are drawn in Texas, what would it be and why?")

# ───────────────────────────── Section 4 ─────────────────────────────
S[4] = dict(emoji="&#128499;&#65039;", title="Where You Vote: Polling Places and Election Administration",
 los=["Describe how a Texas county decides where and how people vote.",
      "Weigh the competing arguments about cost, security, and access in Tarrant County&#39;s election decisions from 2023 to 2026."],
 body=
 P("Elections in Texas are run by counties. In Tarrant County an appointed, nonpartisan <strong>elections administrator</strong> prepares the plans, but the elected commissioners court approves the list of polling places, funds the office, and can add to its duties. Since 2019 the county has used <strong>countywide vote centers</strong>: a registered voter may cast a ballot at any polling place in the county, not just one assigned by home precinct. Both sides of the arguments below lean on that fact.")
 + P("Election administration was a priority for the new county judge from the start. Within weeks of taking office in 2023, O&#39;Hare joined the sheriff and district attorney in creating an <strong>election integrity task force</strong> to investigate fraud complaints. Two months later the county&#39;s elections administrator, who had been praised by officials of both parties and had led the county through a state audit of the 2020 election that found no significant problems, resigned, citing differences with the new judge. O&#39;Hare said he had neither asked for nor pressured the resignation. By mid-2024 the task force had received fewer than a hundred complaints.")
 + figure("fw_polling_place", "tx8_empty_polling.jpg",
   "The glass-fronted Maverick Activities Center at the University of Texas at Arlington, with students walking past",
   "The Maverick Activities Center at UT Arlington, one of the busiest early-voting sites in the county and the focus of repeated fights over campus polling places in 2024 and 2026.",
   credit="Used with permission")
 + card(4, 1, "2024: campus voting sites, bus rides, and registration drives", "&#127979; Three decisions, one pattern of argument!",
   ["<strong>Campus early-voting sites.</strong> In September 2024 O&#39;Hare proposed removing early-voting locations from several college campuses, including UT Arlington and two Tarrant County College campuses. He argued that campuses had a disproportionate share of sites given how few young people vote, that parking was poor, and that some sat close to other locations. Students and voting-rights groups noted that about one in ten early ballots in 2020 had been cast on campuses, more than 9,000 at UT Arlington alone. The county Republican chair wrote that cutting the sites would be a win for Republicans. The court voted 4&ndash;1 to keep them: both Republican commissioners sided with the Democrats, one explaining that he could not support eliminating sites that had served thousands of voters. The county party then passed a resolution aimed at the two, calling on them to support the party&#39;s leaders.",
    "<strong>Rides to the polls.</strong> The court ended county funding for free bus rides to polling places for low-income residents. O&#39;Hare said it was not county government&#39;s job to increase turnout.",
    "<strong>Registration drives.</strong> The court barred outside organizations from registering voters inside county buildings after county Republican leaders complained that left-leaning groups were holding drives there.",
    "Before the November 2024 election the county also announced sixteen security changes, including pre-numbered ballots and a task-force hotline printed on voters&#39; receipts. Election experts interviewed by local reporters called most of them sensible and raised concerns about those two."])
 + card(4, 2, "2025&ndash;2026: fewer places to vote", "&#128205; From 331 to 216, then from 316 to 224!",
   ["In August 2025 the court voted 3&ndash;2 to reduce Election Day polling sites for that November&#39;s constitutional-amendment election from 331, the number used in 2023, to 216, and to trim early-voting sites. A new state law had lowered the minimum the county must provide. Officials said the change would save about $1 million in what is always a low-turnout election. Turnout that November turned out to be about 17 percent, well above the usual odd-year figure of about 12 percent.",
    "In August 2026 the elections administrator proposed 176 Election Day sites for the midterm, down from 316 in 2022. Hundreds of residents came to the August 4 meeting, which ran about six hours. Speakers were limited to one minute, the county judge cleared the chamber after applause and chants, and a former legislator was arrested. The court unanimously set the plan aside as too small.",
    "On September 1 the court approved a revised list 3&ndash;2 on party lines: 224 Election Day sites, 92 fewer than in 2022, and 47 early-voting sites instead of 50. The Fort Worth City Council had unanimously passed a resolution opposing the cuts, national civil rights organizations sent a letter of objection, a coalition of about thirty local groups rallied at the courthouse, and a lawsuit followed."])
 + pigeon("Farm-to-Market Fred", "Filed from a stoplight on East Lancaster",
   "Traffic and transportation. The county says its Election Day sites average about a mile and a half apart. I can fly that in under two minutes. You cannot. You have I-35W. A mile and a half at 5:15 on a Tuesday, with a kid in the back seat, or with no car at all, is a different trip than a mile and a half on a spreadsheet, and the county stopped paying for the bus. Practical tip from a bird who watches intersections for a living: the county posts a live wait-time map on Election Day. Check it before you leave, and remember that you can vote at <em>any</em> site in the county, including the one with no line.")
 + card(4, 3, "The arguments, and what happened on Election Day", "&#9878;&#65039; Cost and convenience versus distance and lines!",
   ["<strong>The case for consolidation.</strong> With vote centers, two half-empty sites a mile apart can be one. The elections administrator said he &lsquo;focused on the math&rsquo; of expected turnout, that some old sites were unavailable or failed accessibility requirements, and that no commissioner influenced his list. Officials noted the county still had dozens more sites than state law required, spaced about a mile and a half apart on average, plus two weeks of early voting.",
    "<strong>The case against.</strong> Opponents argued that the county had grown since 2022 and needed more sites, not fewer; that closures fell hardest on lower-income and minority neighborhoods and on students; and that for a voter without a car, an extra mile matters. Commissioner Simmons put the criticism in one line: &ldquo;It&#39;s not about cost. This is about power.&rdquo; Critics also read the decision alongside the redistricting and the 2024 votes as a pattern.",
    "<strong>What research says.</strong> Political scientists find that moving or closing polling places raises the cost of voting and lowers turnout modestly, with the largest effects on people who have the least flexibility. Early voting and vote centers offset part of the loss.",
    "<strong>What happened.</strong> Early voting in 2026 set records. On Election Day morning the county&#39;s own tracker showed hour-long waits at about eighteen sites and waits near two hours at eight more, while other parts of the county had no lines at all. Turnout was high, and the officials who approved the cuts lost. Both sides can claim part of that: supporters, that people who wanted to vote did; critics, that voters overcame an obstacle that should not have been there."])
 + stew("Here&#39;s a test I used to give my students. Whenever somebody changes an election rule, ask three things. What problem does it solve? Who pays the cost? And would the people proposing it still want it if it helped the other side? You won&#39;t always like your own answers. That&#39;s how you know it&#39;s a good test.")
 + kc(4, 1, "Which body approved Tarrant County&#39;s list of polling places for the November 2026 election?",
   ["The Texas Legislature",
    "The Fort Worth City Council",
    "The Tarrant County Commissioners Court",
    "The Texas Education Agency"], 2)
 + kc(4, 2, "Because Tarrant County uses countywide vote centers, a registered Tarrant County voter may vote:",
   ["Only at the single polling place assigned to his or her home precinct",
    "At any polling place in the county",
    "At any polling place in Texas",
    "Only by mail"], 1)
 , refl="Tarrant County reduced its Election Day polling sites from 316 in 2022 to 224 in 2026. State the strongest argument for the reduction and the strongest argument against it. Then describe what evidence you would want to see, such as wait times, distances, costs, or turnout by neighborhood, before deciding whether the decision was justified.")

# ───────────────────────────── Section 5 ─────────────────────────────
S[5] = dict(emoji="&#128200;", title="A Special Election Surprise: Senate District 9",
 los=["Explain how special elections and runoffs work in Texas and why their results are hard to predict.",
      "Explain why the Senate District 9 result was treated as a major political event, and what it did and did not prove."],
 body=
 P("The first sign of change came in a race few people expected to matter. <strong>Senate District 9</strong> covers about half of Fort Worth and the suburbs of northern Tarrant County, including Keller and Southlake. Republicans had held it for more than three decades. Its last Republican senator, Kelly Hancock, won four terms without a serious challenge, the most recent in 2022 by about twenty points. Donald Trump carried the district by seventeen points in 2024. By every measure analysts use, it was a safe seat.")
 + P("In 2025 Hancock resigned to become the state&#39;s acting comptroller, and the governor called a <strong>special election</strong> to fill the rest of the term. Texas special elections put every candidate on one ballot regardless of party. If no one wins a majority, the top two meet in a <strong>runoff</strong>. In November 2025 a single Democrat, <strong>Taylor Rehmet</strong> &mdash; an Air Force veteran, machinists&#39; union leader, and first-time candidate &mdash; faced two Republicans: <strong>Leigh Wambsganss</strong>, a conservative activist known for organizing in suburban school board elections, and John Huffman, a former mayor of Southlake backed by millions of dollars from casino interests. Only about 17 percent of registered voters took part. Rehmet finished first with 47.6 percent, about three points short of winning outright; Wambsganss took 35.9 percent and Huffman 16.5.")
 + P("In the runoff on January 31, 2026, Rehmet defeated Wambsganss 57.3 to 42.7 percent &mdash; 54,473 votes to 40,648. Compared with the 2024 presidential result in the same district, that is a swing of roughly thirty-one points. Notice the scale: turnout was about 15 percent, so roughly 95,000 voters chose the senator for more than 900,000 residents.")
 + figure("fw_sd9_map", "tx8_i_voted.jpg",
   "A precinct map of Texas Senate District 9 shaded blue and red, with dark blue precincts in central Fort Worth, lighter blue through the middle of the district, and red precincts at the northwest and northeast edges",
   "Precinct results in the Senate District 9 special election. Blue precincts favored Rehmet and red precincts favored a Republican; darker shades mean larger margins. The Democrat ran up large margins in Fort Worth and also carried much of the suburban middle of a district drawn to be safely Republican.",
   credit="Map: Wikimedia Commons")
 + card(5, 1, "Why one state Senate seat made national news", "&#128240; Five reasons it was a big deal!",
   ["<strong>It is a big seat.</strong> Texas has only 31 state senators. Each represents more than 900,000 people, more than a member of the U.S. House.",
    "<strong>It was not supposed to be competitive.</strong> A district that votes Republican by seventeen to twenty points is the kind neither party bothers to contest. Democrats had not held it in over thirty years.",
    "<strong>The national parties made it a test.</strong> The president posted three get-out-the-vote messages for the Republican in the final two days, and the lieutenant governor&#39;s political committee sent her $300,000. When national figures put their names on a race, the result gets read as a verdict on them.",
    "<strong>The money ran the other way.</strong> The Republican outspent Rehmet many times over. Rehmet&#39;s campaign ran largely on one Democratic committee&#39;s donations and about half a million dollars from a veterans&#39; group.",
    "<strong>It was early.</strong> The runoff came nine months before the midterms, so both parties treated it as a preview. Rehmet was sworn in February 19, 2026; the state labor federation called him the first rank-and-file union member to serve in the Texas Senate."])
 + pigeon("Penny", "Filed from the money desk",
   "I watch the money. Here is the ledger for Senate District 9. First round: the candidate who finished first spent about $68,000. The two candidates he beat, and the committees behind them, spent in the millions. Runoff: he was outspent again, and the President of the United States posted about the race three times in two days. Final tally: 54,473 to 40,648. I balance the coop&#39;s books to the last sunflower seed, and I cannot make those columns agree. The lesson for your notes: a dollar buys a megaphone. It does not buy a vote.")
 + card(5, 2, "Who moved? The precinct evidence", "&#128202; Read the returns, not the headlines!",
   ["A Texas Tribune analysis of precinct results found that about 83 percent of the district&#39;s precincts (301 of 364) shifted toward the Democratic candidate compared with 2022. The largest movement came in heavily Hispanic precincts, where the Democratic margin grew by an average of 34 points. One outside estimate put Rehmet&#39;s share of the district&#39;s Hispanic vote near 79 percent, about 26 points higher than the Democratic presidential ticket received there in 2024. Hispanic Texans are a little more than one in five eligible voters in the district.",
    "Analysts offered overlapping explanations. One political scientist argued that moderate Republicans either crossed over or stayed home rather than support the more conservative of their party&#39;s two candidates. A pollster compared the mood to 2018, with weaker views of the economy and of the president, and noted Hispanic voters moving back toward Democrats. Another scholar cautioned that a January electorate might not look like November&#39;s and that neither party should assume Latino voters are theirs to keep.",
    "<strong>Reasons for caution:</strong> turnout in a January runoff is a fraction of November turnout, so the result reflects who showed up as much as who changed their mind. <strong>Reasons to take it seriously:</strong> the shift appeared across most precincts, and it was large even by the standards of special elections. One analysis found he won more than 70 percent of runoff voters who had not recently voted in either party&#39;s primary, a sign he was reaching people outside both parties&#39; bases. In this case November supplied the answer: Rehmet won a full four-year term in the 2026 general election, again defeating Wambsganss."])
 + stew("Money buys a megaphone. It doesn&#39;t buy agreement. Folks forget that every cycle, usually right after writing a big check. The fella who won this one spent about what a loaded new pickup costs in the first round.")
 + kc(5, 1, "In a Texas special election, what happens if no candidate receives a majority of the vote?",
   ["The governor appoints the winner.",
    "The candidate with the most votes wins automatically.",
    "The top two finishers advance to a runoff.",
    "The seat stays vacant until the next general election."], 2)
 + kc(5, 2, "Which fact best explains why the Senate District 9 result surprised analysts?",
   ["The district had been drawn to favor Democrats.",
    "The Democratic candidate outspent the Republican.",
    "Republicans had held the seat for more than three decades and carried the district by double digits in 2022 and 2024.",
    "The election was held on the same day as the presidential election."], 2)
 , refl="Special elections usually draw low turnout. Explain why that makes their results both easier for a motivated group to influence and harder to use as predictions. Then describe one piece of evidence from the Senate District 9 race that you find persuasive and one reason to be cautious about it.")

# ───────────────────────────── Section 6 ─────────────────────────────
S[6] = dict(emoji="&#128260;", title="November 2026: The County Changes Hands",
 los=["Summarize the results of the November 2026 election in Tarrant County.",
      "Compare explanations for the outcome, including national conditions, local decisions, and redistricting."],
 body=
 P("On November 3, 2026, Tarrant County voters replaced most of their county leadership. Commissioner <strong>Alisa Simmons</strong> defeated County Judge Tim O&#39;Hare by about 56 to 44 percent, becoming the first Democrat elected Tarrant County judge since the 1980s and the first woman and first Black Texan to hold the office. Democrat Tiffany Burks defeated the Republican district attorney. Democrats won every contested countywide race &mdash; seventeen in all &mdash; and the Democratic candidates for U.S. Senate and governor carried the county by wide margins.")
 + P("The commissioners court went from a 3&ndash;2 Republican majority to a 4&ndash;1 Democratic majority. In Precinct 2, the seat the 2025 map had been redrawn to favor Republicans, former Fort Worth council member Jared Williams defeated former state Representative Tony Tinderholt. In Precinct 4, Nydia Cardenas, an organizer who had announced her candidacy at a monthly community meet-up, defeated the Republican incumbent, who had won the seat four years earlier by more than eighteen points. Commissioner Matt Krause, who was not on the ballot, became the court&#39;s only Republican. The incoming county judge said the court would return to meeting at least twice a month.")
 + P("The change reached the county&#39;s legislative delegation too. State Senator Taylor Rehmet won a full term. Democrats flipped three Republican-held Texas House seats based in Tarrant County, one of them won by a longtime Fort Worth ISD educator over a Republican incumbent who had won by sixteen points two years earlier. Those seats were part of the statewide shift that gave Democrats a Texas House majority (Chapter 4).")
 + figure("fw_courthouse", "tx9_election_day.jpg",
   "Voters on Election Day, representing the November 2026 general election in Tarrant County",
   "November 3, 2026. Record early voting, long lines at some Election Day sites, and a result that ended forty years of Republican control of the county judge&#39;s office.")
 + card(6, 1, "When a gerrymander backfires", "&#128260; Political scientists call it a &lsquo;dummymander&rsquo;!",
   ["The 2025 precinct map was drawn to produce a 4&ndash;1 Republican court. It produced a 4&ndash;1 Democratic one. How does that happen?",
    "To win more seats, mapmakers must spread their own party&#39;s voters across more districts. That makes each district less safe. In a normal year the thinner margins hold. In a year when the electorate moves several points toward the other party, they collapse together. Political scientists nickname the result a <strong>dummymander</strong>: a gerrymander that ends up helping the party it was meant to hurt. The redrawn Precinct 2 had favored the Republican presidential ticket by about six points in 2024 &mdash; a cushion, but not a large one.",
    "People who drew or defended the map read the result differently. Commissioner Krause said the redistricting did not influence voters. That is a fair point to weigh: the same night, Republicans lost races across the state on maps that had not changed."])
 + card(6, 2, "Three explanations &mdash; and why they are not mutually exclusive", "&#129300; Avoid the single-cause trap!",
   ["<strong>National conditions.</strong> 2026 was a midterm with a Republican president. As Chapter 9 explains, the president&#39;s party usually loses ground in midterms, and Democrats won across Texas and the country. On this view Tarrant County was carried by a tide that had little to do with Tarrant County.",
    "<strong>Local decisions.</strong> Others point to choices made close to home: the precinct redistricting, the polling-place cuts, and the removals and arrests at commissioners court. After the election, eighteen Republicans, including former Mayor Betsy Price and former state Senate candidate John Huffman, signed an open letter arguing that county party leaders had driven away persuadable voters. Two days later, seventy-six party leaders and volunteers answered with their own letter defending the leadership and pointing to record turnout and fundraising.",
    "<strong>A changing county.</strong> A third view stresses long-term growth and demographic change that had been narrowing Republican margins for a decade, and the swing of Latino voters back toward Democrats.",
    "Careful analysts resist picking just one. Elections have many causes at once, and the honest answer to &ldquo;why did this happen?&rdquo; is usually a weighted combination. Commissioner Krause called the result a &ldquo;wake-up call&rdquo; for his party; whether it is a turning point or a one-year swing is exactly what the 2028 elections will test."])
 + pigeon("Stormy", "Political weather center",
   "I have evacuated for 41 storms. Eleven were real. This one was real. The forecast called for the usual midterm headwind against the president&#39;s party, which arrives most cycles as reliably as a norther in November. What no model predicted was seventeen for seventeen in a county whose top office had not changed parties in forty years. A word of caution from your weather bird, who is frequently wrong and always early: a wave is weather. It is not climate. Do not remodel the coop until you have seen 2028.")
 + defbox("&#128221; A Loose End: House District 93",
   "One Tarrant County race produced a civics lesson of its own. In House District 93 the Democratic nominee suspended her campaign in September 2026 after questions arose about whether a past felony conviction made her ineligible to serve. Her name stayed on the ballot, and she won. In December the Texas Supreme Court held that the secretary of state could determine her eligibility; the secretary of state ruled her ineligible; and the governor ordered a special election for February 2, 2027. The episode shows that winning the most votes is necessary but not sufficient: candidates must also meet the legal qualifications for office.")
 + stew("Don&#39;t let anybody sell you a one-word explanation for an election. &lsquo;Trump.&rsquo; &lsquo;Turnout.&rsquo; &lsquo;Demographics.&rsquo; Real answers come with percentages attached, and the percentages never add up as neatly as the person talking wants them to.")
 + kc(6, 1, "After the November 2026 election, what was the partisan makeup of the Tarrant County Commissioners Court?",
   ["Five Republicans and no Democrats",
    "Three Republicans and two Democrats",
    "Four Democrats and one Republican",
    "Five Democrats and no Republicans"], 2)
 + kc(6, 2, "What do political scientists mean by a &lsquo;dummymander&rsquo;?",
   ["A district map drawn by a nonpartisan commission",
    "A gerrymander that ends up helping the party it was designed to hurt",
    "A district with no registered voters",
    "A map that a court has ordered redrawn"], 1)
 , refl="This section offered three explanations for the 2026 result in Tarrant County: national conditions, local decisions, and long-term change in the county. Which do you find most convincing, and what evidence supports it? What kind of evidence from future elections would make you change your mind?")

# ───────────────────────────── Section 7 ─────────────────────────────
S[7] = dict(emoji="&#127961;&#65039;", title="City Hall: The Mayor, the Manager, and an Open Race",
 los=["Explain how Fort Worth&#39;s council-manager government divides power between elected officials and the city manager.",
      "Assess how nonpartisan city elections differ in practice from partisan county and state elections."],
 body=
 P("Walk a few blocks from the county courthouse to City Hall and the rules of politics change. Fort Worth city elections are <strong>nonpartisan</strong>: no party label appears beside a candidate&#39;s name, there are no party primaries, and elections are held in May of odd-numbered years rather than in November. Voters elect a mayor citywide and ten council members from districts, all to two-year terms with no term limits.")
 + P("The city uses the <strong>council-manager</strong> system described in Chapter 7, which works like a corporation. The council is the board of directors: it sets policy, adopts the budget, and hires one employee to carry it out. That employee, the <strong>city manager</strong>, is the chief executive. The manager hires and fires department heads, including the police chief, prepares the budget the council votes on, and runs a workforce of thousands. The mayor chairs the board and is the public face of the city, but has one vote and no veto.")
 + figure("fw_city_hall", "tx7_city_council.jpg",
   "Fort Worth&#39;s new City Hall at dusk, a glass tower behind a low council chamber with a large angled canopy",
   "Fort Worth&#39;s new City Hall. In a council-manager city the mayor is one vote among the council. Executive work &mdash; hiring department heads, preparing the budget, running services &mdash; belongs to an appointed city manager.",
   credit="Used with permission")
 + card(7, 1, "Who is the city manager, and why was he chosen?", "&#128188; The most powerful official you never voted for!",
   ["Fort Worth&#39;s city manager is <strong>Jesus &ldquo;Jay&rdquo; Chapa</strong>, who took the job in January 2025. He is the first Hispanic city manager in the city&#39;s history and describes himself as the sixth child of a single mother from a South Texas border town. He spent about twenty-five years at City Hall, rising from housing and economic development director to assistant and then deputy city manager, before retiring in 2022 to work as a consultant on projects including the Texas A&amp;M campus downtown. He succeeded David Cooke, who retired after ten years as the longest-serving manager the city has had.",
    "<strong>Why the council chose him.</strong> The council voted 9&ndash;1 in December 2024. Supporters, led by Mayor Parker, stressed experience: he knew every department and every council district, had helped steer the city&#39;s economic growth, and could start on day one in a city adding tens of thousands of residents a year. The city said 154 people applied in a national search, fourteen were presented to the council, and five were interviewed.",
    "<strong>Why two members objected.</strong> Council members Chris Nettles, who voted no, and Jared Williams, who abstained, did not attack Chapa&#39;s qualifications. They objected to the process: the search was run by the city&#39;s own human resources staff instead of an outside firm, a promised meet-and-greet for residents to see the finalists never happened, the other finalists were never named, and Chapa was announced as the sole finalist. A coalition of faith leaders and the city&#39;s Black chamber of commerce asked for a delay. Supporters replied that the search was fair and thorough and that the objections came late.",
    "The dispute is a useful reminder of what residents control in this system. You cannot vote for or against the city manager. You can only vote for the people who hire him, and judge how they went about it. His contract set his salary at $435,000."])
 + pigeon("Spindletop", "Filed from the chamber of commerce luncheon",
   "I attend for the rolls. The talk at my table was the city manager search, so here it is by the numbers: 154 applicants, 14 semifinalists, 5 interviews, 1 finalist. The interviews ran close to eight hours behind closed doors while reporters stood outside City Hall for nine. The job pays $435,000 a year plus a $7,200 car allowance, which is more than the mayor, the governor, and every pigeon I know. I struck oil once. It turned out to be salad dressing. I did not receive a car allowance.")
 + card(7, 2, "Mattie Parker and what a Fort Worth mayor can do", "&#127908; A big microphone, one vote!",
   ["<strong>Mattie Parker</strong> has been mayor since June 2021. A former chief of staff to her predecessor, Betsy Price, she was elected at age 37 and reelected in 2023 and 2025, the last time with about two-thirds of the vote against seven challengers. She is a Republican &mdash; one of the few leading a large American city &mdash; but has said she does not think emphasizing party identity makes a mayor more effective.",
    "Her tenure illustrates the range of the office. Fort Worth passed two cities to become the nation&#39;s tenth largest. The city saw the opening of a Texas A&amp;M campus downtown and the start of flood-control construction on Panther Island, and launched an open-space program aiming to conserve 10,000 acres.",
    "On divided votes the record shows the ordinary give-and-take of a council: she voted against creating a community police advisory board in 2022 (it failed 5&ndash;4), with a 7&ndash;4 majority in 2025 to suspend the city&#39;s diversity, equity, and inclusion programs to protect federal funding, and with the majority in 2026 for a higher tax rate to fund a $1.16 billion budget. The council also acted unanimously at times &mdash; adopting a moratorium on data centers and passing the resolution opposing the county&#39;s polling-place cuts.",
    "On December 3, 2026, she announced she would not seek a fourth term, saying the decision was about family rather than politics. The next mayoral election is May 1, 2027, and all ten council seats will be on the same ballot."])
 + figure("fw_council_districts", None,
   "A map of Fort Worth&#39;s ten city council districts, numbered 2 through 11, each in a different color",
   "Fort Worth&#39;s ten council districts, numbered 2 through 11 (the mayor&#39;s citywide seat is treated as District 1). Districts 10 and 11 were added in 2022.",
   credit="Map: City of Fort Worth")
 + card(7, 4, "A different way to redistrict: the city&#39;s 2022 map", "&#128506;&#65039; Compare this with Section 3!",
   ["Three years before the county redrew its precincts, the city redrew its council districts, and the two processes make an instructive pair.",
    "In 2016 Fort Worth voters amended the city charter to enlarge the council from eight districts to ten after the 2020 census. The council appointed a resident task force, which wrote ten criteria and invited residents to draw and submit their own maps; more than two dozen were considered. The central question was representation: Latinos were about a third of the city&#39;s population but had long held a single council seat, the one based in the North Side.",
    "After months of public meetings and a seven-hour work session, the council unanimously adopted a compromise on March 29, 2022, nicknamed the &lsquo;horseshoe&rsquo; map. It added District 10 in the fast-growing far north and District 11 on the east and southeast sides, drawn so that about 58 percent of its voting-age residents were Hispanic.",
    "Nobody called it perfect. Advocates warned that the Hispanic share of District 11 fell below half once citizenship was counted. Some neighborhoods were split and said they had not been consulted. One resident objected on principle to drawing districts with race in mind, and a council member predicted the map would not survive a court challenge. A colleague summed up the mood by saying no one was doing jumping jacks.",
    "Set the two cases side by side. The city&#39;s process had written criteria, citizen-drawn maps, a stated goal that was debated in the open, and a unanimous vote that left everyone a little unhappy. The county&#39;s had no criteria, an outside firm, a stated partisan goal, and a 3&ndash;2 vote. Whether the difference is one of substance or only of style is a fair question for your reflection."])
 + pigeon("Sam Houston", "Filed from a rooftop in the far north",
   "I cover housing, and I have never met a rooftop I didn&#39;t like. Fort Worth has built so many of them that voters had to add two seats to the city council just to keep up, which is how the far north got District 10. Rooftops are how redistricting starts: more people, same number of seats, somebody has to move a line. And every line lands on somebody. One neighborhood up here found itself split between two districts, and a resident said nobody told them. I once approved a rezoning just to watch the neighbors&#39; faces. I recognized the expression.")
 + card(7, 3, "Does &lsquo;nonpartisan&rsquo; mean &lsquo;no politics&rsquo;?", "&#127917; Labels off, differences on!",
   ["Reformers introduced nonpartisan city elections a century ago on the theory that there is no Republican or Democratic way to pave a street. <strong>Supporters</strong> say the system still delivers what it promised: council members who can vote issue by issue, less of the national tug-of-war, and room for cooperation across party lines.",
    "<strong>Critics</strong> make two points. Without party labels, voters lose an information shortcut, so name recognition, endorsements, and money matter more. And turnout in May elections is a small fraction of November turnout, which means a few thousand habitual voters often choose the leadership of a city of roughly a million people.",
    "An <strong>open-seat</strong> race tests both arguments. With no incumbent, more candidates run, more money is spent, and party organizations on both sides have an incentive to get involved even though no label will appear on the ballot. After a year in which the county turned over on a partisan ballot, watch how the 2027 candidates describe themselves &mdash; and who endorses them."])
 + gamebox("Try the job yourself: Texas City Manager",
   "Think running a city sounds easy? In the <strong>Texas City Manager</strong> simulation you take the manager&#39;s chair in a growing Texas city, with a fixed budget, a council to keep happy, businesses and voters pulling in different directions, and a regional crisis or two on the way. I&#39;m in there too, with the pigeons. It takes about an hour and it is a good way to feel the trade-offs this section describes.",
   "https://jaredalanstewart.com/Games-and-Simulations-/Texas%20City%20Manager%20-%20City%20Planning%20Simulation.html")
 + kc(7, 1, "Which statement accurately describes Fort Worth city elections?",
   ["Candidates are nominated in party primaries held in March.",
    "They are nonpartisan and held in May of odd-numbered years.",
    "They are held in November alongside the election for governor.",
    "Only the city manager is elected; the council is appointed."], 1)
 + kc(7, 2, "In Fort Worth&#39;s council-manager system, who hires the police chief and other department heads?",
   ["The mayor, acting alone",
    "The voters, in a citywide election",
    "The city manager, who is hired by the council",
    "The county judge"], 2)
 , refl="Fort Worth&#39;s most powerful day-to-day official, the city manager, is hired by the council and never appears on a ballot. Explain one advantage and one disadvantage of that arrangement. Then consider the 2024 hiring dispute: how much public input do you think residents should have when a council chooses a city manager, and why?")

# ───────────────────────────── Section 8 ─────────────────────────────
S[8] = dict(emoji="&#127979;", title="Who Runs the Schools? The Fort Worth ISD Takeover",
 los=["Explain the legal basis and process for a state takeover of a Texas school district.",
      "Weigh the arguments about local democratic control and state accountability in the Fort Worth ISD case."],
 body=
 P("School districts are the local governments that touch the most families, and Texans normally govern them through elected boards of trustees. In October 2025 the state set that arrangement aside in Fort Worth. Texas Education Commissioner <strong>Mike Morath</strong> ordered a <strong>state takeover</strong> of Fort Worth ISD, a district with more than 60,000 students and a budget near $1 billion. He replaced the elected trustees with a state-appointed <strong>board of managers</strong>, chaired by Pete Geren, and, in March 2026, named a new superintendent, Peter Licata, a longtime Florida educator who had briefly led the Broward County schools and had never worked in Texas &mdash; the district&#39;s fourth superintendent in four years.")
 + P("The legal trigger was narrow. Texas law requires the commissioner to act when a single campus receives five consecutive failing accountability ratings: he must either close the campus or replace the district&#39;s elected board. One Fort Worth campus crossed that line. The district&#39;s wider record gave the intervention its supporters. In 2016, 57 percent of Fort Worth ISD students met grade-level standards across subjects; by 2025 the figure was 34 percent. About one-third of students read on grade level. Nearly four in five students come from low-income families, and about two-thirds are Latino.")
 + P("Fort Worth was not the first. The state took over Houston ISD, the largest district in Texas, in 2023 under the same law, and by late 2026 eight districts were under state control, with more than a dozen others at risk of triggering the law.")
 + figure("fw_licata", None,
   "Portrait of Peter Licata, superintendent of Fort Worth ISD, in a blue suit and red tie",
   "Peter Licata, named superintendent of Fort Worth ISD by the state education commissioner in March 2026. In a takeover, the commissioner, not a locally elected board, chooses the superintendent.",
   credit="Used with permission")
 + figure("fw_fwisd", "tx7_school_district.jpg",
   "A Texas public school building, representing the independent school districts normally governed by locally elected trustees",
   "Texas school districts are &lsquo;independent&rsquo; &mdash; separate local governments with their own elected trustees and taxing power. But they are created by state law, and the state can step in.")
 + pigeon("Dewey", "Filed from the reference desk",
   "The long explanation, which nobody requested. The takeover law is House Bill 1842, passed in 2015 and now found at Texas Education Code section 39A.111. The five-year trigger was added by a Houston Democrat, Representative Harold Dutton, who was fed up with schools in his own district failing year after year while nothing changed. So: a provision written by a Democrat, enforced by a commissioner appointed by a Republican governor, replacing a nonpartisan elected board that local voters cannot bring back until the state says so. I have shelved it under &lsquo;It&#39;s Complicated.&rsquo; That section is larger than you would think.")
 + card(8, 1, "Accountability or disenfranchisement? The two cases", "&#9878;&#65039; Both sides claim the students!",
   ["<strong>The case for intervention.</strong> Supporters, including some local business and education leaders, argued that years of declining results showed ordinary local governance was not working, that children get only one chance at third grade, and that an appointed board free of electoral pressure could make hard decisions faster. District officials reported gains on a fall 2026 benchmark exam in every tested grade.",
    "<strong>The case against.</strong> Opponents &mdash; many parents, teachers, and community leaders &mdash; argued that removing an elected board over one campus&#39;s ratings disenfranchises the voters of a majority-Latino and Black district, that state-run Houston ISD has seen teacher turnover well above the state average, and that decisions about a community&#39;s schools should be made by people that community can vote out. The appointed board&#39;s own public survey showed the tension: nearly half of respondents who reported their race were white, in a district where about one in eight students is.",
    "Notice the structure of the disagreement. Neither side is against accountability, and neither is against local control. They disagree about which value should yield when the two collide."])
 + card(8, 2, "What the appointed board set out to do", "&#127919; Goals and guardrails!",
   ["In the fall of 2026 the board of managers drafted measurable goals for the superintendent &mdash; for example, raising the share of third graders meeting reading and math standards by five percentage points a year &mdash; along with limits on how he may pursue them. Draft limits included no major curriculum changes without a process for teacher feedback, no reduction in access to advanced programs or school choice, and no financially unsound operation. In the board&#39;s survey, scripted lessons ranked among the top concerns of white, Latino, and Black respondents alike. The district was also facing falling enrollment and a budget gap of nearly $50 million.",
    "Setting goals and constraints and then holding a chief executive to them is the same governance model an elected board uses, and the same one a city council uses with a city manager. The difference is who chose the board &mdash; and to whom it answers."])
 + card(8, 3, "The 2026 election changes the question", "&#128260; New governor, same statute!",
   ["Governor Gina Hinojosa campaigned on replacing Commissioner Morath on her first day in office and on ending state takeovers. The president of Fort Worth&#39;s appointed board said he expected the managers to be replaced and would respect the new commissioner&#39;s decision.",
    "Here the separation of powers matters. A governor can change the <em>commissioner</em>: she may name an acting commissioner at once, though a permanent appointee needs two-thirds confirmation from a Senate that kept its Republican majority. A new commissioner can change <em>how the law is applied</em>, including who sits on a board of managers. But only the Legislature can change <em>the law</em> that requires intervention after five failing ratings. A legislative commission has recommended raising the trigger from one campus to ten percent of a district&#39;s campuses; not every member agreed.",
    "So Fort Worth ISD enters 2027 with its direction uncertain &mdash; a real-time case of how an election, an appointment, a confirmation vote, and a statute interact."])
 + stew("Here&#39;s what I&#39;d ask at a board of managers meeting, same as I&#39;d ask an elected board: what are the goals, how will we know if you hit them, and what&#39;s the plan to hand the keys back? Appointed or elected, a board that can&#39;t answer those three isn&#39;t governing.")
 + kc(8, 1, "What triggered the state takeover of Fort Worth ISD under Texas law?",
   ["A vote of the Fort Worth City Council",
    "A single campus receiving five consecutive failing accountability ratings",
    "A petition signed by ten percent of district voters",
    "A decision by the Tarrant County Commissioners Court"], 1)
 + kc(8, 2, "Which action would require a change in state law by the Legislature, rather than a decision by the governor or education commissioner?",
   ["Appointing a new commissioner of education",
    "Replacing members of a district&#39;s board of managers",
    "Changing the rule that five consecutive failing ratings at one campus require state intervention",
    "Naming an acting commissioner"], 2)
 , refl="State takeovers set two democratic values against each other: local control by elected trustees, and the state&#39;s responsibility to make sure every child receives an adequate education. Explain in your own words the strongest argument on each side of the Fort Worth ISD takeover. Then say what conditions, if any, you think should be met before the state replaces an elected school board.")

# ───────────────────────────── Section 9 ─────────────────────────────
S[9] = dict(emoji="&#129309;", title="Civil Society: From Online Groups to Real-Life Action",
 los=["Explain how voluntary associations build social capital and draw people into political participation.",
      "Describe how online communities turn into offline community support and activism, using Tarrant County examples from across the political spectrum."],
 body=
 P("Not everything that shapes a community&#39;s politics is a government or a campaign. Political scientists use the term <strong>civil society</strong> for the voluntary associations &mdash; congregations, clubs, unions, neighborhood associations, parent groups &mdash; that sit between the individual and the state. Robert Putnam&#39;s research popularized a related idea, <strong>social capital</strong>: the networks of trust and reciprocity that form when people do things together. Communities rich in social capital tend to have higher turnout and more people willing to show up at a public meeting.")
 + P("Putnam worried that Americans were &lsquo;bowling alone&rsquo; &mdash; joining less and trusting less. Skeptics of social media go further and argue that online groups are a poor substitute for real ones: easy to join, easy to ignore. Tarrant County between 2018 and 2026 offers evidence for a more hopeful view. Again and again, groups that began as posts in a feed turned into people in a room: delivering groceries, filling a courthouse, registering voters, and running for office. The clearest example started with no political purpose at all.")
 + figure("fw_weird_moms_club", "tx15_social_media_politics.jpg",
   "The Fort Worth Weird Moms Club group page on Facebook, with the group&#39;s cartoon logo",
   "The Fort Worth Weird Moms Club began in 2018 as a Facebook group for a newcomer looking for friends. It now has thousands of members, a nonprofit structure, and a calendar of service projects.",
   credit="Image: Fort Worth Weird Moms Club group page, shown for educational purposes")
 + card(9, 1, "Case study: the Fort Worth Weird Moms", "&#128087; From a joke between two moms to a nonprofit!",
   ["In 2018 a mother who had just moved from Houston and felt isolated started a Facebook group to find friends, naming it after a joke she shared with another mom at a book club. Members describe it as a home for parents who never fit the usual PTA mold. It began with about eight women swapping outgrown children&#39;s clothes. Eight years later it has well over 3,000 members and a team of volunteer moderators.",
    "<strong>Mutual aid.</strong> The clothing swaps grew into public pop-up clothing drives, organized through a nonprofit two members founded in 2022, with a donation station at a public library. When a federal shutdown disrupted food benefits in 2025, members organized Thanksgiving grocery deliveries that fed 25 families, 127 people, paid for entirely by other members; they repeated the program in 2026. A holiday &lsquo;Wishlist&rsquo; program modeled on angel trees served 33 families and 53 children in its first year, and in 2026 members adopted 35 more families through the Facebook group itself.",
    "<strong>Fundraising and fun.</strong> The annual &lsquo;Weird Mom Prom,&rsquo; held since 2019, sold out in September 2026 and raised $7,277.60 from tickets, raffles, and sponsorships by member-owned businesses. Proceeds go to causes the members choose &mdash; a scholarship, a school theater program, local libraries &mdash; and toward a permanent community building with a food pantry and low-cost meeting space.",
    "<strong>Civic life.</strong> The group runs a Pride prom for teenagers, hosts voter-education events and meet-and-greets with local candidates, and describes itself as left-leaning. It has organized as a Texas nonprofit under Section 501(c)(4) of the tax code. Elected officials have noticed: state Senator Taylor Rehmet joined members on a grocery delivery, and the group named him an &lsquo;honorary Weird Mom.&rsquo;",
    "Chapter 11 explained why people join groups. This one began with purely <strong>solidary benefits</strong> &mdash; friendship and belonging &mdash; and added <strong>purposive</strong> ones over time. Nobody joined to deliver groceries or meet a county commissioner candidate. They joined to make a friend, and the rest followed."])
 + pigeon("Mockingbird", "Filed from the neighborhood desk",
   "I listen in on the neighborhoods. I am a pigeon; the name is aspirational. Here is one week in one Facebook group, as overheard from a power line: someone has an outgrown winter coat to pass along, someone can deliver groceries on Tuesday, someone wants to know which candidates are coming to the meet-and-greet, and someone is asking where the prom money went. ($7,277.60. Penny audited it. $293 was raffle tickets.) That is charity, logistics, politics, and accounting in a single feed, run by volunteers, for free. I also do a perfect mockingbird impression. It sounds exactly like a pigeon.")
 + figure("fw_weird_moms_rehmet", None,
   "Two women and a man in a blazer stand behind an open car trunk holding holiday-patterned tote bags filled with groceries",
   "Leaders of the Fort Worth Weird Moms with state Senator Taylor Rehmet, an &lsquo;honorary Weird Mom,&rsquo; during a holiday grocery delivery. A group that began as a Facebook page now has an elected official carrying its bags.",
   credit="Photo courtesy of Fort Worth Weird Moms")
 + figure("fw_weird_moms_groceries", None,
   "A car trunk packed with holiday groceries: boxes of cornbread stuffing, canned vegetables, fried onions, bread, and frozen turkeys, with gift bags behind",
   "What mutual aid looks like: one family&#39;s holiday groceries, bought with members&#39; donations and delivered by volunteers.",
   credit="Photo courtesy of Fort Worth Weird Moms")
 + card(9, 2, "How a feed becomes a movement", "&#128241; Four steps from online to in person!",
   ["<strong>1. Low-cost entry.</strong> Joining an online group costs one click, so groups grow quickly and reach people who would never walk into a meeting of strangers.",
    "<strong>2. Weak ties become strong ties.</strong> Sociologists distinguish casual acquaintances from close relationships. Online groups create thousands of the first kind. Face-to-face events &mdash; a clothing swap, a monthly meet-up, a prom &mdash; convert some of them into the second kind, and strong ties are what get people to do hard or risky things together.",
    "<strong>3. Organizers emerge.</strong> Moderators and volunteers learn practical skills: running meetings, raising money, coordinating schedules. Those are the same skills campaigns and advocacy groups need.",
    "<strong>4. A trigger arrives.</strong> A neighbor loses benefits, a polling place closes, a map is redrawn. A group that already exists can respond in days. A crowd of strangers cannot.",
    "Tarrant County showed each step. A weekly local-politics podcast started a monthly in-person gathering at a Fort Worth co-working space; a future county commissioner announced her candidacy there. A network of volunteers posted short videos about the redistricting that its founder says drew about 600,000 views before the vote. When the polling-place plan surfaced, a coalition of about thirty organizations put more than a hundred people on the courthouse steps on a weekday morning, and after the cuts passed, the same groups turned to getting voters to the sites that remained.",
    "<strong>The limits are real too.</strong> Clicking &lsquo;like&rsquo; is not participation, online groups can become echo chambers where members hear only agreement, and a community built on one company&#39;s platform depends on that company&#39;s rules. The groups that mattered here were the ones that got people off the screen."])
 + figure("fw_voting_rights_rally", None,
   "A line of demonstrators along a street holding handmade and printed signs reading Fight for Voting Rights, Protect Our Vote, and Vote",
   "From the feed to the street: demonstrators hold signs about voting rights. Turning out a crowd on short notice is far easier for a network that already exists.",
   credit="Used with permission")
 + card(9, 3, "Same tools, different goals: organizing across the spectrum", "&#127757; Nobody owns the playbook!",
   ["Online-to-offline organizing is not a left-wing or right-wing technique. In Tarrant County, conservatives arguably got there first.",
    "<strong>On the right.</strong> A North Texas tea party group, now called True Texas Project, has for years used email lists and meetings to turn out members; in 2024 it urged supporters to press commissioners to drop campus voting sites. In 2022 a political committee tied to a Christian conservative cellphone company recruited, funded, and elected slates of school board candidates in several Tarrant County suburbs, building on parent networks that formed during pandemic-era school disputes. Large congregations such as Mercy Culture Church have encouraged members to run for office and to turn out at public meetings. County Republican precinct chairs, all volunteers, publicly pressured their own commissioners over votes.",
    "<strong>On the left.</strong> Alongside the groups already described, organizations such as the Texas Organizing Project and student voter-registration groups at UT Arlington worked on turnout, and legal groups filed the lawsuits covered in Sections 3 and 4.",
    "<strong>Nonpartisan.</strong> The League of Women Voters of Tarrant County registers voters, publishes voter guides, observes local government, and joined the redistricting litigation. Chambers of commerce, unions, neighborhood associations, and PTAs all do versions of the same work.",
    "The lesson is not about any one group&#39;s politics. It is that organized people have more influence over local government than unorganized ones, and that the tools for getting organized have never been cheaper."])
 + card(9, 4, "What the law allows: 501(c)(3) and 501(c)(4)", "&#128220; The tax code shapes the tactics!",
   ["Once a group raises money, it has to choose a legal form, and the choice determines what it may do in politics.",
    "A <strong>501(c)(3)</strong> charity may accept tax-deductible donations but may not support or oppose candidates and may lobby only in limited ways. Food pantries, most congregations, and the clothing-drive nonprofit described above are in this category.",
    "A <strong>501(c)(4)</strong> &lsquo;social welfare&rsquo; organization may lobby freely and engage in some political activity, but gifts to it are not tax-deductible. Many civic networks, on the left and the right, operate one of each: a (c)(3) for service and education and a (c)(4) for advocacy.",
    "A <strong>political action committee</strong>, covered in Chapter 11, exists to elect or defeat candidates and must report its donors and spending to the Texas Ethics Commission."])
 + stew("I sell cacti off a card table on 287, so take this from a man who knows small operations. Every outfit in this section started with one person and a sign-up sheet. If there&#39;s something in your town that bothers you, somebody has probably already started a group about it. If nobody has, congratulations. You&#39;re the founder.")
 + kc(9, 1, "Which statement about a 501(c)(4) organization is accurate?",
   ["Donations to it are tax-deductible, and it may not lobby at all.",
    "It may lobby and engage in some political activity, but donations to it are not tax-deductible.",
    "It is a government agency created by the commissioners court.",
    "It may operate only during election years."], 1)
 + kc(9, 2, "According to this section, what most often turns an online group into an effective civic organization?",
   ["Gaining the largest possible number of followers",
    "Members meeting face to face and taking on shared projects, which builds trust and organizing skills",
    "Receiving government funding",
    "Avoiding any contact with people who disagree"], 1)
 , refl="Think of an online community you belong to or know well: a neighborhood group, a fan community, a parents&#39; group, a group chat for a class or job. Has it ever led to something in real life, such as helping a member, attending an event, or taking a position on a public issue? Using the four steps in this section, explain what it would take for that group to become a force in local government, and whether you think that would be a good thing.")

# ───────────────────────────── Section 10 ─────────────────────────────
S[10] = dict(emoji="&#128205;", title="Your Turn: Taking Part in Tarrant County",
 los=["Identify where and when Tarrant County residents can take part in local decisions.",
      "Plan a concrete act of local participation and explain its likely effect."],
 body=
 P("Everything in this trek happened in rooms that are open to you. A few hundred people at a commissioners court meeting sent a polling-place plan back for revision in a single afternoon. A low-turnout runoff decided a state Senate seat. A city council race in May can be decided by a few hundred votes. Local government is where an individual&#39;s effort goes furthest &mdash; and it is where the fewest people show up.")
 + P("The calendar matters, because local elections are scattered across the year. As this trek is written, voters in House District 93 are choosing a representative in a special election on February 2, 2027. Fort Worth elects a new mayor and all ten council members on May 1, 2027; candidates file between mid-January and mid-February, and the voter-registration deadline is April 1. Tarrant County uses countywide vote centers, so a registered voter may use any polling place in the county. Dates and locations change, so always confirm them with the Tarrant County Elections Administration before you go.")
 + figure("fw_tcc_trinity_river", "tx8_voter_registration.jpg",
   "The Trinity River Campus of Tarrant County College in downtown Fort Worth, with its round glass entrance tower",
   "Tarrant County College&#39;s Trinity River Campus sits a few blocks from the county courthouse and City Hall. Every room in this trek is within walking distance. Texas requires voters to register at least 30 days before an election; in Tarrant County, registration is handled by the Elections Administration.",
   credit="Photo: Tarrant County College")
 + card(10, 1, "Five rooms where local decisions get made", "&#128682; All of them are open to the public!",
   ["<strong>Tarrant County Commissioners Court.</strong> Sets the county budget and tax rate, approves polling places, and oversees county services. Meetings are public and allow comment on agenda items.",
    "<strong>Fort Worth City Council</strong> (or your own city&#39;s council). Zoning, police and fire, streets, water, and the city budget. Council members hold district meetings as well as regular sessions.",
    "<strong>Your school board.</strong> In Fort Worth ISD that currently means the state-appointed board of managers, which still meets in public and takes public comment.",
    "<strong>Tarrant County College District Board of Trustees.</strong> The elected board that sets tuition and the tax rate for the college you attend.",
    "<strong>Appraisal and special districts.</strong> The appraisal district that values your property, the hospital district, and the water district all hold public meetings, and several elect their boards."])
 + pigeon("Lady Bird", "Filed from a water tower",
   "It is &lsquo;messenger pigeon.&rsquo; Do not say &lsquo;carrier.&rsquo; Now. While everyone argues about the governor, a board most residents could not name is deciding where your water comes from for the next several decades. The Tarrant Regional Water District elects its directors in May, on the same calendar as the city council, when turnout is a small fraction of November&#39;s. I have opinions about your pipes. You are entitled to a vote about them. Look up your special districts. They are on your tax bill, which is how you know they are real.")
 + card(10, 2, "A participation ladder", "&#129692; Start on any rung!",
   ["<strong>Know.</strong> Find out who represents your address on the city council, commissioners court, school board, and in the Legislature. Follow a local news source that covers them.",
    "<strong>Vote &mdash; in every election.</strong> Not just in November of presidential years. Check your registration, and put the May and special-election dates on your calendar.",
    "<strong>Speak.</strong> Sign up to comment at a meeting, or send a short, specific message to the official who represents you. Local officials hear from far fewer constituents than you would guess.",
    "<strong>Join.</strong> Section 9&#39;s lesson applies: people who act through an organization &mdash; of whatever viewpoint &mdash; are heard more clearly than people who act alone.",
    "<strong>Serve.</strong> Cities and counties fill dozens of volunteer boards and commissions, and every election needs poll workers from both parties. Students are eligible for many of these roles."])
 + stew("That&#39;s the tour. You now know more about how this county runs than most people who&#39;ve lived here forty years. Don&#39;t waste it. Pick one meeting, go once, and sit in the back if you want. The pigeons and I will save you a seat.")
 + pigeon("Ma Ferguson", "Final dispatch, from the coop",
   "This is the assignment desk. The flock will be at the next meeting, and the one after that. We get the rafters. You get a chair, a microphone, and three minutes, which is three more minutes than any of us has ever been offered. Use them. That is all. Do not touch the hair.")
 + kc(10, 1, "Which of these local elections is nonpartisan and held in May?",
   ["County judge",
    "State senator",
    "Fort Worth mayor and city council",
    "District attorney"], 2)
 , refl="Choose one local decision-making body from this section and describe a specific issue you would raise with it. Who would you contact, what would you ask for, and what would make your request persuasive? Then identify the next local election in which you are eligible to vote and what you would need to do to be ready for it.")

desc = {
 1: "Why a closely divided county of two million people is a preview of Texas, who the players are, a five-year timeline, and the pigeons who cover it all.",
 2: "The county judge&#39;s powers, Tim O&#39;Hare&#39;s agenda, and the fight over who gets to speak at public meetings.",
 3: "Packing, cracking, Map 7, a candid statement of purpose, and why the courts let it stand.",
 4: "An election task force, campus voting sites, bus rides, and two rounds of polling-place cuts.",
 5: "How a first-time candidate won a seat Republicans had held for three decades, and why it made national news.",
 6: "The November 2026 results, a gerrymander that backfired, and three ways to explain what happened.",
 7: "The mayor, the city manager and how he was chosen, nonpartisan elections, and a simulation to try.",
 8: "The state takeover of Fort Worth ISD: the law, the arguments, and what a new governor can change.",
 9: "How online groups become real-life community support and activism, on the left, the right, and in between.",
 10: "Where local decisions are made, when the next elections are, and how to take part.",
}

terms = [
 ("Bellwether", "A place whose election results tend to signal where a larger electorate is heading."),
 ("Commissioners court", "The governing body of a Texas county: a county judge elected countywide and four commissioners elected from precincts."),
 ("County judge", "The presiding officer of the commissioners court; in large counties the role is executive and legislative rather than judicial."),
 ("Decorum policy", "Written rules for conduct and public comment at a governing body&#39;s meetings."),
 ("Limited public forum", "A setting, such as a public comment period, where government may set reasonable, viewpoint-neutral rules for speech."),
 ("Viewpoint discrimination", "Punishing or favoring speech because of the opinion expressed; forbidden by the First Amendment."),
 ("Qualified immunity", "A doctrine shielding officials from personal liability unless they violated clearly established rights."),
 ("Texas Open Meetings Act", "The law requiring governmental bodies to post notice, conduct business in public, and allow comment on agenda items."),
 ("Gerrymandering", "Drawing district lines to advantage a party or group."),
 ("Packing", "Concentrating the opposing side&#39;s voters in a few districts so their extra votes are wasted."),
 ("Cracking", "Splitting the opposing side&#39;s voters among districts so they fall short in each."),
 ("Mid-decade redistricting", "Redrawing district lines between censuses, usually to gain partisan advantage."),
 ("Dummymander", "A gerrymander that backfires and helps the party it was designed to hurt, typically because margins were spread too thin."),
 ("Elections administrator", "The appointed, nonpartisan county official who runs elections under the commissioners court&#39;s budget and approval."),
 ("Countywide vote centers", "A system in which a voter may cast a ballot at any polling place in the county rather than only in a home precinct."),
 ("Special election", "An election held outside the regular schedule, often to fill a vacancy."),
 ("Runoff", "A second election between the top two finishers when no candidate wins a majority."),
 ("Nonpartisan election", "An election in which candidates appear on the ballot without party labels, as in Texas city and school board races."),
 ("Council-manager government", "A city structure in which an elected council sets policy and an appointed professional manager runs daily operations."),
 ("City manager", "The appointed chief executive of a council-manager city, hired and fired by the council."),
 ("Open seat", "A race with no incumbent running."),
 ("State takeover", "Replacement of a school district&#39;s elected trustees by a state-appointed board, triggered under Texas law by five consecutive failing ratings at a campus."),
 ("Board of managers", "The state-appointed body that governs a school district during a takeover."),
 ("Civil society", "The voluntary associations that stand between individuals and government."),
 ("Social capital", "Networks of trust and reciprocity built through shared activity, associated with higher civic participation."),
 ("Mutual aid", "Members of a community directly pooling resources to meet one another&#39;s needs."),
 ("501(c)(3) / 501(c)(4)", "Tax-code categories for nonprofits: (c)(3) charities take deductible gifts but may not back candidates; (c)(4) social welfare groups may lobby freely and do limited political work, without deductible gifts."),
]

reviews = [
 ("Why is Tarrant County considered a bellwether?", "Its mix of urban, suburban, and semi-rural voters produced closely divided results for years, and it was the largest Republican-led county in Texas until Democrats won every contested countywide race in 2026."),
 ("What did supporters and critics each say about County Judge O&#39;Hare&#39;s record?", "Supporters pointed to the county&#39;s first homestead exemption, lower tax rates, a smaller budget, and support for law enforcement. Critics pointed to fewer meetings, removals and bans of speakers, the redistricting, and reduced voting sites."),
 ("What may government regulate during public comment, and what may it not?", "It may set reasonable rules on time, order, and disruption. It may not punish speakers for their viewpoint. Courts had not ruled for the removed speakers as of late 2026."),
 ("What are packing and cracking, and how did the 2025 map use them?", "Packing concentrates opponents in few districts; cracking spreads them thin. Map 7 moved heavily Democratic neighborhoods from Precinct 2 into already-Democratic Precinct 1 to make Precinct 2 more Republican."),
 ("Why did courts let the 2025 map stand?", "They found the motive partisan rather than racial, and under Rucho v. Common Cause federal courts do not decide partisan gerrymandering claims."),
 ("What were the main arguments for and against the polling-site reductions?", "For: countywide vote centers make some sites redundant, lower cost, still above the state minimum. Against: longer trips and lines, heavier effects on lower-income and minority areas and students, and a suspected political motive."),
 ("Why was the Senate District 9 result significant?", "Republicans had held the seat for more than three decades and carried the district by 17 to 20 points; a first-time, heavily outspent Democrat won by about 14, a swing of roughly 31 points, nine months before the midterms."),
 ("What is a dummymander, and how does Precinct 2 illustrate it?", "A gerrymander that backfires. The thinner Republican margins created by the 2025 map fell in a strong Democratic year, producing a 4&ndash;1 Democratic court instead of a 4&ndash;1 Republican one."),
 ("How did the city&#39;s 2022 council redistricting differ from the county&#39;s 2025 redistricting?", "The city used a resident task force, written criteria, citizen-submitted maps, and a unanimous vote to add two districts, one meant to expand Hispanic representation. The county used an outside firm, no written criteria, a stated partisan goal, and a 3&ndash;2 vote."),
 ("Who is Fort Worth&#39;s city manager, and why was the hiring disputed?", "Jay Chapa, a 25-year City Hall veteran hired in December 2024 on a 9&ndash;1 vote. Supporters cited his experience; two council members and some community groups objected to a process with no outside search firm and no public meeting with finalists."),
 ("What can a governor change about a school takeover, and what requires the Legislature?", "A governor can replace the education commissioner (a permanent appointee needs two-thirds Senate confirmation), and a commissioner can replace board managers. Changing the five-failing-ratings trigger requires a new law."),
 ("How does an online group become a real-life civic force?", "Easy entry brings people in; in-person events turn weak ties into strong ones; volunteers gain organizing skills; and when a trigger arrives the existing network can act quickly."),
]

crit = [
 "A county judge who cut taxes as promised was also the one who presided over removals of speakers and reductions in voting sites. How should voters weigh policy results against the way power is exercised?",
 "The officials who redrew Tarrant County&#39;s precinct lines said openly that the goal was partisan advantage, and that candor helped the map survive in court. Is candor about that purpose better or worse than the alternative? Should mid-decade redistricting be allowed at the local level?",
 "Countywide vote centers let anyone vote anywhere. Does that justify having fewer polling places? What data would you need to decide where sites should go?",
 "Was the 2026 result in Tarrant County mainly about national politics, local decisions, or long-term change? How would you design a study to tell the difference?",
 "Fort Worth&#39;s city manager holds more day-to-day power than the mayor but is never on a ballot. Is that a strength or a weakness of council-manager government?",
 "Under what conditions, if any, should a state replace a locally elected school board? Who should decide when local control is restored?",
 "Civic groups on the left and right use the same tools: social media, meet-ups, endorsements, turnout drives. Does the growth of ideologically aligned community groups strengthen local democracy or deepen polarization?",
]

refs = [
 link("&ldquo;Tarrant County results, 2026 election.&rdquo; <em>The Texas Tribune</em>, Nov. 3, 2026.", "https://www.texastribune.org/2026/11/03/texas-tarrant-county-results-election-2026/"),
 link("&ldquo;Tarrant County Republicans weigh their future.&rdquo; <em>The Texas Tribune</em>, Nov. 20, 2026.", "https://www.texastribune.org/2026/11/20/texas-tarrant-county-republicans-future-matt-krause/"),
 link("Tarrant County, Office of the County Judge (biography and stated accomplishments).", "https://www.tarrantcountytx.gov/en/county-judge.html"),
 link("&ldquo;In Texas&#39; biggest purple county, this far-right Republican is creating a playbook for local governing.&rdquo; ProPublica / <em>The Texas Tribune</em>, Oct. 11, 2024.", "https://www.texastribune.org/2024/10/11/texas-tarrant-county-tim-ohare-far-right/"),
 link("&ldquo;Tarrant County residents push back against bans from Commissioners Court meetings.&rdquo; KERA News, July 15, 2024.", "https://www.keranews.org/government/2024-07-15/tarrant-county-residents-push-back-against-bans-from-commissioners-court-meetings"),
 link("&ldquo;More arrests made at Tarrant County Commissioners Court.&rdquo; KERA News, Jan. 28, 2025 (decorum policy).", "https://www.keranews.org/government/2025-01-28/more-arrests-made-at-tarrant-county-commissioners-court-during-discussions-about-courtroom-behavior"),
 link("&ldquo;Free speech lawsuits against Tarrant County judge awaiting decision from U.S. appeals court.&rdquo; KERA News / Fort Worth Report, Aug. 28, 2026.", "https://www.keranews.org/news/2026-08-28/free-speech-lawsuits-against-tarrant-county-judge-awaiting-decision-from-us-appeals-court"),
 link("<em>Jackson v. Tarrant County</em>, No. 25-11055 (5th Cir. Oct. 29, 2025).", "https://www.ca5.uscourts.gov/opinions/pub/25/25-11055-CV0.pdf"),
 link("&ldquo;Tarrant County redistricting: Fifth Circuit ruling.&rdquo; KERA News, Oct. 29, 2025.", "https://www.keranews.org/government/2025-10-29/tarrant-county-redistricting-fifth-circuit"),
 link("League of Women Voters, case summary: LWV of Tarrant County and LULAC Council 4568 v. Tarrant County.", "https://www.lwv.org/node/945134"),
 link("&ldquo;GOP bid to remove polling sites from Tarrant County college campuses fails.&rdquo; <em>The Texas Tribune</em>, Sept. 12, 2024.", "https://www.texastribune.org/2024/09/12/tarrant-county-college-voting-location"),
 link("&ldquo;Tarrant County announces changes to election administration.&rdquo; KERA News / Fort Worth Report, Oct. 23, 2024.", "https://www.keranews.org/government/2024-10-23/tarrant-county-announces-changes-to-election-administration-heres-what-experts-think"),
 link("&ldquo;Texas county cuts over 100 polling sites.&rdquo; ProPublica / <em>The Texas Tribune</em>, Aug. 20, 2025.", "https://www.propublica.org/article/tarrant-county-texas-polling-sites-early-voting-cuts"),
 link("&ldquo;Tarrant County sees higher-than-normal voter turnout despite polling place reductions.&rdquo; KERA News, Nov. 6, 2025.", "https://www.keranews.org/government/2025-11-06/tarrant-county-sees-higher-than-normal-voter-turnout-despite-polling-place-reductions"),
 link("Natalia Contreras, report on the Aug. 4, 2026 commissioners court meeting. Votebeat / <em>The Texas Tribune</em>, Aug. 6, 2026.", "https://www.texastribune.org/2026/08/06/tarrant-county-tim-ohare-polling-place-voting-access-public-meeting-arrests/"),
 link("&ldquo;Tarrant County removes polling sites.&rdquo; <em>The Texas Tribune</em>, Sept. 1, 2026.", "https://www.texastribune.org/2026/09/01/tarrant-county-removes-polling-sites/"),
 "Henry E. Brady and John E. McNulty, &ldquo;Turning Out to Vote: The Costs of Finding and Getting to the Polling Place,&rdquo; <em>American Political Science Review</em> 105 (2011) &mdash; research on polling-place consolidation and turnout.",
 link("Senate District 9 special-election runoff coverage. <em>The Texas Tribune</em>, Jan. 30&ndash;31, 2026.", "https://www.texastribune.org/2026/01/30/texas-senate-district-9-runoff-rehmet-wambsganss-special-election/"),
 link("Alejandro Serrano and Apurva Mahajan, precinct analysis of the Senate District 9 runoff. <em>The Texas Tribune</em>, Feb. 6, 2026.", "https://www.texastribune.org/2026/02/06/texas-senate-district-9-taylor-rehmet-latino-voters-swing-democrats/"),
 link("&ldquo;Democratic upset in Tarrant County Senate race is a warning for Texas GOP.&rdquo; KERA News / KUT, Feb. 3, 2026.", "https://www.keranews.org/politics/2026-02-03/democratic-upset-tarrant-county-senate-warning-texas-gop"),
 link("&ldquo;Texas House and Legislature outcomes, 2026.&rdquo; <em>The Texas Tribune</em>, Nov. 3, 2026.", "https://www.texastribune.org/2026/11/03/texas-house-legislature-outcomes-control-republicans-democrats-2026/"),
 link("&ldquo;Fort Worth council finalizes decision to hire Jay Chapa as city manager amid controversy.&rdquo; KERA News / Fort Worth Report, Dec. 11, 2024.", "https://www.keranews.org/news/2024-12-11/fort-worth-council-finalizes-decision-to-hire-jay-chapa-as-city-manager-amid-controversy"),
 link("City of Fort Worth, Office of the City Manager.", "https://www.fortworthtexas.gov/departments/city-manager"),
 link("&ldquo;Begrudging acceptance: Compromise map prompts community response.&rdquo; <em>Fort Worth Report</em>, March 31, 2022 (city council redistricting).", "https://fortworthreport.org/2022/03/31/begrudging-acceptance-compromise-map-prompts-community-response-rumors-of-possible-candidates-%EF%BF%BC/"),
 link("&ldquo;2025&ndash;26 Texas&#39;s 9th Senate district special election.&rdquo; <em>Wikipedia</em> (vote totals and results map).", "https://en.wikipedia.org/wiki/2025%E2%80%9326_Texas%27s_9th_Senate_district_special_election"),
 link("&ldquo;Fort Worth Mayor Mattie Parker will not seek reelection.&rdquo; <em>The Texas Tribune</em>, Dec. 3, 2026.", "https://www.texastribune.org/2026/12/03/fort-worth-mayor-mattie-parker-will-not-seek-reelection/"),
 link("&ldquo;Fort Worth ISD superintendent and state takeover.&rdquo; Fort Worth Report / <em>The Texas Tribune</em>, March 24, 2026.", "https://www.texastribune.org/2026/03/24/texas-fort-worth-isd-superintendent-takeover/"),
 link("Jacob Sanchez, &ldquo;Fort Worth ISD board weighs superintendent goals and limits.&rdquo; Fort Worth Report / <em>The Texas Tribune</em>, Oct. 1, 2026.", "https://www.texastribune.org/2026/10/01/fort-worth-isd-school-superintendent-takeover-limits-goals/"),
 link("Megan Menchaca, &ldquo;State-appointed managers in Texas takeover school districts brace for imminent removal.&rdquo; <em>The Texas Tribune</em>, Nov. 6, 2026.", "https://www.texastribune.org/2026/11/06/texas-school-takeovers-board-managers-gina-hinojosa/"),
 link("Fort Worth Weird Moms, organization website.", "https://www.fwwmc.org/"),
 link("&ldquo;Sold-out Weird Mom Prom raises $7,277.60 for Fort Worth Weird Moms.&rdquo; <em>Fort Worth Report</em>, Sept. 29, 2026.", "https://fortworthreport.org/2026/09/29/sold-out-weird-mom-prom-raises-7277-60-for-fort-worth-weird-moms/"),
 link("&ldquo;Fort Worth Weird Moms nonprofit brings Thanksgiving meals to families in need.&rdquo; <em>Fort Worth Report</em>, Nov. 24, 2026.", "https://fortworthreport.org/2026/11/24/fort-worth-weird-moms-nonprofit-brings-thanksgiving-meals-to-families-in-need/"),
 link("&ldquo;Fort Worth Weird Moms Bring Thanksgiving to the Table for 25 Families.&rdquo; <em>Fort Worth Weekly</em>, Oct. 29, 2026.", "https://www.fwweekly.com/2026/10/29/fort-worth-weird-moms-bring-thanksgiving-to-the-table-for-25-families/"),
 link("&ldquo;How a Fort Worth moms group is making a difference in the community.&rdquo; NBC 5 Dallas-Fort Worth.", "https://www.nbcdfw.com/news/local/how-a-fort-worth-moms-group-is-making-a-difference-in-the-community-from-a-social-group-to-service-work/3331654/"),
 link("&ldquo;In Tarrant County, a Grassroots Coalition Pushes Back.&rdquo; <em>The Texas Observer</em>, 2025.", "https://www.texasobserver.org/tarrant-county-redistricting-grassroots-pushback/"),
 link("&ldquo;Advocates demand increased voting access as Tarrant County considers cutting polling sites.&rdquo; KERA News / Fort Worth Report, Sept. 1, 2026.", "https://www.keranews.org/news/2026-09-01/advocates-demand-increased-voting-access-as-tarrant-county-considers-cutting-polling-sites"),
 link("Tarrant County Elections Administration &mdash; registration, polling places, sample ballots, and results.", "https://www.tarrantcountytx.gov/en/elections.html"),
 "Robert D. Putnam, <em>Bowling Alone: The Collapse and Revival of American Community</em> (2000) &mdash; the standard source on social capital. Mark Granovetter, &ldquo;The Strength of Weak Ties,&rdquo; <em>American Journal of Sociology</em> 78 (1973).",
 link("Texas Education Code &sect; 39A.111 (state intervention after five years of unacceptable campus ratings; enacted by House Bill 1842, 2015).", "https://statutes.capitol.texas.gov/Docs/ED/htm/ED.39A.htm"),
 "Ol&#39; Stew and the Pigeon Post flock are from the Texas City Manager simulation by Jared Alan Stewart. Other image credits as noted on each image.",
]

summary = ("This special trek is a crash course in Fort Worth politics. <strong>Tarrant County</strong> was long the largest Republican-led county in Texas and a closely divided <strong>bellwether</strong>. From 2023 to 2026 County Judge Tim O&#39;Hare and a 3&ndash;2 Republican <strong>commissioners court</strong> cut taxes and spending as promised, and also used the court&#39;s ordinary powers in ways that became countywide controversies: a <strong>decorum policy</strong> and removals of speakers that raised First Amendment questions, a <strong>mid-decade redistricting</strong> in 2025 that officials said was meant to elect another Republican and that courts upheld as partisan rather than racial, and repeated reductions in <strong>polling places</strong> defended as efficient under <strong>countywide vote centers</strong> and attacked as barriers to voting. A January 2026 <strong>special election runoff</strong> flipped Senate District 9 after more than three decades of Republican control, and in November 2026 Democrats won every contested countywide race and a 4&ndash;1 majority on the court, making the 2025 map a textbook <strong>dummymander</strong>. Analysts attribute the result to some mix of national conditions, local decisions, and long-term change. At City Hall, Fort Worth&#39;s <strong>nonpartisan</strong>, <strong>council-manager</strong> government is run day to day by an appointed <strong>city manager</strong> and faces an <strong>open-seat</strong> mayoral election in May 2027. Fort Worth ISD has been under a <strong>state takeover</strong> since 2025, a case that sets local democratic control against state accountability. Beneath all of it sits <strong>civil society</strong>: groups that often begin online, build <strong>social capital</strong> in person, and end up delivering groceries, filling meeting rooms, and running candidates, on the right as well as the left. Throughout, the aim is to describe what happened and lay out the competing arguments, not to tell you which side is right.")
