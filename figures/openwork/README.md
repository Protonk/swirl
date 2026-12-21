# Openwork

Open [the film](index.html) in a browser. The file travels alone and works offline. From the root on a Mac, run

~~~sh
open figures/openwork/index.html
~~~

![Openwork at seventeen seconds](openwork.jpg)

Let the controls fade. Follow one gold point across the dark. A traveller has just made an addition where a table used to be.

Drag to move, pinch or scroll to zoom. Pick a triangle to see its last meeting. **Field notes → Visit 55** takes you to a table that keeps making the same sum. Open **Exact numbers** to see how the pieces pay for it. You can run the film slowly, move the playhead back and forth, or loop the whole passage.

Space plays or pauses. The arrow keys move the view. Use `+` and `−` to zoom, Enter to read the centre, Escape to close the notes and `0` to drift again. Press H to hide the controls and F for full screen where available. With reduced motion enabled, the film waits for you to press play.

## One meeting

The [cut at eight](../../notes/MEETINGS.md#one-change-of-rule) also works at 55. Opposite guests make

~~~text
(55,55) + (55,34) + (34,55) = (144,144)
~~~

Watch that sum open into four triangles.

~~~text
(55,55)                           the table
(21,13) → (21,34) → (55,34)       back to 55
(34,21) → (34,55)                 back to 55
(34,55) → (89,55) → (89,144)      away to 144
~~~

Both guests can come back and do this again. Elsewhere a stranger might take one of the seats first. Two alike guests spend the table and leave with an unequal pair. The film lets that calculation go [between the Fibonacci numbers](../../notes/MEETINGS.md#what-survives-a-meeting). Later gold points can still cross the hole.

## How the floor was laid

We put down 576 tables with one guest apiece, at every second Fibonacci number starting with 8, 21, 55 and 144. We send in 34 more guests at scattered addresses. The first eleven seconds pass before the picture opens. The next 47 seconds are the film.

The [recorder](../../swirl/openwork.py) supplies one order of arrivals, using seed 787 and integer dates. The [rule at the table](../../swirl/tables.py) sees a slip and the tables. Its additions decide where the traveller sits and what leaves. The recording contains 1,231 cuts and 546 spent tables, including the eleven seconds before we arrived.

The [camera](film.html.in) folds one thread of addresses into four rows, each made of 24 hexagons. Zoom all the way out to see the three turns. Two triangles can share an edge without ever exchanging a traveller. We could lay the same numbers out differently and keep every meeting.

| Playhead | Tables left | Gold travellers in flight |
| --- | ---: | ---: |
| 0:00 | 557 | 48 |
| 0:11 | 422 | 151 |
| 0:19 | 308 | 276 |
| 0:41 | 68 | 606 |
| 0:47 | 30 | 642 |

The [checks](../../tests/test_openwork.py) count the whole floor from the recorded departures and arrivals. A cut launches its gold traveller after 0.32 seconds. A crossing of a hole continues immediately. The count leaves out the pale points returning to their own table.

At those five frames in a 1024 × 668 WebKit view at double resolution, the number of gold heads drawn agreed with the count above. Each centre still landed on a bright pixel after the grain and shading were applied. Several travellers can share a pixel when you pull back. The apparent loops come from the folds in the drawing.

To print the [single file](index.html) again and check it, run

~~~sh
python3 -m swirl.openwork
python3 -m unittest -v tests.test_openwork
~~~
