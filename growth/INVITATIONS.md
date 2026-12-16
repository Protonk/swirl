# The invitations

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
