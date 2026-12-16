# Ask the street twice

On [this street](WHEN.md) Dido wakes at corner 240 on the fifth short appointment. She hears two callers every fourth knock unless a place is empty. Her own clock reads zero when she wakes. How many knocks has the post already spent?

Two [visitors](../reports/fable-02/README.md) gave her different ways to tell. Try writing down the date by each method. What would you do if they disagreed?

## The wall

Count the waking appointment as the start of the first burst. Start another whenever the time between successive short appointments exceeds 200 knocks. Measure two intervals, first call to first call, from burst two to three and from eight to nine. Call half their sum $H$.

On the street as given, the date is $H-1546$.

Try throwing away most of the map. Keep the switches at −9 through 6, 240 through 245, 328 and 329. Redraw all 315 others with successive calls to Python’s `Random(key).randrange(2)` on one generator, in corner order. To move Dido to 120, bring her six switches with her and redraw the old ones too. At 120 use $H-826$.

| Corner | Keys | Different dates | Range | Correct |
| ---: | ---: | ---: | ---: | ---: |
| 240 | 1–500 | 39 | 1,288–1,600 | 500 |
| 120 | 5,001–5,300 | 28 | 576–824 | 300 |

These are finite trials. On the [endless extension](WHEN.md#let-the-street-go-on) there is only one burst.

## Anna

Go back to the sixteen openings. Anna lives at (31, 30, 0) on square 30. One caller is due on knocks 1, 5, 9 and so on. Start her clock the first time nobody comes. Wait 524 knocks and keep the letter then at her door, before departure. On these streets she starts at 129 and takes the letter at 653.

Dido reads her own clock at the sixth short appointment, counting waking as one. Call this reading $D$. Anna has arranged that the two launch dates, waking and this appointment, add to 3,336.

| Age at waking | 1,416 | 1,424 | 1,432 | 1,440 | 1,448 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $D$ | 504 | 488 | 472 | 456 | 440 |
| Keep the preceding letter | 476 | 476 | 476 | 476 | 476 |
| Keep the following letter | 484 | 484 | 484 | 484 | 484 |

Subtract $D$ from 3,336 and halve the result. Each eight knocks lost on the first journey saves Anna’s absence eight on the second. Taking either neighbour gives a fixed wait.

This works on the endless extension too. Extend first to 360. The same five waits hold. The leading absence reaches 330 at +464. Even an immediate return from there needs 180 more steps to reach Dido. Until a vacancy arrives the extra occupied squares can only send a full complement of callers.

An empty appointment counts once. Redraw switches 50 through 219 with key 759. At +24 both callers are missing. The sixth short appointment comes at +32. The calculation gives 1,652. The post spent 1,680.

### Leave the letter in the post

Give Anna two more roads in the vertical plane through her door. [Lay them out](calendars.py) before launch, 340 squares on one side and 710 on the other. Add two letters. Time their arrivals at her door for 649 and 657.

At 649 two callers leave and exchange exits. At 653 the street caller takes the new road. At 657 two callers leave, one joining the street, and the exits exchange again. The gap is on its way. All 340 letters are still in the post. Through the sixth short appointment Dido gets the same record on all sixteen openings. Send both extra letters four knocks earlier and $D$ is 476 throughout.

Here the launch does the scheduling. This trial pays for Anna’s first reading only.

## Both calendars in one house

Use Anna’s hand again. Give her a separate courier. Allow one edge per knock from her door to (240, 240, 0), a journey of 419 edges. The courier waits with the letter out of view. Dido gets neither the time of delivery nor a message.

At Dido’s sixth short appointment she reads $D$, then puts the letter in the entrance from 239 **before anyone leaves**. This entrance is vacant in every trial on the sixteen openings. The appointment now has two callers. Keep the wall’s book with this appointment filled.

For the wall use **$4426-H$**. Returning one letter reverses the dependence on $H$. These two calibrations were fitted and checked on the same sixteen openings. For instance, on 1110 the nine bursts start at

~~~text
0   972   4044   5080   7992   9152   12072   13232   16164
~~~

The intervals are 3,072 and 2,932. Half their sum is 3,002. The old rule gives 1,456. The new one gives 1,424. Dido waited 488 for Anna’s call. That gives 1,424 too.

## Give one switch an extra turn

At launch knock 800, before departure, exchange the exits at one of the four doubtful corners. Leave everything else alone. Compare the dates with the launch clock.

| Extra exchange | Anna’s error | Wall’s error | Openings checked |
| --- | ---: | ---: | ---: |
| None | 0 | 0 | 16 |
| 98 or 100 | +4 | +8 | 16 at each corner |
| 99 or 101 | −4 | −8 | 16 at each corner |

Add to Anna’s date the amount by which it exceeds the wall’s, with its sign. This recovers the date on all 80 trials. Dido needs the promise about when and where the change is allowed. She can do without knowing whether anyone made it.

Move the extra turn at 100 to knock 1,450 on 1100. Anna gives 1,416 and the wall gives 1,424. The correction gives 1,408. Anna had it right.

## Two witnesses for the same wrong date

Try these two histories with the agreed return of Anna’s letter. Read each switch string in order from 98 to 101. Extra exchanges occur just before departure.

| Opening | Extra exchanges | Age at waking | Anna | Wall |
| --- | --- | ---: | ---: | ---: |
| 1100 | At 800 turn 96 and 98. At 2,000 turn 96 again. | 1,416 | 1,424 | 1,424 |
| 1110 | None | 1,424 | 1,424 | 1,424 |

Until +584 Dido hears lone callers at 0, 8, 12, 16, 24 and 488. She fills the last vacancy. Every other appointment is full.

Stop just before departure at +584, launch dates 2,000 and 2,008. The [comparison](calendars.py) checks all occupied entrances and all effective exits. They agree everywhere. Match the letters by the entrance each now occupies. This changes 255 of the 338 names.

Apply that same renaming to the callers at Dido’s two entrances on **all 147 appointments already heard**, including the letter she put back. Every caller agrees. From here the forwarding rule consults only occupied entrances and exits, so the matching persists by induction. Even if Dido recognizes every caller she ever meets again, the two histories give her the same life at the door.

Let someone at the opening put a spot of ink on the letter on square 106. It bears seal 117. At +24 the first Dido sees the spot. The second sees letter 121.

## Replay

~~~sh
python3 -m growth.calendars
python3 -m unittest -v tests.test_calendars
python3 -m growth.calendars --check
for j in 98 99 100 101
do
    python3 -m growth.calendars --repair "$j"
done
~~~

The first command checks the renaming and shows two redraws. The longer checks use [vacancies](street.py) for the 800 wall trials and the ordinary [Room](room.py) through knock 18,000 for the joint readings, through 1,940 for the side street. The [readers](../swirl/dido.py) receive local dates.

Try the neighbouring letters directly.

~~~python
from growth.calendars import listen, openings, street
from growth.chronology import extend

for setting, phase in openings():
    print(setting, [listen(street(phase), 1940, keep=k).before[5][0]
                    for k in (520, 524, 528)],
          listen(street(extend(phase, 360)), 1940, keep=524).before[5][0])
~~~
