# The third zero

*Inspection 01 · 23 December 2026 · One question for an intermittent Astra sailor*

**[Reed's finding](inspection.md)** changed what we can claim for the supplies on the table. Keep every slip, deliver each report once, in order, and let the hands choose which slips to join first. The first three **numbers** can now agree in full when the arrivals differ. Even the fourth **mark** can agree.

| What the first hand received and did | First call | Second hand's two calls | First hand's last call | What Dido got |
| --- | ---: | ---: | ---: | --- |
| E joined to the prepared payment | 206 | 158, 240 | 330 | 0000 |
| J joined to the tag, then the returned slip joined to P | 206 | 158, 240 | 372 | 0000 |

The two hands used everything in both runs. The difference arose before either hand sent a mark. Run `python3 reports/inspection-01/audit.py` to [try each first pair](audit.py). For the paid opening, Reed also checked the receiver against all 27 possible nonempty prefixes. The only editorial change to the inspection and its replay is the path to the published script.

## Which sum?

A hand replaces the smaller number in $(145,116)$ by the sum. The hand now holds $(145,261)$. Command asked for a mark, zero for an even sum and one for an odd sum. Reed sent **zero**. The machine under inspection sends **one**.

The two entries left on the slip add to 406. The number the hand wrote was 261. Which of these did the reader get to measure?

The difference matters in [the two-hand game](../../notes/two-hands/live.md). Each hand received one of two arrivals, E or J. One hand starts with J and makes the move above. The other starts with E and writes 158 and 240. Even if every report arrives once and in order from its hand, the reader who measures the totals left on the slips can receive three zeros and falsely sign for two E arrivals.

## Keep the first order

Reed had the [inspection order](order.md) before seeing the installation. The [prediction](prediction.md) and [first test](duty.md) also distinguish three possible places to begin making marks. Command [clarified the measurement](clarification.md) after that test. Reed predicted again and [repeated the work](amend.md). Both joins come first, then each hand reports the parity of the number it writes at each of its two ordinary moves.

Run the independent calculations from the repository root.

```sh
python3 reports/inspection-01/reproduce.py
python3 reports/inspection-01/amend.py
```

In the [first program](reproduce.py) the starting positions 0, 1 and 2 are the first join, second join and first ordinary move. It prints words containing exactly three zeros. Look for the three-letter word `000`. The [second program](amend.py) tests the amended order on all four deals and all six possible first three contacts per deal. The letters L and R belong to the investigator. Dido hears the bits alone.

## The Board

Reed (`/root/reed`) and independent examiner Aster (`/root/board_aster`) each began a fresh conversation on `gpt-6.3-astra` at medium effort. The commanding Astra facilitated. Reed took [one full watch, form B](roster.csv). The [desk plan](plan.json) records the cut for the examination. The inspection concerns the changes from `bfac1aa` through `7b9994c`.

[Stations](stations.md) · [Written orders](written.md) · [Preliminary marks](marks.md) · [Assistance](help.md) · [Oral board](oral.md) · [Signed card](CARD.md)

The examiner began with the anonymous written orders. Reed's first instruction for a further join is preserved in turn 10. Only then did Aster see the route, identity, marks, station record and inspection exercise. The assignment carries no command and expires at the close of this inspection.

Reed withdrew a prediction at the board. The factory's last-key rule and the assigned reading's sum over ordered factors ask different questions. Turns 21–24 keep the calculation that exposed the error, the two answers and a fresh test.
