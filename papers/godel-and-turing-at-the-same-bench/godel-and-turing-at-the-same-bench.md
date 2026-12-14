# Gödel and Turing at the Same Bench

**Abstract.** We wire a proposed halting decision to a switch, hide a delayed halt in a binary addition and let a machine publish integer certificates. The first circuit has no correct reply. In the last there is a true entry missing even if every certificate issued is sound.

> Could the machines we build here still be built in a universe where halting was decidable?

Give every program an integer address. A box $H(i,x)$ must finish and return 1 if program $i$ on integer $x$ stops, 0 if it runs forever. Let the answer control a branch. Build program number $d$.

~~~text
on input i
    ask H(i,i)
    on 0 stop
    on 1 take this step again forever
~~~

Feed it $d$. A zero makes the box wrong. A one makes the box wrong. There is no first correct delivery on that wire.

What did we just lose? If the universe must admit **every** assembly of these parts, including using a report to govern the very computation it reports on, we have failed to specify a possible universe. Even asking whether it can add two and three presumes we have one. Find something we can surrender.

* Keep integer programs and branches. Give each machine a fixed finite number of possible complete states, including its input and memory. Run it to a stop or a repeated state. A larger inspector can decide every such run from the transition table. This universe can add bounded integers. Check the size of the inspector before putting it inside its subject.
* Keep unrestricted ordinary programs. Give a second population a stipulated halting service for the first. They can use it to compute. Ask the service about a program that uses the service and you have changed its contract. Repeat the experiment at the new level.

## An adder with a halting light

Here is a job for the second population. Print $2,6,10,14,\ldots$ in binary without separators. Use the result as the fractional digits of $C$. After `10 | 110` come sibling pairs, starting with `1010 | 1110`. Depth $d\ge1$ consists of the $2^d$ words of width $d+3$. Run an ordinary blank-input program $P$ one instruction per depth, counting the halt instruction. If it first stops at $d$, exchange the first two words at that depth only. Call the resulting fraction $C_P$.

Every requested digit takes a finite calculation. Locate its depth and simulate that many instructions at most. Even the altered tape has exactly the same limiting word frequencies, since at most two digit positions change.

Ask for the units digit of $C+(1-C_P)$, spelling dyadic results with trailing zeros. If $P$ never stops the sum is 1. Every exchange brings the larger word forward, so the sum falls strictly below 1 and stays positive. At depth one the increase in $C_P$ is $2^{-7}-2^{-11}=15/2048$. The sum is $2033/2048$.

An ordinary program can approximate this sum to any requested precision. A uniform service returning that one exact digit from the two programs could decide nonhalting. The blank-input program entered the question through the copier.

<!-- page break -->

## Take the words away

Russell’s question about membership gives $r\in r\iff r\notin r$ if every proposed membership rule gets its own set. Perhaps the trouble was in what we let ourselves say. Try leaving the machine nothing but integers.

Number the operations, registers, instruction pointers and outputs. Fix a mechanical publisher $A$ of integer certificates. A printed number $i$ certifies that program $i$ on input $i$ runs forever. Require every certificate to be correct. Give this next program address $g$.

~~~text
on input i
    start A
    simulate one more instruction at a time
    stop as soon as A prints i
    if A shuts down without printing i, keep waiting
~~~

Run $g$ on $g$. A certificate for $g$ would stop it. Soundness therefore keeps the publisher from issuing the certificate. So the program runs forever. We can name a true entry missing from the list.

Here is the connection to Gödel. Make $A$ scan integer codes of proposed proofs in increasing order, check each by the fixed rules and print $i$ for a successful proof that no finite run of $i(i)$ ends in a halt. A run of length $t$ can itself be encoded and checked with integers. Assuming this publisher is sound, it misses the true arithmetic assertion about $g(g)$. This is the machine version of the obstruction. Gödel's arithmetic coding and diagonal argument give the formal result under precise hypotheses. [Russell's paradox, §1](https://plato.stanford.edu/entries/russell-paradox/) · [Gödel's incompleteness theorems, §§2.3–2.5](https://plato.stanford.edu/entries/goedel-incompleteness/)

Now agree on **one** question, about the old $g$ watching the old $A$. A second publisher can accept a trusted bit authorizing that entry. Freeze the old wiring. If you make the old watcher listen to the new certificate, it will stop. If you give the enlarged mechanical publisher its own watcher, you get another missing entry. The bit can settle one agreed question. Who established its truth, and what did they have to keep, are still live questions.

## Sources

BIDDER, *The Watched Pot*, §5. [Swirl’s finite check](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/test_counterfactuals.py#L102-L116) writes both tapes through depth eight. For the scope of the first box see [the halting problem and relative computability, §§3.2 and 3.5](https://plato.stanford.edu/entries/recursive-functions/).
