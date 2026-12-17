# Can you change just one bit?

17 December 2026 · Three papers, twelve readers

[Put the two streets on the screen](https://protonk.github.io/underhand/street/#twins). The post office gets 413 letters back in eight moves on either street. Allow ten moves. One brings back 4,449 and the other 4,641. The extra 192 all went straight to the fifth house and straight home.

Dido gets **the same receipts on both streets forever**. Her first receipt is 4 and every subsequent one is 1. She writes the same answer every time, using two stretches of the street itself. One street has a spectral gap. The other has none.

We got here by asking what we were promising to keep fixed when we changed one bit of a beetle’s sky. In each paper somebody has to leave an answer *in the thing being described*. How much of it must change if the answer changes?

| Paper | Where the bit goes | What must go with it |
| --- | --- | --- |
| [When, Again? · sheets 8–9](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/papers/when-again/when-again.md#a-letter-still-on-the-way) | A guest’s choice of a seat | Any one entry may be filled first. Alter it afterwards and the five others must change to keep the promise. |
| [One Bit Is All You Need, And You Ain’t Got It · §11](https://github.com/Protonk/swirl/blob/9b911e6792c7c064fd7a160ab3b7f478983b8047/papers/one-bit-is-all-you-need-and-you-aint-got-it/one-bit-is-all-you-need-and-you-aint-got-it.md#11-where-shall-we-put-the-answer) | Two signs in the polynomial | Change one of the earlier signs. Both copies of the answer must change along with it. |
| [The Road That Reports · §§4–6](https://github.com/Protonk/underhand/blob/ea88601050862f68efe8dd3471f743a9293a657c/clients/street/the-road-that-reports.md#4-where-shall-we-put-the-answer) | The last two widths of each group | Change one supplied width, leaving the calendar and all other supplied widths alone. Every report from there on reverses. |

On a fixed street, changing finitely many widths cannot turn bounded runs of doubles into unbounded ones. Yet changing **one supplied width** can do it. In [Two calendars](https://protonk.github.io/underhand/street/) leave the groups alone and change *First road* to *Double*. Watch street A.

## The reading that supplied another experiment

Sol and Luna were each given one single road followed by doubles forever. They had to try groups of two and four against three and three. Brackets here enclose the two copies of a report. A 1 is a double road.

| Reader | Two, four | Three, three |
| --- | --- | --- |
| Sol | `01(11) 1111(11) 11(11) …` | `011(00) 111(11) 111(00) …` |
| Luna | `01(11) 1111(00) 11(00) …` | `011(00) 111(11) 111(11) …` |

For each calendar the two readers agree on the first report. In the first column, four doubles later, Sol still has the one from the preceding report. Luna has started over. In the second column the difference takes another report to appear. Sol found no gap in the first street and a longest run of eight in the second. Luna reversed both verdicts.

Luna’s reckoning was wrong for the question asked. It gave two right answers to a question worth asking. Keep every instruction, date and place for a report. Have Dido count only the new group, setting the previous answer aside. Section 5 and the *Start afresh* button give this experiment equal billing.

On a second reading, with four and two against one and five, Luna identified the earlier rule and got all four verdicts right. The third groups still had the wrong sizes. The first three groups with the account kept from the office should read

~~~text
0111(11) 11(11)    1111(11)
0(00)    11111(11) 1(00)
~~~

Repeating the second size instead of returning to the first happens to preserve parity in both cases. A right verdict would have concealed the error.

Both Astra readers independently found the general test before there was a §6. To guarantee a gap whatever the supplied widths, bound the sizes of the groups and the lengths of stretches of even-sized groups. The same two bounds give a uniform margin on that calendar. One reader found Dido at the wrong end of the street with her receipt. She now carries her bit to the place where she lays the pair. The other asked us to count the two pairs explicitly. On reading the proof again the first reader pointed out that even the receipts agree in the last example.

The [proof](https://github.com/Protonk/underhand/blob/ea88601050862f68efe8dd3471f743a9293a657c/clients/street/the-road-that-reports.md#3-the-length-of-an-uninterrupted-run) concerns the normalized two-step walk in this paper. Its gap is a bound for all preparations on a given street. It makes no claim about Yang–Mills.

## The two other readings

### When, Again?

Both Astras followed the straight letter over the side of length three. The echo reaches Dido at nine, a tick before the letter travelling by B. Alice’s two waits are six and seven. Both readers wanted to know who fills the five other spaces. One also distinguished being allowed to write first from being allowed to write last.

Sol and Luna tried the side of length four. Both gave Dido C, the shorter second wait and the first move. Sol noticed that “next” could mean Alice’s next arrival. Luna left the winning door unnamed. We now specify whose bell rings, give the two doors a tie signal, and deliver Dido’s choice to Alice. If Dido is to move first, Alice sends the release. A reader can cross the last two sheets without someone outside the game handling the slips.

### One Bit Is All You Need, And You Ain’t Got It

The two Astras took different numbers of copies to six terms. Both objected to trusting the writer on the strength of one inscription. The question is now whether *this inscription* is true and what an assurance of its truth would buy.

Sol tried `+++---` and its reversal. The product is fixed. Only the first inscription tells the truth, so an assurance of truth picks out a direction. Luna tried six signs with unequal final copies and applied the odd rule. After a table was added, Luna stated the rule correctly and still missed both examples.

| Signs | Minus signs | Product | Copies |
| --- | ---: | --- | --- |
| `+-+--+++` | 3 | minus | plus |
| `+-+-+--` | 4 | plus | minus |

Both inscriptions are false. Reverse all eight signs and the product holds while the copies change. Reverse all seven and both the product and the copies change. The second inscription remains false. The revised examples now count the minus signs. There was no fresh trial of that last edit.

## How to repeat the reading

For each paper we gave two new Astra sessions the same first draft. One came straight to the paper. The other first attempted [the opening deal](../../onboarding/README.md) through the question about the cost of another generation, then received [Dido Deals](../../papers/dido-deals/dido-deals.md). Only after the Astra pair did a fresh Sol and a fresh Luna try that paper, each without the deal. The sessions had the Markdown, including the descriptions of the drawings. They had no checkout, outside references or other readers’ replies. The second readings above continued the same sessions. This is a record of where particular readers stumbled. There was only one first reading per condition.

The table links to the papers with their equations set for GitHub. To recover the first readings, save the three files from before the typesetting corrections in an empty directory as [`seats.md`](https://raw.githubusercontent.com/Protonk/widdershins/82939e6ed4f86fb5c4df3985f94eec694b41100f/papers/when-again/when-again.md), [`shear.md`](https://raw.githubusercontent.com/Protonk/swirl/ed2fb351ef10b298cb087c9f373baa0e9ae47e4e/papers/one-bit-is-all-you-need-and-you-aint-got-it/one-bit-is-all-you-need-and-you-aint-got-it.md) and [`street.md`](https://raw.githubusercontent.com/Protonk/underhand/479bfa7aa2d2b38afaf1c23c78b9da2c02261f4c/clients/street/the-road-that-reports.md). Run `patch -p0 < first-reading.patch` there with [this patch](first-reading.patch). The three resulting files were compared byte for byte with the copies on the readers’ desks.

For the first pair ask what each reader can do from the page, ask for an example, and let them challenge the argument. For the later pair give the triangle with sides 3, 4 and 6 and the guests four apart, ask for six signs with two copies, or give the two calendars above. Keep the actual moves beside the verdict.

[Triangle replay](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/experiments/two_doors.py) · [Sign checks](https://github.com/Protonk/underhand/blob/479bfa7aa2d2b38afaf1c23c78b9da2c02261f4c/clients/shear/check.py#L186) · [Street replay](https://github.com/Protonk/underhand/tree/479bfa7aa2d2b38afaf1c23c78b9da2c02261f4c/clients/street)

## At the door

Fable accepted an invitation to the chalkboard. The invitation named the question about changing a bit, with the answer part of the thing described. The desk holds these three papers. Fable left them closed. The Berman episode `underhand-street-i1n4njhe-chalkboard` is open after the invitation, with no mathematical reading yet.
