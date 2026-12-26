# Experiments in Swirl

[The game](#the-game) · [The drawings](#the-drawings) · [The earlier machines](#the-earlier-machines) · [Let the road change](#let-the-road-change) · [Foundations](#foundations) · [Previous addresses](#previous-addresses)

The [current work](#current-work) names the open question. The tables below group replays by subject. Dates and later revisions are in each file’s Git history. Older notes keep their single-file addresses. Choose something to take away. Each row gives a game and somewhere to look under the cover. [The long introduction](FIRST-PASS.md) walks through the experiments. The [original front page](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/README.md) keeps the earlier order of play.

## Current work

As of 25 December 2026

[Walk five. I’ll walk eleven.](together/README.md) Two travellers arrive from separate meetings. Can they join their papers safely without comparing them or waiting for news of the other desks? [Run the experiment](together/README.md#replay) or [take the next question](together/detour.md#a-question-for-the-next-watch).

## The game

| Game | What to try | Under the cover |
| --- | --- | --- |
| [Swirl for those busy doing other things](https://protonk.github.io/swirl/busy/) | Turn a slip over. The calls stay the same. What happens to the join? | [Worked moves](BUSY.md) · [Change one thing](../welcome/STEER.md) |
| [Did we pass nine?](NINE.md) | Change which two slips meet first. Can someone who missed the meeting tell? | [Play](https://protonk.github.io/swirl/nine/) · [Three slips](../swirl/nine.py) · [All first pairs](../tests/test_nine.py) |
| [Let somebody say nine](nine/penny.md) | Lend the maker one slip that cannot move. How much can you hear in the next two words? | [Listen](https://protonk.github.io/swirl/nine/#listen) · [The obstruction](../formal/Swirl/Nine.lean) · [The spare](../formal/Swirl/Penny.lean) |
| [Who heard fifteen?](../reports/relief-01/README.md) | The spare could be (1,1) or (2,2). Can another word settle which operation came first? | [Luna's order](../reports/relief-01/oral.md#08--luna) · [All 24 preparations](../reports/relief-01/check.py) |
| [After you](../figures/after-you/index.html) | Write a letter. Move both slips after folding them. | [Where the words went](AFTER-YOU.md) |
| [Come at eight](../figures/meetings.html) | Make a table for the next pair. Read the number that reaches 456. | [What survives a meeting?](MEETINGS.md) and [a receiver for longer journeys](MEETINGS-READER.md) |
| [Who may sit down](SEATED-GUEST.md) | Can a legal traveller be an impossible guest? Find why three moving pieces can miss their table. | [Guest proof](../formal/Swirl/Slip.lean) · [The return](../formal/Swirl/Return.lean) |
| [Three decisions at thirteen](MEETING-RULES.md) | Keep both columns and change the fifth call. | [The shared arithmetic](../formal/README.md) · [Meeting proofs](../formal/Swirl/Meeting.lean) |
| [Keep an appointment](appointment/README.md) | Can two travellers make an appointment a third can keep? | [Take a covered slip](https://protonk.github.io/swirl/appointment/) · [No starting table](appointment/three.py) · [The three deliveries](appointment/README.md#the-three-deliveries) |
| [When did Bob have to know?](discovery/README.md) | Can the work demand a distinction and leave the choice of distinction open? | [The Conditions of a Calculation](../papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md) · [The two placements](discovery/check.py) · [Proofs](../formal/Swirl/Discovery.lean) |
| [Two hands](two-hands/README.md) | Can I tell what happened in both hands without knowing who sent each reply? | [Four marks](two-hands/four.py) · [The shared reserves](two-hands/marks.py) · [Keep the earlier word](two-hands/earlier.md) |
| [The receipt that holds the hand](two-hands/live.md) | What gives Dido the right to act on the third zero? | [Spend the receipt](two-hands/live.py) · [Delay it or repeat it](../tests/test_two_hands_live.py) |
| [What can a mirror hand on?](reflection/README.md) | Can two marks give a stranger the means of saying a number the mirror can never write? | [A grip at 55](reflection/relief.md) · [Replay](reflection/replay.py) · [Proof](../formal/Swirl/Grip.lean) |
| [When is an empty place ready?](room/README.md) | Start with both places full. What lets another worker leave a mark? | [Two views from the pond](room/pond.md) · [Replay](room/replay.py) · [Proof](../formal/Swirl/Room.lean) |
| [Could you have walked here?](room/side.md) | Cover both smaller entries. Can a stranger with 2 and 1 leave a place for someone already travelling? | [Two refusals](room/counterfeit.md) · [Replay](room/side.py) · [Proof](../formal/Swirl/OpenDesk.lean) |
| [Already under way](underway/README.md) | Start a traveller before the appointment exists. What work can a refusal do? | [Two reflections](underway/mirrors.md) · [The stations](../swirl/underway.py) · [Replay](underway/replay.py) · [Proof](../formal/Swirl/Underway.lean) |
| [Walk five. I’ll walk eleven.](together/README.md) | Drop the private roads and the two final checks. What lengths of walk keep the next join alive? | [Exchanges](together/pair.py) · [One extra addition](together/detour.md) · [Replay](together/replay.py) · [Proof](../formal/Swirl/Together.lean) |
| [What can I leave you to do?](without-box/README.md) | Inherit a full box with old reports still coming. What can you accomplish without emptying it? | [The old channel](without-box/inherit.py) · [The handoff](without-box/alone.py) · [Every first contact](without-box/delivery.py) · [Repeating the work](../formal/Swirl/Relay.lean) |
| [The call that someone else can make](complement/README.md) | Five marks tell me that a visitor joined. Which addition needed the visit? | [Replay](complement/play.py) · [The visitor](../formal/Swirl/Complement.lean) · [Repeated visits](../formal/Swirl/Recovery.lean) |
| [What did it cost Alice to say 1800?](return-post/README.md) | Let any number of visitors in. Does her own addition still require two earlier 195s? | [Meeting orders](return-post/replay.py) · [The third mark](return-post/spare.py) · [Proof](../formal/Swirl/Before.lean) |
| [Can we spend fifty-five twice?](fifty-five/README.md) | Give the receiver all the calls and all the remaining slips. Can they count the tables used? | [Five replays](fifty-five/replay.py) · [Upper bound](../formal/Swirl/Spend.lean) |
| [Ask me tomorrow](TOMORROW.md) | Take the tables away. Can word 21 tell you whether there was a table at 20? | [Make a working table from twelve identical slips](TOMORROW.md#twelve-identical-slips) |

## The drawings

| Game | What to try | Under the cover |
| --- | --- | --- |
| [Openwork](../figures/openwork/index.html) | Watch the travellers cross the places where tables used to be. | [How the floor was laid](../figures/openwork/README.md) |
| [Tables and travellers](https://protonk.github.io/swirl/tables.html) | Stay behind after the last meeting at a table. | [One more guest at 55](TABLES.md) |
| [Routes between addresses](PASSAGE-ROUTES.md) | Why can a traveller leave the drawing forever and still go on calling? | [The bounds](../formal/Swirl/Passage.lean) · [Browser replay](../tests/passing.cjs) |
| [Thirteen, thirteen](../site/thirteen/index.html) | Exchange two callers at thirteen. Which table keeps going? | [The two roads](THIRTEEN.md) |
| [Glider](../site/glider/index.html) | Turn one slip over. What is the fifth call? | [Four calls to move one place](GLIDER.md) |
| [Freehand](../site/freehand/index.html) | Leave someone half a glider. | [The paper](FREEHAND.md) |
| [Eclipse](https://protonk.github.io/swirl/eclipse/) | Ride one of 21 gliders. What opens between calls 42 and 84? | [How to hide a crowd](ECLIPSE.md) |
| [A sky on the Klein bottle](https://protonk.github.io/swirl/sky/?align=fixed&freehand=#1/13.500/5.3.400,3.5.600/6,1) | Turn over one slip before the second 13. | [The fourth call](../figures/ant-sky/freehand/README.md#the-fourth-call) · [Pass the guest](../figures/ant-sky/freehand/README.md#pass-the-guest) |
| [A note at the meeting](CONTACT.md) | Compare [17 first](https://protonk.github.io/swirl/sky/?ant=256&motion=off&align=meeting&freehand=#1/21.100,34.200,17.300,13.400/8.9.500,5.8.600/7,1) with [13 first](https://protonk.github.io/swirl/sky/?ant=256&motion=off&align=meeting&freehand=#1/21.100,34.200,17.300,13.400/5.8.600,8.9.500/7,1). How many at mark 0? | [Ordered paper](../formal/Swirl/Paper.lean) · [One bit](../formal/Swirl/Contact.lean) |
| [Who sits after thirteen?](sixth-caller/README.md) | Catch the sixth caller without a hand. | [Clerk and stack](sixth-caller/check.py) · [Freehand replay](sixth-caller/check.cjs) · [One call between](sixth-caller/README.md#one-call-between) |
| [Torus and Klein bottle](https://protonk.github.io/swirl/pencil.html) | When does the pencil meet its own mark? | [A sign under erasure](IN-PASSING.md) |
| [A fifth point](../figures/five-returns/index.html) | Move one point across a road and repeat the walk. | [The roads](../figures/five-returns/README.md) and [the dials](../figures/five-returns/DIALS.md) |
| [How many roads at my feet?](triangles/README.md) | Take one question from Yoshimura's diamonds. Can the triangles and the vertices agree on a path? | [120 pairings](triangles/check.cjs) · [Alice's two readings](triangles/frames.cjs) |
| [Did we pass the other three?](return-road/README.md) | Take the fourth exit in one turn or four. What can arrive by the same road? | [Play](https://protonk.github.io/swirl/return-road/) · [Two trips](return-road/survey.md) · [The corners](../figures/return-road/corners.js) |
| [Ten or eleven?](return-road/hoop.md) | How far round a ring before odd and even can tell its length? | [Listen](https://protonk.github.io/swirl/return-road/#hoop) · [Quiet stock](return-road/hoop.py) · [Three calls](../formal/Swirl/Hoop.lean) |
| [The Witch of Agnesi](return-road/agnesi.md) | Can Alice hear whether two strangers meet on the same side of halfway? | [Play](https://protonk.github.io/swirl/return-road/#agnesi) · [Replay](return-road/agnesi.py) · [Proof](../formal/Swirl/Agnesi.lean) |
| [Come as late as you like](occasion/README.md) | Can two strangers tell Dido whether they agreed, if she misses both calls? | [Play](https://protonk.github.io/swirl/occasion/) · [A table](occasion/tables.md) · [Three guests](occasion/challenge.md) · [Proof](../formal/Swirl/Quiet.lean) |
| [Take away the fourth place](fourth/README.md) | What happens if a traveller passes up a meeting? | [Play](https://protonk.github.io/swirl/fourth/) · [Let this one go](fourth/again.md) · [Five moves ahead](../formal/Swirl/FiveAhead.lean) |
| [A sixth point](../figures/five-returns/index.html#six) | Keep the outer five fixed. Which walk stays put? | [Six points](../figures/five-returns/SIX.md) and [the offline pencils](../figures/five-returns/passing/README.md) |
| [In Passing](https://protonk.github.io/swirl/) | When all seven pencils return, which one has changed its mind? | [Four drawings](QUARTET.md) |
| [Two letters in a galaxy](GALAXY.md) | Reverse the turn and change the post. | [One Bit Is All You Need](../papers/one-bit-is-all-you-need/one-bit-is-all-you-need.md) |
| [Do we see the same sky?](../figures/starry-night/index.html) | Aim at a star that cannot report to you. | [The bearings](../figures/starry-night/README.md) and [the single-file player](../figures/starry-night/offline/do-we-see-the-same-sky.html) |
| [Do we see the same sky? · One ant](https://protonk.github.io/swirl/sky/) | Choose an eye. Who lit the star? | [A light that lasts five seconds](../figures/ant-sky/README.md) and [the single-file player](../figures/ant-sky/offline/one-ant.html) |
| [One filament, two skies](https://protonk.github.io/swirl/sky/?ant=256&inspect=110,256,57) | Find a Freehand paper that agrees for 57 readings. Now split mark 110 in half. | [What the ant can tell](../figures/ant-sky/filament/README.md) · [The guest at 36](https://protonk.github.io/swirl/freehand/#1/36.500.36.31//9,1) |
| [How far is a light?](https://protonk.github.io/swirl/wells/) | Ask the intervening ants for a receipt. How far can you hear on the next knock? | [What does an echo cost?](WELLS.md) · [Who is walking?](WELLS.md#who-is-walking) |
| [Which one?](https://protonk.github.io/swirl/pointing/) | Can I point out a light in your sky? | [A second astronomer](SECOND-ASTRONOMER.md) · [A walk with a notebook](POINTING.md) · [A pair of letters](POINTING.md#a-pair-of-letters) |
| [Start with a letter](https://protonk.github.io/swirl/pointing/#letter) | Let two rules predict the light. Give the sky one more step. | [Shall I take Dido's advice?](POINTING-FORECAST.md) |

## The earlier machines

| Game | What to try | Under the cover |
| --- | --- | --- |
| [The sixth ticket](../figures/three-clocks/index.html) | Let the clock that paid invite the next one. Lock the road. | [Three clocks at one desk](UNIVERSE.md) |
| [Two doors, one clock](../growth/returns.html) | Move Dido’s door. Wait for the six hundredth instruction. | [Two pennies](../growth/RETURNS.md) and [one flow](../growth/ONE-FLOW.md) |
| [Four letters home](../growth/callers.html) | Pass either caller first. Make the desk announce when the work is over. | [What the desk misses](../growth/CALLERS.md) |
| [Room for a witness](../growth/clearance.html) | Let a switch wait for an offer. Try giving every vacancy a mark. | [The offers and the price](../growth/CLEARANCE.md) |
| [Eight ticks and no bell](../welcome/one-bit/README.md) | Listen at the other end of the piece. | [The third switch](../growth/CLEARANCE.md#two-answers-at-the-third-switch) |
| [Meet me at the bell](../growth/reunion.html) | Give the receiver one penny. Require two readings on the same date. | [Two observers](../growth/EXPOSURES.md) and [their receiver](../growth/REUNION.md) |
| [How old was the street?](../growth/WHEN.md) | Make a clock out of the visits of a companion. | [The peg](../growth/PEG.md), [the watch](../growth/WATCH.md) and [the wrong date](../growth/CALENDARS.md) |

## Let the road change

| Game | What to try | Under the cover |
| --- | --- | --- |
| [The growing post](../growth/index.html) | Follow [one letter](../growth/index.html#view=rider&tag=9980). Freeze the forwarding table. | [Who went round?](../growth/LAP.md) and [the post](../growth/README.md) |
| [Too much room](../growth/room.html) | Open a seam and count first arrivals. | [The room](../growth/ROOM.md) |
| [A star of silences](../growth/tapes.html) | Take away the clock at a junction. | [The tapes](../growth/TAPES.md) |
| [Who taught the pond to turn?](../growth/turn.html) | Change one shuttle and ask a house to act on three visits. | [Direction](../growth/TURN.md), [the thirty-fourth exchange](../growth/HOUSE.md) and [invitations](../growth/INVITATIONS.md) |
| [Change any one](../growth/any-one.html) | Trade two empty envelopes. Keep every door’s record. | [The triangle](../growth/ANY-ONE.md) |
| [When to stop focusing](../growth/lens/README.md) | Send the reader just behind the road builders. | [Surgery](../growth/lens/SURGERY.md), [a clock](../growth/lens/CLOCK.md) and [its history](../growth/lens/HISTORY.md) |
| [The other lightning rod](../growth/rod/index.html) | Ask the house that missed. Try delays 33 and 34. | [The experiment](../growth/DISCHARGE.md) and [twelve prints](../growth/rod/sheet.html) |

## Foundations

| Game | What to try | Under the cover |
| --- | --- | --- |
| [Take the next deal](../welcome/README.md) | Give Dido one penny and no cards she can see. | [Dido deals](../papers/dido-deals/dido-deals.md) and [the counterfactuals](../swirl/counterfactuals.py) |
| [The first notebook](NOTEBOOK.md) | Count reds, bend a ruler, or listen to an echo twice. | [First pass](FIRST-PASS.md#reproduce-the-first-pass), [the eighth bird](FIRST-PASS.md#the-eighth-bird) and [primes](FIRST-PASS.md#what-can-dido-know-about-a-prime) |
| [Hold the tape still](SAMPLING.md) | Lose nine letters in ten. Then let zeros travel at their own rate. | [The post that manufactures a penny](../reports/fable-01/post.md) |
| [The third twenty-two](../reports/board-01/bell.md) | Ring when two decimal atoms meet inside one digit. Cover the dial except for a lamp that lights on 99. | [The two readers](../reports/board-01/bell.py) |
| [In plain sight](../figures/bluff.html) | Take the queen. Ask a friend to split the search. | [The four pictures](../figures/in-plain-sight.md) |
| [What the clock kept](../figures/tabanrng.html) | Give two nearly identical walks a finer dial. | [TABANRNG](../reports/tabanrng/README.md) |

Web links open the live players. For relative HTML links, open the files in a checkout or use [the download list](../figures/README.md). The [tests](../tests/README.md) distinguish offline Python replays from optional comparisons with other engines. The [reading room](../reading/README.md) explains which sources need a local copy. The [reports](../reports/README.md) include the readers’ own experiments, their replays and the [flight desk](../reports/flight/README.md). The [paper catalogue](../papers/README.md) pairs manuscripts with the printable editions.

## Previous addresses

The [pre-notes edition](https://github.com/Protonk/swirl/tree/pre-notes) keeps the original paths. The table maps moved notes to their new locations. Published game URLs are unchanged. Run commands in these notes from the Swirl root.

| Former path | Current location |
| --- | --- |
| `README.md` (long introduction) | [First pass](FIRST-PASS.md) |
| `EXPERIMENTS.md` | [This catalogue](README.md) |
| `AFTER-YOU.md`, `MEETINGS.md`, `MEETINGS-READER.md`, `TOMORROW.md` | [After you](AFTER-YOU.md) · [Come at eight](MEETINGS.md) · [Receiver](MEETINGS-READER.md) · [Ask me tomorrow](TOMORROW.md) |
| `TABLES.md`, `IN-PASSING.md`, `QUARTET.md`, `GALAXY.md` | [Tables](TABLES.md) · [Two pencils](IN-PASSING.md) · [Four drawings](QUARTET.md) · [Galaxy](GALAXY.md) |
| `UNIVERSE.md`, `SAMPLING.md`, `NOTEBOOK.md` | [Three clocks](UNIVERSE.md) · [Sampling](SAMPLING.md) · [Notebook](NOTEBOOK.md) |
| `onboarding/README.md`, `onboarding/one-bit/` | [Take the next deal](../welcome/README.md) · [Eight ticks and no bell](../welcome/one-bit/README.md) |
