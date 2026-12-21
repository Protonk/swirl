# Replay the two letters

Run from the repository root with the standard library.

~~~sh
python3 -m swirl.galaxy
python3 -m unittest -v tests.test_galaxy
python3 -m swirl.galaxy --json --turn D --strength 0 --pairs 500 --seed 25
~~~

The first command plays both turns with three postal rules. The last writes one scene to standard output. It includes the three stations and 500 extra pairs of stars. The seed places the extra stars. Each gets a partner opposite it to keep the centroid fixed. Hold the seed fixed when changing the post.

## Two seats

The investigator has the scene. Dido has just the name of the winning route and the public postal rule. Giving her the time of a return, a view of the stars moving on a stationary screen or a look at the JSON would change her game.

~~~python
from swirl.galaxy import disk, frame, relay, replay
from swirl.dido import galaxy_turn

stars = disk("D", pairs=500, seed=25)
scene = replay(stars, strength=0)
state = frame(scene, 1.07)
if state["latch"] is not None:
    print(galaxy_turn(state["latch"], strength=scene["strength"]))
~~~

At this instant one letter has arrived and the other is in flight. Seek backwards to 1.06. The latch is blank. The sampler uses no previous frame.

## What to draw later

* `initial` gives one row per star in the order $x,y,v_x,v_y$. The first three belong to Alice, Dido and Eve. For any time $t$ the point is $q\cos t+v\sin t$ and its velocity is $v\cos t-q\sin t$. The unit ring takes $2\pi$ time units to turn once. The common rotation is initial data. This experiment measures it and makes no claim about how a disk forms.
* `routes` contains three legs per letter. Use a leg from `sent` inclusive to `arrived` exclusive. The pulse begins at its sender's position with the sender's velocity, evaluated at **that leg's departure**. [The front](../swirl/galaxy.py#L59) gives its centre and radius at age $t-\mathrm{sent}$. Only the named receiver relays it. Both letters initially have the very same front.
* [The frame sampler](../swirl/galaxy.py) returns the points, the active circles with receiver names and the current latch. The two events can occur between consecutive frames. Use the arrival times in the scene to replay their order. At strength zero the full race ends in about 1.08 units and the returns are about 0.0093 units apart.
* Latch 0 names `ADEA`, latch 1 names `AEDA`. A blank latch is `None` in Python. The mathematical tie is at strength one. The floating replay also withholds a verdict for gaps at most $10^{-12}$ time units. A blank display alone cannot certify a tie.

Try switching the turn and replacing strength zero with two at the same time. The winner is unchanged. A switch of the turn alone exchanges the two arrival times. An out-and-back trip such as `tuple(relay(stars, "ADA", 0))` takes one leg each way, so its total survives either turn at fixed strength.

## The view from outside

[The plate](../swirl/galaxy.py#L47) tilts the disk by $i$ about the first axis and records only $(x,y\cos i,v_y\sin i)$ at launch. Try the same points with the opposite turn and tilt $-i$. The three readings agree at every star. At $0<|i|<\pi/2$ a single depth sign for a marked star off the tilt axis fixes the tilt sign. A velocity reading at a star with $x\ne0$ then fixes the turn since $v_y=\pm x$. The two readings can come from different stars.

This is a projection game with a known tilt axis and rigid rotation. For the astronomical motivation see Buta, Byrd and Freeman, [The Ringed Spiral Galaxy NGC 4622. I, abstract](https://arxiv.org/abs/astro-ph/0211002), on the use of extinction and reddening to identify the near side.
