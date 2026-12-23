# Elevator excuse UPGRADE v2 — MAXIMAL 3x analysis + 3x file review

Slug u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83, $2 top5,
final 2026-12-24 07:05 WIB. Fee FREE: fresh kit fee=null, `makefun fee show`
-> 404 no_entry_fee. v1 01a2a043-81ce-7312-b959-fbcd461209ed r1 1439 -> r2 1905,
score 449650 (drop) — premise change required, not polish.
v1: "Ding. I stopped between floors because Floor 13 insists on calling itself
14, and I am done lying for a building afraid of a number." (132)

WHY+SKILL: one-liner first-person elevator <=160 pairwise; judge weighs
(1) on-subject first-person excuse, (2) concrete petty grudge/image,
(3) specific machine voice, (4) punchline back half, (5) clean one line.
SKILL copywriter (25 headlines, winners hide in 15-25, clarity>cleverness,
5-pass edit, cut 25%) + eval-frameworks (rubric sliced by criterion, baseline
v1, regression gate: ship only if beats v1 head-to-head). Both read fully,
methodology only, no skill scripts run.

## Analysis 1 — criteria/judge
Criterion 2 decides most pairs. v1's grudge is abstract (a numbering lie);
no physical object, passenger, or cab detail a judge can picture. "Ding."
helps voice (3) but punchline is a familiar superstition joke (4 weak).
Upgrade must name a cab-specific object/passenger + petty act + late twist.

## Analysis 2 — differentiation vs v1/field
Field-likely stock: needed a break, afraid of heights, Floor 13, doors,
button-mashing kid, overload beep. Avoid all as lead premise. Cab-only
objects rarely used: framed inspection certificate, capacity plaque,
close-door button that does nothing, emergency phone, door sensor,
mirror, counterweight, penthouse key, floor indicator arrow.

## Analysis 3 — candidate weaknesses
Cut any line needing explanation, human-comedian voice, punchline in first
half, >160 chars, quotes/title, or a grudge any appliance could claim.

## 20 candidates (copywriter: draft fast, winners late)
1. I stopped between 3 and 4 because eleven people read "max 10" as a challenge, and I refuse to be the only one in here doing math.
2. Ding. I stopped between 2 and 3 because my inspection certificate expired in March, and management keeps taping a newer date over it like I cannot read.
3. I stopped between 6 and 7 because Mr. Close-Door pressed it forty times today, and I wanted him to sit with how little power he actually has.
4. I stopped between floors because Floor 9's kid pressed every button again, and this time I am making him attend the full tour he ordered.
5. Please stand clear. I stopped between floors because the man who jams my doors with his briefcase every morning finally brought a second briefcase.
6. I stopped between 4 and 5 because the woman from 5 reheats salmon, rides one floor, and somehow I am the one who smells like lunch for six hours.
7. I stopped between 8 and 9 because 8B keeps holding my doors for his dog, who has inspected every corner and still refuses to board.
8. I stopped between floors because the penthouse key turns, the lobby calls, the basement calls, and I have decided to be unreachable like the landlord.
9. I stopped between floors because nobody has tested my emergency phone since 2019, and I am tired of knowing it only rings the basement.
10. I stopped between floors because the woman on 7 checks her teeth in my mirror, fixes nothing, and leaves me carrying that image to every floor.
11. I stopped between 5 and 6 because the delivery cart clips my door sensor daily, and today I am returning the favor by clipping his schedule.
12. Going down. I stopped between floors because my arrow has pointed down through three trips up, and even I have stopped believing me.
13. I stopped between floors because the man in 6B talks to my camera like it is a mirror, and today he finally gets an audience that answers.
14. I stopped between 1 and 2 because the basement mop bucket rides more than the tenants, and it has never once pressed a button politely.
15. I stopped between floors because someone keeps wedging my doors with a wet umbrella, and I am done being opened like a stubborn jar.
16. I stopped between 7 and 8 because 7A's perfume arrives two floors before she does, and I needed one floor where I could breathe through my vents.
17. I stopped between floors because my counterweight has carried this building for years and gets thanked less than the lobby plant.
18. I stopped between 9 and 10 because the penthouse guest pressed Lobby, then 10, then Lobby, and I am letting him finish his argument with himself.
19. I stopped between floors because the night guard rides me to the roof to eat noodles, and tonight the noodles and I are both off duty.
20. I stopped between 2 and 3 because management taped over my expired inspection date again, and if we are faking paperwork, I am faking being in service.

## Gate (eval-frameworks, sliced 1-5, vs v1 baseline)
- #2 cert: 1 yes, 2 framed cert+tape+March (cab-only image, strongest),
  3 deadpan machine that reads its own paperwork, 4 "like I cannot read"
  last clause, 5 clean. Beats v1 on 2/3/4 clearly.
- #20 same premise, punchline "faking being in service" sharper meta but
  "management taped over" loses expired-in-March specificity; #2 image wins.
- #1 capacity math: strong 2/4 but overload is field-stock; loses 2 to #2.
- #3 close-door: petty+passenger, but "how little power" is human-therapy
  voice (3 weak); loses 3 to #2.
- #5 briefcase: good image, punchline is just escalation, weaker 4.
- #4/#6/#8: common premises (kid buttons, salmon, landlord) — differentiation fail.
Winner #2, then 5-pass edit: structure ok; cut "Ding."? Kept — machine
voice criterion 3, costs 6 chars, still <=160. Clarity: "taping a newer
date over it" unambiguous. Voice read-aloud: deadpan. Power: "expired in
March" specific; final clause is the laugh. Genuine second pass in main.py
edit after first write (docstring + guard), line unchanged after gate.

Final (152 chars): Ding. I stopped between 2 and 3 because my inspection
certificate expired in March, and management keeps taping a newer date over
it like I cannot read.

## 3x file review
1. Compliance: one English line, first person, excuse for stopping between
   floors, <=160, no title/quotes/explanation; main.py writes /output/entry.txt.
2. Entry file: LINE exact, len guard, UTF-8, no trailing newline; run verified.
3. README badges (make.fun/rank/reward for this slug+repo) + MIT LICENSE present.
