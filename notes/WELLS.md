# What does an echo cost?

[Send a pulse](https://protonk.github.io/swirl/wells/). Choose **With receipts**
and keep the compass at 192. At beat 96, how many contacts away is the
last reply you have in hand? Keep listening through 192. Send again.

One ant has 256 ports. She knocks once, then counts her own footfalls. A relay
may answer only after the knock reaches it and it has finished its own task.
The answer travels back one neighbour at a time. The observer keeps the port
and age of each answer that actually reaches her, up to age 192. She can ask
for a receipt when she knocks.

There are forty relay ants on each lane. The wiring and their material remain
between knocks. A relay has a pair of unequal positive integers, a table, and
a shutter that can be open or closed. It also has a little piece of paper for
the current appointment. Each footfall carries mail one edge. A relay pays
for at most one Swirl addition on each footfall. On the arrival of a knock it
takes a fresh copy of its starting pair. On each subsequent footfall it
replaces the smaller entry by their sum and says the new word. When it
reaches its table, it finishes. If the pair already stands at the table on
arrival, there is no addition to pay for. The knock proceeds to the next
neighbour, and if the shutter is open, the ant also returns an echo.

Mail travels for one beat per edge in either direction. It is local mail
and a relay may deliver backward mail while working on the outward knock.
The clock is a shared cadence of footfalls. Relays need no reading of the
observer's clock.

## Take a receipt

Ask the outward knock to carry a number starting at zero. Each paid addition
increments this number once. An answering ant sends the number as received
and paid so far on the journey. A silent ant still sends the knock onward,
so its additions enter the receipt. We allow tallying, copying and storing
an envelope within a beat. We are counting Swirl moves and edge crossings.
We haven't priced the size of the numbers or the listener's memory.

For an echo from the $h$th contact, let $w_i$ be the paid additions at contact
$i$ on that journey. The outward trip uses $h$ travel beats and
$W=\sum_{i=1}^h w_i$ work beats. The return uses another $h$ travel beats.
The age $t$ at the eye therefore satisfies

$$
t=2h+W,\qquad h=(t-W)/2.
$$

The echo from a first contact with no work arrives at age 2. If that contact
requires one addition it arrives at age 3. The $h$th contact with an
unobstructed prefix answers at age $2h$ if its shutter is open. This measures
distance in neighbour exchanges at the installed cadence. See
[the listener's calculation](../swirl/dido.py) in the function
**echo_contacts**. The report contains no address or contact count.

The ant who only hears arrivals does not have that receipt. Counting the
echoes does not in general count the contacts, since closed shutters forward
without answering. She may be able to infer more under an additional
assumption about which shutters are open.

Here is an ambiguous observation at a single port. Seat the guest
[$(3,5)$](https://protonk.github.io/swirl/wells/?freehand=#1/5.500.3.5//6,1)
at table five by calling traveller $(3,2)$ once. Then repeat the experiment
with the reflected guest
[$(5,3)$](https://protonk.github.io/swirl/wells/?freehand=#1/5.500.5.3//6,1),
made by calling $(2,3)$.
At port 43, the first echo in both preparations arrives at age 4. No echo
has arrived from that port earlier. The receipts differ. In the first case
$W=0$ and $h=2$, in the second $W=2$ and $h=1$. In the first preparation
the first relay forwards silently, and the second replies. This is a
finite ambiguity in the port's bare prefix. The other ports may supply
further information when the possible preparations are given.

## Knock again

A relay may have an instruction to take one more word. It does so only
after reaching its old table, paying for that further Swirl move on its
next footfall. It keeps the actual spoken word as its new table. The
next knock starts with the starting pair and must reach that new table.
No extra word is calculated and installed in advance during the run.

In the ordinary installation, a relay receives the instruction upon
completing its first task if its starting entries $u,v$ satisfy

$$
3\min(u,v)>2\max(u,v).
$$

Every completed task at such a relay leaves the instruction for the next
knock. [Switch feedback off](https://protonk.github.io/swirl/wells/?feedback=off)
to omit that instruction. The control starts with the same wiring, starting
pairs, shutters and first tables.

Try the ordinary installation and request receipts. The last echo from
port 128 on each of the first two knocks is at age 80 and reports no work,
so forty contacts have been crossed. Port 192 gives an echo from contact
25 at age 83 on the first knock. On the second knock the same contact
answers at age 102 with 52 additions on the receipt. Twenty-five
contacts can thus sound farther away than forty. At port 192 the listener
can read the following from her receipts. Each entry gives the age, work
and inferred number of outgoing contacts of the last echo in hand.

| Knock | By beat 96 | By beat 192 |
| ---: | ---: | ---: |
| 1 | 90, 36, **27** | 133, 53, **40** |
| 2 | 94, 48, **23** | 167, 87, **40** |
| 3 | 95, 55, **20** | 191, 115, **38** |
| 4 | 96, 60, **18** | 191, 125, **33** |

At beat 191 on the last two knocks even the age agrees. How far we can
hear in a fixed interval has changed. With the extra instruction switched
off, the first two knocks deliver identical records. We gave the ants a
way to change the cost of a later question merely by answering this one.
This is the sense in which there is a computational well here. We imposed
the wiring and the cadence. The listener can neither recover a spatial
geometry from these numbers alone nor use silence to tell what happened
beyond her recording window.

## Make the material

These are the investigator's construction instructions. They describe
what the maker puts on the lanes before the ant knocks. The recorder
receives only what comes back along the wires.

Choose a seed slip $(a,b)$, initially $(3,5)$. A Freehand paper can supply
the seed. If it has a waiting traveller, take the result of its first
smaller-to-sum move. Otherwise take the first seated guest. Each entry
can be a positive integer of up to 1,024 decimal digits, with unequal
entries. An empty paper supplies no seed. The rest of the Freehand paper
is kept for the return link. The wiring and clock are fixed across papers.

On port $p=0,\ldots,255$ and contact $h=1,\ldots,40$, give the relay two
numbered strips in opposite senses.

$$
u=2a(p+1)+1,\qquad v=2b(256-p+2h).
$$

One is odd and the other even, so no starting pair is equal. The initial
table is built from their first word $S=u+v$. If $5\mid S$, put the table
at the larger entry. Otherwise, if $3\mid S$, put it at the second word
$S+\max(u,v)$. Otherwise put it at $S$. These are preloaded tables, so the
first knock pays respectively zero, two or one actual additions at that
contact. A fixed shutter is closed precisely when $7\mid S$. This
installation is the same for the feedback and control experiments.
Each ant stores only its preloaded material and local instructions.
The balance inequality for feedback produces a region of
increased work because the two numbered strips meet at comparable
magnitudes there. Change their seed ratio or turn the seed over to move
that region.

## Cut off an exposure

The observer appends a local serial to each knock. She can knock again
after the age-192 cut. This does not erase a relay's table or mail already
on the wires. If a newer knock reaches an ant while its older task is
unfinished, the ant abandons that task and starts the newer one using
the installed table. An unfinished task cannot install a later table.
A backward edge carries one envelope per beat. When an old and a newer
serial compete for that edge, the newer takes precedence. A relay forwards
only echoes at least as recent as the latest knock it has received.
The observer records only the serial it has most recently issued.

For a current echo, no newer knock can intervene before the recording
cut. Successive answering contacts on that serial have return ages
separated by at least two beats, so their backward mail cannot compete
for an edge in the same beat. The packet has followed the actual
additions of that serial and the same edge accounting applies. The recorder
can keep its own preceding exposure on a second sheet. Turning that sheet
on cannot supply a tally to an echo that arrived without one.

## What the screen adds

One compass mark selects one of the listener's ports. The table keeps one
row per received envelope. Only after recording it do we take its angle
and use elapsed beats or inferred contacts as radius. The four circles
divide a scale of 192 beats or 48 contacts. Neither scale is an observation
of where the last relay stands.

The [printer](../figures/wells/watch.js) rounds the two projected coordinates
once to device pixels. Each reply contributes to just one pixel. Gold and
blue show the current and earlier sheets. Their paler shades indicate more
than one arrival on one sheet. A white pixel receives ink from both.

On the first knock with the default paper, 8,777 replies lit 8,164 pixels
by age and 8,111 pixels by contacts on an 861 × 540 canvas in Chromium.
The [browser check](../figures/wells/browser.cjs) reprojects the records
and compares every occupied pixel, including the two sheets at beat 96.
The merging starts at the rounding step. The loss of distant replies by
beat 96 on the next knock already occurs in the mail.

## Who is walking?

Try the other instrument on the [original road](../figures/ant-sky/road.js).
Keep a notebook with a single compass setting and the count of messages
received at that mark. A following ant can take the notebook at a contact.
The appointment in it says how many of her own footfalls to wait.

For the derivation only, call the current place $k$. Every place on this
road has an occupant, and everybody advances one place per footfall. Hence
the holder who carries the notebook reads at $k+1$. The follower starts at
$k-1$. She reads at $k$ after one footfall or $k+1$ after two. All indices
wrap at 2,048. The original road delivers the same count each time a given
place is occupied, so the three experiments have a prediction.

* Hand back and wait one. The holder changes and the reading repeats.
* Hand back and wait two. The reading agrees with what the first holder
  would have obtained by carrying the appointment one footfall.

How can anyone make the second comparison? At one meeting put one
appointment with the holder and two with the follower. Each keeps the
reports until they meet again after two footfalls. The follower can now
pass both envelopes forward. All three reports can be read by one ant.
The extra reading by the holder at this meeting belongs to $k+2$.
The notebook need never contain $k$. Equal counts alone cannot tell the
holder that two readings came from the same place.

The [appointment check](../figures/wells/walk-check.cjs) tries eight
starting places including the wrap and four compass marks. The old road
supplies a repeatable sight at each contact. The echo instrument changes
that assumption by letting earlier knocks alter what a relay will do next.

## Finite check

The [relay machine](../figures/wells/echo.js) contains the neighbour mailboxes,
local tasks, shutters and tables. The public eye offers a knock, a single
step and a copy of its own current record. The [check](../figures/wells/check.cjs)
independently computes the expected ledger from the installation rule for
twelve knocks. In that range each local task needs at most thirteen
additions, and successive pulses arrive at least 192 beats apart, so all
earlier tasks finish before their next arrival. The first and second
exposures are checked at every beat, and the later ones are checked at
the cuts, including serials whose outgoing or returning mail survives a
cut. Alternating paid and bare knocks tests that stale receipt mail does
not leak into a new recording. The check also verifies the port 43
ambiguity, the unobstructed prefix, independent control worlds and the
Freehand seed operation with big integers. Run it from the root with
`node figures/wells/check.cjs`.

What happens if keeping a tally costs a footfall too? Can a listener
learn the cost of asking for a receipt from two successive knocks when
the first knock changes the work due on the second?
