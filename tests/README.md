# Checking Swirl

Run commands from the root of a Git checkout with Python 3.9 or later. Allow a few minutes for the complete offline suite. Only the archived flight replays need full Git history. In a shallow clone use `git fetch --unshallow` before going offline to include them.

| Task | Command |
| --- | --- |
| List the worked examples | `python3 experiments.py --list` |
| Run two examples or omit their names for all | `python3 experiments.py meetings nine` |
| Run the offline assertions | `python3 -m unittest -v` |
| Run one test module | `python3 -m unittest -v tests.test_delivery` |
| Check the paper catalogue without printing | `python3 papers/paper.py check` |
| Compare generated players with their sources | `python3 -m swirl.editions check` |
| Check a player in the browser | [Set up Playwright](#browser-checks) |
| Compare Lean, Python and JavaScript | [Run the replay](#the-arithmetic) |

The [offline workflow](../.github/workflows/checks.yml) runs examples, tests and the catalogue check on pushes and pull requests. The [Pages workflow](../.github/workflows/pages.yml) also runs the browser and language checks for publication. A push that changes only Markdown runs the offline checks and skips deployment.

After moving a page, run `python3 -m unittest -v tests.test_links`. The [link check](test_links.py) follows paths in Markdown, HTML and player templates, including Swirl’s Pages addresses and links to files on `main`. Stage new files with Git so the offline checker sees them. It checks Markdown headings, HTML anchors and known player addresses. It recognises optional PDF paths from the reading room’s manifest. Run `python3 reading/fetch.py --check` to verify the actual files.

## The arithmetic

Run `python3 formal/check.py` with Lake and Node for the [proofs and cross-language replay](../formal/README.md). The Pages workflow runs this before deployment. The two offline Python commands above can use the checked-in definitions as they stand.

After editing an exported definition in `formal/Swirl/`, run `python3 formal/check.py --write` to refresh the Python and JavaScript definitions and the receipts. Then run `python3 -m swirl.editions write`.

## Single-file editions

From the root, run the first command to see which printed players need updating. Run the second after changing a source or a shared script.

```sh
python3 -m swirl.editions check
python3 -m swirl.editions write
```

Both commands render the 15 generated players in memory. They also inspect the three hand-edited files listed in [the catalogue](../figures/README.md). They check for external scripts and stylesheets. For the HTML printers they also compare the scripts with the source files in order. A failed render or check stops the write before any file changes. Review the resulting diff and commit the sources and players together.

## Browser checks

Use Node 22 and npm. The following commands install the Pages version of Playwright outside the checkout in a new directory for this session.

~~~sh
reader=$(mktemp -d)
npm install --prefix "$reader" --no-save --ignore-scripts playwright@1.56.1
"$reader/node_modules/.bin/playwright" install chromium
export NODE_PATH="$reader/node_modules"
node tests/portable.cjs
~~~

For WebKit, install `webkit` in place of `chromium` and add `--webkit` to the test. On Linux, Playwright’s `install --with-deps` can also install system libraries.

The test stages a local copy of the Pages tree, opens a lone download and serves the site through intercepted requests. Wells must receive 161 replies after three beats in both copies. The test enters a letter in After you and toggles motion in Sky. In Eclipse it selects a pixel, narrows the window and switches between keyboard and pointer. To keep the staged files for inspection, use a new directory.

~~~sh
work=$(mktemp -d)
python3 -m swirl.stage "$work/site"
node tests/portable.cjs --site-dir "$work/site"
~~~

The [Wells browser test](../figures/wells/browser.cjs) also visits neighbouring players in the checkout. The individual tests below require Chromium unless specified.

## Did we pass nine?

Run `python3 -m swirl.nine` for the two orders of joining, a paid second
trio, and a quiet spare. Run `python3 notes/nine/listener.py` for
[the opponent and the fresh helper](../notes/nine/README.md).
Run `python3 -m unittest -v tests.test_nine tests.test_nine_spare tests.test_nine_listener tests.test_nine_edition`
to check the original paper, the portable edition, all six sevens, both orders and the
[listener's limits](../notes/nine/penny.md). Run `node figures/nine/check.cjs`
to replay Python against the browser operations, including all 269 legal
sequences of one to three actions on the original trio with both pick
orders for a join. The [Lean replay](../formal/README.md) also checks
deliveries in both languages.

Run `node figures/nine/bench.cjs` for the workbench and its links, and
`node figures/nine/ear.cjs` for all twelve covered deals. With Playwright
and Chromium, `node figures/nine/browser.cjs` plays the single-file copy.
It [interrupts two deals](../reports/relief-01/duty.md) that start with
14 and checks both second words, a fresh deal, a second tab and a reload.
Append `--live` to compare and play the published page.

## How many roads at my feet?

Run `node notes/triangles/check.cjs` for the [triangles](../notes/triangles/README.md)
at nine stations. Run `node notes/triangles/frames.cjs` to change the local
names of the two senses and check every arrival against the original roads.
The underlying examples have their own replay in `node figures/five-returns/check.cjs`.

## One turn or four?

Run `python3 -m unittest tests.test_return_road` for the [three calls](../notes/return-road/README.md),
the [hoop](../notes/return-road/hoop.md), all 256 two-state listeners and the portable copy.
The proofs and the 960 cross-language return trials are in `python3 formal/check.py`.
For the separate experiments run

```sh
node figures/return-road/check.cjs
node notes/return-road/survey.cjs
python3 notes/return-road/listener.py
python3 notes/return-road/hoop.py
node figures/return-road/hoop.cjs
```

With Playwright and Chromium, `node figures/return-road/browser.cjs` tests the
covered hands, two letters, both hoop sizes, all three stack orders and an earlier visitor.
Append `--live` to compare and play the published edition.

Run `python3 -m unittest tests.test_occasion tests.test_occasion_tables` to check
[the four arrivals](../notes/occasion/README.md), including missing helpers,
a contested seat, a moved fitting and an interrupted listener.
Run `node figures/occasion/check.cjs` for all supply orders and both
arrival orders. Run `node figures/occasion/browser.cjs` with Playwright and
Chromium for the offline edition or append `--live` to verify the publication.

Run `python3 -m unittest tests.test_fourth` for [the missed offer](../notes/fourth/again.md).
Run `python3 notes/fourth/bound.py` to check all transition tables through
three states and the four-state witness on the 34 approach.
Run `node figures/fourth/check.cjs` to compare the shortcut with single
moves. Use `node figures/fourth/browser.cjs` with Playwright and Chromium
to play both orientations, or append `--live` for the published copy.

For [the Witch of Agnesi](../notes/return-road/agnesi.md) use
`python3 -m unittest tests.test_agnesi` and `node figures/return-road/agnesi.cjs`.
These cover every ordered pair of positive unequal slips with entries through 8.
The same browser check plays the five calls and turns one or both slips over.

## The two slips

For [Swirl for those busy doing other things](../notes/BUSY.md) run `python3 -m unittest -v tests.test_busy` to compare the edition and replay the examples with the original game. Run `node figures/busy/check.cjs` for all interleavings through three moves per slip, with either no turn or one turn in each possible position, and each choice of who moves again. The check tries every undo position in those 896 histories.

With Playwright and Chromium, `node figures/busy/browser.cjs` checks the saved papers, small and large screens and the walk through to Dido's letter. Append `--live` to check the published pages.

## After you

Run `python3 -m swirl` for the [two-player game](../notes/AFTER-YOU.md) and `python3 -m unittest -v tests.test_after_you` for the [checks](test_after_you.py). The tests try every spaced spelling through 16 moves, every pair of words through four bits with zero to eight further moves each, and a second letter after the first.

## Come at eight

Run `python3 -m swirl.meetings --orders` to get the possible first replies with two extra right openings. The [checks](test_meetings.py) try every stock through twelve travellers and interleave all helper arrivals with the four- and six-traveller games. They also compare the first sixty words of the first seventeen exits, run the [receiver](../notes/MEETINGS-READER.md) for all bounds through 32, and try all three orders of the [return to eight](../notes/MEETINGS.md#one-change-of-rule).

The [Openwork checks](test_openwork.py) follow 12,871 visits across 576 tables, compare the order before and after conversion to seconds, and check the [offline film](../figures/openwork/index.html) against a fresh recording.

For [tables and travellers](../notes/TABLES.md), the [Python replay](test_passing.py) uses the slips themselves. Run `node tests/passing.cjs` to compare two replays of the browser arithmetic with the [same record](passing.json) and check every join in a pair of folds. It also tests all four outcomes at each address from 0 through 1,100 in both orientations against the generated arithmetic.

For [Thirteen, thirteen](../notes/THIRTEEN.md), run `python3 -m unittest -v tests.test_thirteen` and `node tests/thirteen.cjs`. The checks compare both queues for 48 sweeps against the [full replay](test_thirteen.py), including the 255 identical words and the first disagreement. They check that both visible states recur after another 2,000 sweeps.

For [Glider](../notes/GLIDER.md), run `python3 -m unittest -v tests.test_glider` and `node tests/glider.cjs`. The tests check four calls from each of 2,048 successive positions and two periods for 780 starting pairs. They compare both openings in the browser arithmetic and Python for 512 calls, then follow the drawing coordinates for 4,000 calls each.

For [Freehand](../notes/FREEHAND.md), run `python3 -m unittest -v tests.test_freehand` for the order of tables and [the sixth catch](../notes/sixth-caller/README.md). Run `node notes/sixth-caller/check.cjs` for the same catch and the extra deals in the page’s arithmetic.

Run `node tests/freehand.cjs` to compare both flights with Glider for 512 calls apiece, round-trip the positions through links, seat guests at stacked tables, and vary both guests’ smaller entries at tables from 3 through 32. Check the first 2,046 Fibonacci addresses starting at F2 and sample the ruler at eight screen heights.

With Playwright and its Chromium browser installed, `node tests/freehand-browser.cjs` drives the local page by touch. The [browser check](freehand-browser.cjs) compares the twelve drawings of a guest at 13 carrying 7 through 12 on either side. It opens a saved link on a fresh page, picks up pieces mid-call, cancels a hold, draws with two fingers and pinches the ruler.

For [the torus and the Klein bottle](../notes/IN-PASSING.md), run `node tests/trace.cjs`. The [checks](trace.cjs) follow both directions from all six seatings, then compare the two joins on samples along the moving pencil.

For [In Passing](../notes/QUARTET.md), run `node tests/quartet.cjs`. The [checks](quartet.cjs) trace all the turns for three through six points, check the shared roads and the refined meshes, and follow the pencils through the common return at 120 moves.

## Ask me tomorrow

Run `python3 -m swirl.tomorrow` to [take the tables away](../notes/TOMORROW.md). The [checks](test_tomorrow.py) play all 27,132 orders of the first nineteen words, try both orders of the quiet joins and arrange a shared word at each position from 2 through 200. They also search for working tables through 165 and keep twelve successive tables in service.

## Do we see the same sky?

For [Which one?](../notes/POINTING.md), run `python3 figures/pointing/lap.py` to make a diary with and without a compass and `python3 figures/pointing/letters.py` to count the first loans. Check all cyclic windows up to length three and both blade settings with `python3 -m unittest -v tests.test_pointing`. Run `node figures/pointing/check.cjs` to follow the mail and compare the exact splits.

For [the two predictions](../notes/POINTING-FORECAST.md), run `python3 figures/pointing/forecast.py` and `python3 -m unittest -v tests.test_pointing_forecast`. The JavaScript check above independently counts the successes on all 50,448 trials at each timing.

With Playwright and Chromium installed, run `node figures/pointing/browser.cjs` to play both deals, compare the letter link with a manual walk and check the compass pixels. Append `--live` to check the published copy.

For [How far is a light?](../notes/WELLS.md), run `node figures/wells/check.cjs` to compare twelve knocks with the arithmetic ledger and `node figures/wells/walk-check.cjs` to follow the appointments. Run `python3 -m unittest -v tests.test_wells` to check the receiver and its portable copy. With Playwright and Chromium installed, run `node figures/wells/browser.cjs` to test the instruments and their links to Freehand and Sky. Append `--live` to check the published player.

For [one filament, two skies](../figures/ant-sky/filament/README.md) run `node figures/ant-sky/filament/check.cjs`. Compare mark 110 on the original walk with the Freehand construction, then split the mark. With Playwright and Chromium installed, `node figures/ant-sky/browser.cjs` exercises the pixel counts, mouse and keyboard selection, search and editable links. Append `--live` for the published player.

For the [Freehand sky](../figures/ant-sky/freehand/README.md) run `node figures/ant-sky/freehand/check.cjs`. With Playwright and Chromium installed, `node figures/ant-sky/freehand/browser.cjs` checks sending a paper, sharing the sky and returning to Freehand. The [meeting comparison](../notes/CONTACT.md) checks the two counts at mark 0, acquisition, rewind and a missed appointment. The Node replay also compares all 2,048 rows after swapping two unreachable tables.

For [Eclipse](../notes/ECLIPSE.md) run `node figures/eclipse/check.cjs` to follow all 21 gliders and count their sights. Check the portable page with `python3 -m unittest -v tests.test_eclipse`. With Playwright and Chromium installed, run `node figures/eclipse/browser.cjs` for the player or append `--live` to verify the published links.

For [one ant](../figures/ant-sky/README.md), run `python3 -m unittest -v tests.test_ant_sky` to follow one light and check the portable copy. Run `node figures/ant-sky/check.cjs` to try every four-leg route, compare opposite eyes and date the peak at the eye, in the ink and on the developed plate.

## Three clocks at one desk

Run `python3 -m swirl.universe` for the [three-clock game](../notes/UNIVERSE.md) and `python3 -m unittest -v tests.test_universe tests.test_flight` for both openings. The [clock checks](test_universe.py) run every legal order at the two cuts, bracket the heat mode, try a late exposure and compare six-ticket verdicts across 64 settings. The sealed-box checks include every possible tally from 1 through 30 tickets. The player check compares the [single-file edition](../figures/three-clocks/index.html) with 768 freshly played encounters.

The [flight checks](test_flight.py) compare the exact packet bytes for all 32 original reading orders with [digests saved before the change of opening](../reports/flight/packets.sha256).

## Where does a reading come from?

| Question | Check |
|---|---|
| Does the house need a saved film to undo an exchange? | [Rewind the pond](test_house.py) with just the mail, exits and strips. |
| Could every departure agree while one house gives the opposite answer? | [Change the mark at A](test_discharge.py) and find the first visible difference in the mail. |
| Are the anonymous deliveries the ones we predicted from the roll calls? | [Follow the deposits](test_guests.py) and check the return condition on one to eight villages. |
| Can the order reverse with every house’s record intact? | [Move two empty envelopes](test_any_one.py) and follow every allowed order indefinitely. |
| Can a junction speak without being told its last visit was the last? | [Compare every prefix](test_tapes.py) on the two travelling strips. |
| Who chose the order of copies? | [Count the legal orders](test_vacancies.py) and check the mark at each local move. |
| Do two exposures with the same mean date tell the same story? | [Compare enclosures](test_one_flow.py) with substitution. [Run the full Fourier comparison](../growth/ONE-FLOW.md#replay) with a local copy of Toromi. |

## Which letter came home?

Run `python3 -m unittest -v tests.test_delivery` to compare exits and letter identities.

<details>
<summary>Expected knocks on the four-by-four post</summary>

Take the straight launch on side four, seed 25, with equal roads. [The small test](test_delivery.py) checks each knock through 48.

| Knock | Same occupied slots as at launch | Same exits | Same tags in the same slots |
|---:|:---:|:---:|:---:|
| 4 | Yes | No | Yes |
| 8 | Yes | Yes | No |
| 48 | Yes | Yes | Yes |

At eight, the occupied slots have traded their letters in six pairs and two triples. The other 366 letters are home. The switches see occupancy alone, so the next eight knocks apply the same permutation to the new company. Six applications put everybody back. [Who went round?](../growth/LAP.md#a-circuit-as-long-as-you-like) gives the argument for the switches.

Hold the switches fixed. At eight the inventory, every occupied slot and every exit agree with the live run. Rewinding works. The first disagreement is slot 9, which holds 75 where the live post has 95. The tests also let a letter use tomorrow's forwarding instructions today. Both mistakes survive a count of occupied places.

</details>

## Longer runs

These checks are independent of ordinary test discovery. Each can run from the checkout without installing Swirl.

| Command | Tools | What it checks |
|---|---|---|
| `python3 -m growth.check` | Rust and Node | Python, browser and native states at knock 29 across 52 launches, plus the observer experiments in [the post](../growth/README.md#replay-and-extend). |
| `python3 -m growth.endurance equal` | Rust | 384 letters for 2,604,200 knocks. This leaves eight knocks after whole blocks of 48. Compare every exit and tag with the short Python calculation. |
| `python3 -m growth.endurance mixed` | Rust | 196,608 letters for 5,087 knocks. Check the [survey](../growth/observations.csv) checksum at 2,048 and every tag and destination in the final inventory. |
| `python3 -m growth.endurance --browser` | Rust and Node | Run both cases. Independently play every forward knock in the browser engine and compare every final exit and tag with Rust. |

Both endurance runs count one hop per letter per knock, including private waits. Each takes a single final snapshot and rewinds every exit and tag to launch. Native elapsed time covers launch, reports, snapshot and rewind. The rate counts both directions. Peak resident memory, where available, covers that child process alone. Set `NODE` to the Node executable if needed.

## A billion letters at once

Exercise the address boundary and the sum of squared errors without allocating the whole post.

~~~sh
work=$(mktemp -d)
rustc --edition=2021 --test growth/native.rs -o "$work/kernel-tests"
"$work/kernel-tests"
~~~

<details>
<summary>Address limits and memory costs</summary>

The closed post has six letters and 24 permanent slots per junction. Each slow face adds four private waits. Side 550 holds 998,250,000 letters. Side 551 holds 1,003,704,906. At 551 the last unsigned 32-bit address is used with 70,036,918 slow faces. One more slow face exceeds the address space. With about half the faces slow, four 32-bit arrays alone would take about 80 GB, before widening any addresses.

The native player keeps its side limit of 96.

In the [open post](../growth/room.py), a different cost grows with the number of addresses ever visited. Open side four, seed 4, after 80 knocks. The local rule has 384 letters and 3,159 first-arrival records 96 knocks later. [Replay with and without that ledger](test_room.py) to check every letter and switch at each knock. A reader who opted out can still count the mail in a cell. The report that asks how many addresses have ever been visited requires the ledger.

</details>

## Other checks

The [paper catalogue](../papers/README.md#print-and-verify-the-collection) separates its offline check from a full reprint. [Two wrongs](../reports/two-wrongs/README.md) keeps the Lean and Rocq checks and their counterexamples together.
