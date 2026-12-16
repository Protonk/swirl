# Six knocks behind

The [visitor through 665](README.md#send-someone-to-find-out) arrived at the same time as another letter. Move it one knock. It can spend its entire life on a circuit of six places without meeting any of the old mail.

It can still change what Dido hears.

Put the letter in town 150 when the clock reads 4,096. Arrange for it to pass through 665 on an even knock. The regular callers come to this junction only on odd knocks. On 4,267 the leader passes through 668. On 4,271 somebody else will use 668. The junction has promised to remember whether the **first** subsequent arrival missed that entrance.

| Next visit to 665 after 4,267 | First subsequent arrival | Reply at 4,345 | Next report |
|---:|---:|---|---:|
| 4,268 | 4,268 | Yes | 66 |
| 4,270 | 4,270 | Yes | 66 |
| 4,272 | 4,271 | No | 66 |

The old calibration paid 74 for yes. The answer to the question is perfectly honest. All 384 old letters keep their appointments. All their switches work as before.

## Give the letter a reader

At 4,096 put Eve in town 130 at entrance 668. Ahead of her put one resident on each of as many consecutive six-place circuits as we like. Place them all at once. Leave the post running.

The old mail has already passed Eve. She goes east at exactly its mean speed, one town in 26 knocks. At each new 668 give her arrival the local date zero. Set each resident to use 665 on date 0, 2 or 4 of its own town. Getting this right at launch costs a calendar. Each additional town uses up two more places on the six-place dial.

Eve takes exactly the same road whatever we write. On reaching a junction she can feel whether she has company. She hears nothing on a private wait. Here are the local dates on which she has company. The investigator supplies the dates in this table.

| Town | Resident | Eve came alone | A letter came six knocks behind | What leaves behind Eve |
|---|---:|---|---|---|
| Even | 0 | 0, 2, 5, 13 | 0, 2, 5, 13, 14 | Keep |
| Even | 2 | — | 13 | Seat |
| Even | 4 | 4, 7, 13 | 4, 7, 13 | Invite |
| Odd | 0 | 0, 3, 9, 12 | 0, 3, 9, 12, 14 | Keep |
| Odd | 2 | 1, 9 | 1, 9, 10 | Keep |
| Odd | 4 | — | 9 | Seat |

**Keep** sends on the companion if there was one. **Seat** keeps the companion in town. **Invite** sends on the companion if one came, otherwise the resident joins Eve. Whoever follows comes to the next 668 exactly six knocks after she does. The letters choose none of this. Each takes the old exit. Exactly two arrivals trade exits after leaving.

Try date 4 in two successive towns. The same instruction invites in one and seats in the other. Restore the switches to their opening settings and both seat. The old mail has made an instruction available by passing through before the computation began.

## Count what stays at home

Take any stretch of occupied stations. Wait for Eve and any companion to leave. With one resident supplied per station, the number left behind is

$$
\text{stations} + \text{companion in} - \text{companion out}.
$$

Every internal crossing cancels. The discrepancy is at most one for any length and any program. An invitation can leave a place empty and a later station can contain two letters forever. Count across both changes and the shortage and surplus disappear.

## What is the last instruction?

Let Eve hear every call for the rest of her life. Give her the whole clock and her own route.

* In the first post put a resident on date 4 in town 130.
* In the second do the same and put another on date 4 in town 131.

Eve leaves the last occupied station with a companion in the first post and alone in the second. Her entire experience of company is identical. An empty odd station gives exactly the same calls and forwards exactly the same mail as an odd station on date 4. In both posts the companion sits down in town 131.

The hidden question concerns the boundary of the written word. A person told where to look could settle it by counting residents before launch.

[**One knock behind**](SURGERY.md) follows a stranger along the road Eve and the others have cut and rejoined.

## Why the small check suffices

Use the [translated return](../ROOM.md#what-stays-together) at 4,096. The [check](street.py) follows the actual opening roads, including waits, across two kinds of station. A station is a stretch of road and a side circuit. Some stops lie in the neighbouring town. The section beginning at 668 in town $x$ ends just before 668 in $x+1$.

* On the opening map the road has 26 places and the circuit has six. The circuit in order is 665, 1592, 594, 211, 1593, 280. The two waits are private. The places and junctions of adjacent stations are disjoint. Each spans only two towns. Exchanges within a station can permute its destinations. Its only exit still goes to the next 668.
* For all 52 knocks of the return, check every old letter on the right. None uses a side input. Where they visit the same junctions they use the opposite parity of knock from the resident. The initial side exits agree with the opening map. The return shifts two towns and preserves parity. Until Eve arrives each resident therefore takes its prescribed circuit without an exchange.
* In the first block the right packet is wholly east of town 132. The other groups remain west of 128. Towns 130 and 131 have already been vacated. Each subsequent block puts the next two stations in precisely that position, with the same exits. Eve reaches the first at the beginning of the block and the second halfway through. The old mail never comes back.
* For each road, try all three phases and an empty circuit, with and without the follower. Supply the follower at six. Catch every departure. Eve leaves at 26 and the only possible other departure is at 32. Compare all remaining named letters and all switches at 32 and 38. They agree, with no intervening departure. Nothing else can follow. This closes the induction, starting with Eve alone. The six-knock input to the next station comes from the preceding one.

The [whole-post replay](../../tests/test_street.py) also runs a single word through all sixteen cases with the original mail still moving. Run from the Swirl root.

~~~sh
python3 -m growth.lens.street
python3 -m unittest -v tests.test_street
~~~
