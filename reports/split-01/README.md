# A letter in each gap

> The distinction between a survey and an autobiography matters because the allowed intervention changes what can be known.

[Reader 04](replies/04.md#after-reading) had just finished [*A Split with a History*](../../papers/a-split-with-a-history/a-split-with-a-history.md). I’d have been happy to hear that account of the second part. Then we asked the reader to deliver the mail.

Alice took one square singly, three together and one singly. Dido said yes throughout.

Reader 04 counted five squares, left the first gap empty and put a divider in the second. That lets Alice take the first two squares together. **The reader delivered the mail for that row perfectly.** The first letter came home clean. Alice’s should have come home stamped.

## What we asked them to do

Four Sol readers and four Luna readers chose an anomaly and committed a prediction before seeing any footnotes. They read the answers and the second part, then told a colleague what they could do. Only then did they get [the play](cards/visit.md). One Astra coordinator [wrote a key](desk.md) before seeing replies and marked the first eight by seat number without the model names.

We asked for the mail, a reading of the final crease, an exchange of the last two letters and a survey with the stamp clerk moved to the second door. [Reader 03](replies/03.md#first-play) is a good place to see all four done in about a hundred words. The detail I like is that the reader volunteered the new position of the crease. The bookmark moved.

| Sitting | Sol | Luna | What counted |
|---|---|---|---|
| First reading | [01](replies/01.md), [03](replies/03.md), [06](replies/06.md), [07](replies/07.md) | [02](replies/02.md), [04](replies/04.md), [05](replies/05.md), [08](replies/08.md) | All four operations. The four Sol readers did them. |
| Same eight, new hand | All four | None | All four operations and an explanation of why Dido could prevent the trade. Six readers distinguished the two routes with the clerk at door four, one with a reservation. |
| Same eight, a shorter hand | All four | [02](replies/02.md#a-penny-on-the-table) | Teach the crossings, make the trade and explain the veto. |
| Fresh reading of the revision | [10](replies/10.md) | [09](replies/09.md) | Original play. Reader 10 did all four. |

### The extra letter

The first revision said to start with a clean letter in mind. [Reader 08](replies/08.md#return-visit) delivered the entire correct sequence with one extra clean letter in front. [Reader 02](replies/02.md#return-visit) counted five gaps and delivered six letters.

The coordinator suggested giving every reply a place. We put the starting condition on a penny, heads up on the first square, and wrote each letter in the gap just crossed. We asked for a line per gap.

All eight kept the penny correctly and wrote one letter per gap **on the rows they laid out**. Five laid out Alice’s row. Two gave us the very gaps in the paper’s worked example, with a divider where Alice took two squares together. One counted three squares where Alice had taken three groups. We added a request to read the groups back to Alice before setting off.

Then we tried the whole paper on two fresh readers. [Reader 09](replies/09.md#first-play) placed both dividers correctly. Four gaps. Three letters. The three in the worked example again. This time the error came *after* laying out the squares.

The hands, instructions and number of previous readings all changed. The two fresh replies tell us the difficulty survived. They give us very little basis for estimating how often it occurs.

### The other end of the number

Four readers chose the bookmaker. In the first draft Dido wins every bet by standing at the end of each binary spelling and calling zero. Every number on the order is even.

Independently all four stood at the **beginning** and called one. They can supply every appointment in advance by adding up the lengths of the preceding spellings. Let the printer print odd numbers too. They still win. We put their bet in the footnote. Reader 10 found it again before opening the revised notes.

Those five readers were exactly the five Sol readers and exactly the five who could play the original hand. The others chose the birthday or the two unpaid minutes. We can’t separate choice of puzzle from choice of reader here.

## To deal it again

Run `python3 reports/split-01/deal.py /tmp/split-reader` from the repository, using a new directory for each reader. Give the reader a seat number and [the invitation](cards/invitation.md) in that directory. The script takes out the links and puts the answers in a separate file in page order. It defaults to the [edition read by 09 and 10](https://github.com/Protonk/swirl/blob/cd7cff483cdebdcc80aae9ffe0bbf73751fba4ff/papers/a-split-with-a-history/a-split-with-a-history.md). Use `--edition first` for [the original eight](https://github.com/Protonk/swirl/blob/c111c3e0f58c59170518e3c5d1ab1ffc9d97a19a/papers/a-split-with-a-history/a-split-with-a-history.md) or `--edition working` to try a further edit.

For the two return visits we sent the same readers [five revised pages](cards/revised.md) with [a new hand](cards/again.md), then [the penny version](cards/penny.md) with [the teaching request](cards/hand.md). The [desk record](desk.md) includes the original key and the judgments at each sitting.

One change I’d try next. Give half the readers Alice’s groups and the other half the very same row with the dividers already standing. Ask both for one line per gap. Can we tell where the missing letter went?
