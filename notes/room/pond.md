# One pair out of twenty-one

In *Off by one Night(s?) at the Pond*, pages 1–2, the boat can see the lights in seven houses. A dash in the record means every light is on. A number names a dark house.

~~~text
 1   –   3   4    5   6   7
 1   –   3   4    5   6   7
 1   –   3   4+5  6   7   1
~~~

Of 147 window readings, 19 are dark and 128 are lit. House 2 never goes dark. House 1 goes dark four times and the remaining five houses three times apiece. These are observations. They leave the wiring open.

## A missing edge

Take the two drawings on page 4 as instructions to compare two histories. On nights 2 and 18 the record has all seven houses lit, then houses 4 and 5 dark together. Move the darkness of house 5 to night 2.

| What was dark | Night 2 | Night 18 |
|---|---|---|
| Printed | — | 4 and 5 |
| Changed | 5 | 4 |

Every house has kept its total. The number of times any two houses were lit together has survived for twenty of the twenty-one pairs. For houses 4 and 5 it has fallen from 16 to 15. The dark-together count has fallen from one to zero.

Auklet tried keeping the single-house totals and the other twenty pair counts fixed. [The check](pond.py) builds histories with zero, one, two and three joint dark nights for 4 and 5. More than three is impossible. Distinguishing the four totals costs at least four final states. If the question is whether they were ever dark together, a single retained yes will do. It requires a contact with both houses on the same night. A positive reading can act on arrival. A final no needs a way to know the observations have ended.

Page 7 asks how long before a switch becomes a wire. The twenty-one appearances of house 2 do not by themselves license that replacement on the next night.

## Put two places at the windows

Let a lit window mean that a resident paper is present. Give the left and right places of [the desk](README.md) the numbers 4 and 5. Try to produce the paired darkness on night 18.

Under the stated moves it cannot happen. A join leaves its result on the right. Crossing puts the sole paper on the left. Filling the right place restores two occupied places. An unsuccessful visitor leaves both as they were. [Lean checks this](../../formal/Swirl/Room.lean) in `never_both`.

Now change what a camera can register. Let a carrier lift the resident, make the addition and land the new paper. Grant a view while that carrier has the paper. The carrier costs us a place outside the two windows for the duration of the crossing.

| Two photographs of the same work | First dark | Second dark |
|---|---|---|
| After the join, after the crossing | 4 | 5 |
| Before the join, during the crossing | — | 4 and 5 |

Leave five other lights on throughout these two photographs. The ambiguity on page 4 has returned. Each window has been dark once. Only the first row shows a place where the visitor can leave a mark, in its second photograph. When **both** windows are dark the required comparison has no resident operand.

The [replay](replay.py) checks these two views against the first crossing. The camera and the choice of when it looks belong to the experimenter. The grip receives no photographs. The comparison uses two observations from the riddle. It supplies no mechanism for the other five houses or for a night's duration.

Run `python3 -m notes.room.pond` and `python3 -m unittest -v tests.test_make_room` from the repository root.
