# The invitations

## A bit for the next caller

Give every stop, even a private wait, one bit. Give every letter one bit. Any opening will do.

Take the bit at the stop. Leave your own. If the junction trades, it turns over the two bits just left. Carry the bit you took down the old road. A stop with no caller keeps what it has.

That is enough to deliver something to your guest. Your guest is whoever next uses the stop. [Below](#why-it-works) we can predict the recipient and the delay from a much more generous set of observations. The [delivery itself](guests.py) consults neither, and needs no starting signal to clear the stops. Reverse the ordinary dispatch, turn over the two deposits at each trade, then exchange the bits again.

### Can we get everything back at once?

Try the [seven houses](TURN.md#deal), keeping their ordinary rule throughout. After 336 knocks every switch and every occupied place is back. Cover the seals. **Can we choose the bits so they too come back?**

There are 32 stops and seven letters. The referee labels the 39 bits, follows them for 336 knocks and records each destination and whether the bit has been turned over an odd number of times. Put the destinations end to end until each label comes home. Count a turn of the village at the two ends of the road from house 7 to house 1, with opposite signs. Here is the whole [count](guests.py) with 3 sending back.

| Circuits of bits | Periods of 336 per circuit | Turns of the village | On completing the circuit |
|---:|---:|---:|---|
| 2 | 3 | 1 | Same |
| 2 | 10 | −2 | Opposite |
| 1 | 13 | 3 | Same |

Let 3 send through and only the signs of the turns change. A mark can stay at a stop for several knocks. Count its crossings only when the mail carries it.

Choose either bit at the beginning of a circuit. If we want the whole arrangement to repeat after **one** period, each next bit is prescribed. On each of the ten-place circuits the last prescription contradicts the first. We can satisfy every prescription except these two. We can put the two disagreements wherever we please, one on each circuit.

Join $n$ copies of the village in one ring, with the same mail in each. On finishing a ten-place circuit we are two villages away. It takes $n/\gcd(n,2)$ such trips to get back to the same village. Our bit has been turned over once in effect on each trip. The other circuits impose no condition. Consequently we can have **all the bits back in 336 knocks precisely when four divides the number of villages**. For odd $n$ the fewest disagreements is two. For $n$ twice an odd number it is four, since each troublesome circuit has split in two.

If we duplicate the bits as well as the mail, no number of copies helps. Each will repeat the error of the first.

In four villages we can say exactly what the two opposite villages owe one another. Follow any of the twenty places on the two troublesome circuits for ten periods. It lands at the corresponding place opposite, with its bit turned over. On either of the other kinds of circuit, two trips take us opposite with the bit unchanged, since both windings are odd. **Of the 39 corresponding bits, twenty must disagree and nineteen must agree.** This holds for every successful opening, whichever way the current goes. No caller has been told the period at which we make this comparison.

Run `python3 -m growth.guests`. The [checks](../tests/test_guests.py) construct the best openings and rewind both launches on one through eight villages. They also compare the unnamed deliveries with the following reconstruction in four ordinary posts.

## Rebuilding a table

**A letter may never travel the circuit you see on the map. How many actual journeys would it take to supply the whole map?**

Start the [ordinary mixed post](README.md), straight launch. Let it grow as long as you like. Knock on the door. Take seven roll calls, one now and six more at successive knocks. Give each traveller the name of the exact stop they occupy, including private waits. Tell them which stops share a junction.

They can now run their own post, starting on the knock at the door.

## Set the table

At the first roll call put each letter’s seal in chalk at its stop. Tell every traveller to copy the names of their stops, beginning here. On first reaching a chalk mark after departure, stop **before** copying that stop. The seal in chalk is your host. You are their guest. You can invite yourself.

For instance, suppose the words at the table are `abc`, `de` and `f`. Suppose the first traveller is going to the second, the second to the third and the third to the first. Their circuit reads `abcdef`.

## One knock

1. Each host gives the first stop of their word to their guest, who appends it. Everybody does this at once. We get `bcd`, `ef`, `a`.
2. At each junction where exactly two hosts **began** this knock, they exchange invitations. Each now hosts the other’s guest.

If `a` and `d` are the only arrivals at one junction, the second traveller now hosts the third and the first hosts themself. The circuits read `bcd` and `efa`. Each traveller’s word keeps its length.

The [engine](invitations.py) uses just the words, the invitations and the relation “meet here.” The names of the stops can be scrambled. A stop sent to the end of a word is a change in the account of a journey. The letter moves to its next stop in the usual one hop. Maintaining the account requires access to the guest relation.

## Why it works

Read a frozen circuit from one occupied stop to the next, leaving the latter out. Call its length $h$. There is one such piece per letter. On the post we started with, every circuit has mail.

The first letter takes all $h$ hops in the living post. The first exit is still in force when it departs. Until it reaches each vacant stop, nobody else can get there. The only way in is from the preceding stop, and changing that instruction requires using it. Induct along the piece. At hop $h$ the letter finds its host’s chalk.

Thus the actual journeys, cut to their individual lengths, use **every exit on the frozen map exactly once**. Nobody has to make a lap.

After a hop, remove the first stop of each piece and include the old stop of the host. This is exactly the first act. At that last stop, the way forward now points to the host’s new position unless the host traded. In that case it points to the other host’s new position. This is the second act. It also proves that $h$ belongs to the letter through every trade.

At straight launch each square carries one letter and takes four or six knocks. Hence the last chalk reading comes at most six knocks after the first roll call, even on a circuit thousands of stops long. A crossed launch can give other lengths. A permanently empty circuit would leave no witness.

**Running backward.** Ask each host to point to the last stop in the word of the guest they have now. If they traded, this is the other host’s former stop. It belongs to the same junction. That recovers all the pairs. Undo the trades, then take back the last stops.

## Who goes round?

Pin a ribbon on a host. At every trade let the ribbon go with the invitation. The guest will reach each stop of the ribbon exactly $h$ knocks after the ribbon was there. The guest keeps this appointment even when the ribbon has changed hands in the meantime.

Fable first measured the time since the previous use of an entrance by anyone and found it followed the arriving letter. In the closed post that time is $h$ once the previous visit is on record. Indeed the slot just vacated by the ribbon waits precisely those $h$ knocks for the guest. On the [open post](ROOM.md) there can be a last place in line. Its invitation has no guest.

## Replay

~~~sh
python3 -m growth.invitations
python3 -m unittest -v tests.test_invitations
~~~

On side 16, seed 25, the longest circuit has 2,292 stops at knock 64. [The reader](../swirl/dido.py) gets the roll calls through 70. At 128 the two posts agree on all 24,576 seals and 122,460 exits. The longest circuit now has 20,702 stops.

The [checks](../tests/test_invitations.py) also start with every permutation and every nonempty placement on four entrances. They compare the entire occupied part of the table, forward and backward. The seven roll calls are a sufficient allowance in the mixed straight post. Give a junction a single lamp for all its entrances and the chalk instructions already ask for something it cannot do.
