# The Intercalary Letter

**Abstract.** Dido keeps two calendars by ear. She promises to post a letter on the last visit of one traveller before the next visit of the other. We price one piece of advice and two ways of telling her where she lives.

> What does it cost to keep a promise about calendars?

Hammurabi wrote to Sîn-iddinam to give the year another month. The coming month would be a second Elul. He went on to say when the tribute was to reach Babylon.[^king]

It had been due in Tisri. It was now due in the second Elul.

He had to change the date to keep the appointment.

## A place for a correction

Gauss calculated a table for Juno. A hand going round at a uniform rate reads $x$, the mean anomaly counted from aphelion. Add the signed correction $X$ to get the true anomaly in the same reckoning. Gauss gives $X$ at every tenth degree of $x$. He divides the circle into six interlaced sets of six readings. He fits each set, then follows how the coefficients of the fits change as he shifts the starting place.[^gauss]

Try two smaller tables. Start both at zero. Take every third reading for one and every second for the other. For $n$ readings fit the first $n/2-1$ sines to $X$. At $x=110^\circ$, has Juno passed $80^\circ40'$?

| Readings | Corrected angle | Passed? |
| --- | ---: | :---: |
| Twelve | $80^\circ40'24.21''$ | Yes |
| Eighteen | $80^\circ39'24.64''$ | No |

Gauss puts $110^\circ$ and $250^\circ$ on the same line. One correction serves for both, with opposite signs. Neither table saw that line. Uncover it.

$$
110^\circ - 29^\circ20'33.68'' = 80^\circ39'26.32''.
$$

Six lines escape both tables. Eighteen comes closer on every one of them.

Move the mark back to $80^\circ39'25''$. Neither table changes its answer. Now Twelve is right.

[^king]: [L. W. King, *The Letters and Inscriptions of Hammurabi*, III, letter IV, pp. 12–13][king]. The day of the month stays the same.

[^gauss]: [C. F. Gauss, *Theoria interpolationis methodo nova tractata*, *Werke* III (1866), §§25–27, 39–41][gauss]. The coefficient of $\sin kx$ is $(2/n)\sum_j X_j\sin(kx_j)$ over the retained readings (§39, case 1, p. 323). The trial and the marks are ours. Fable noticed two signs on p. 326. In column $\gamma'$ the entries for *quinta* and *sexta* should be positive. Reflection reverses $X$ and preserves $\cos x$. The column must sum to zero. As printed it sums to $-870.448''$.

<!-- page break -->

## The last post

Eve and her companion leave together, going opposite ways round a circle. They keep going at their own uniform speeds, passing through each other. Dido hears who calls at her door and in what order. She has no way to time the gaps.

Each visit by Eve’s companion opens a year. Eve comes either once or twice a year. Call her second visit, when she makes one, intercalary. Give Dido a letter at the opening of each year.

**Post it with Eve on her last visit of the year.** Dido must put the letter in Eve’s hand or let her go. She may neither recall nor duplicate a letter.

To post on the *first* visit, all she needs is the letter itself. If she still has it, send it.

## Two doors

Use the circle of [*Two doors, one clock*][doors]. Its circumference is $\log 2$. Mark distance $\log z$ from the start in Eve’s direction with the label $z$. The travellers’ lap times are $\log(4/3)$ for Eve and $\log(3/2)$ for her companion. Their ratio puts one or two visits of Eve between successive visits of her companion.

Between reunions the travellers cover one circumference between them. Their distances are in the inverse ratio of their lap times. Since the lap times add to $\log 2$, Eve’s share is $\log(3/2)$. Start at 1. Multiply by $3/2$ at each meeting and halve any result of 2 or more.

Dido knows all this. Her door is somewhere from $1.750$ to $1.751$ inclusive. Exclude doors where the travellers meet. Between meetings exactly one traveller passes her door. Write E for Eve and C for her companion.

| Door | 595 | 596 | 597 | 598 | 599 | 600 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| $1.750$ | E | C | E | E | C | E |
| $1.751$ | E | C | E | C | E | E |

The first meeting inside the permitted stretch is the 598th. Its label is

$$
t = 3^{598}/2^{947} = 1.7502674997\ldots
$$

The two records agree through visit 597. On that visit the first Dido must keep the letter. The second must let it go.

By the time you give Dido the next letter she can always tell you whether she posted this one on time.

<!-- page break -->

## Buy an almanac

Before the travellers leave, let someone who knows the door exactly send Dido a fixed number of bits. The almanac is public. Charge only for the message selecting a row.

To keep the promise through visit $N$, mark every meeting inside the permitted stretch through meeting $N+1$. No mark repeats, since no positive power of three is a power of two. With $m$ marks there are $m+1$ intervals. Print the callers through visit $N+1$ for one door in each. Every door in that interval gets the same callers, since the ends of the travellers’ arcs are the meeting points.

All the rows are needed. Take two intervals and the first meeting that separates them. On that trip Eve reaches one door and her companion the other. The previous caller was the same at both. It had to be Eve, since her companion never calls twice running. One Dido had to send the letter then and the other had to keep it.

The price is $\lceil\log_2(m+1)\rceil$ bits.

Through visit 597 the whole message says which side of $t$ she lives on.

| Through visit | Rows | Bits | Binary places of $z$ |
| ---: | ---: | ---: | ---: |
| 596 | 1 | 0 | 0 |
| 597 | 2 | 1 | 947 |
| 10,000 | 11 | 4 | 10,433 |
| 100,000 | 87 | 7 | 157,741 |

## Tell her where she lives

Send the first $k$ binary places of $z$ after the point, cutting off the rest. Meeting $n$ has label $3^n/2^r$ where $2^r\leq 3^n<2^{r+1}$. Its numerator is odd. At $r$ places the mark is a dividing line. At any smaller number it lies inside a single compartment, with room for a door on either side. The largest $r$ among the marks gives the last column.[^check]

Now send her the same kind of reading on a ruler graduated in fractions of the circumference. Her address is $\log_2 z$. The first mark lies at

$$
598\log_2 3 - 947.
$$

It is irrational, since no positive power of three is a power of two. Every finite compartment containing the mark has room on both sides.

For each permitted door a finite reading settles the promise at visit 597. No finite length of reading can be agreed upon in advance.

[^check]: [Replay][replay] with `python3 -m growth.intercalary`. The [checks][tests] include both columns of Gauss’s table and every pair of almanac rows through 10,000 visits.

[king]: https://upload.wikimedia.org/wikipedia/commons/2/2b/The_letters_and_inscriptions_of_Hammurabi%2C_king_of_Babylon%2C_about_B.C._2200%2C_to_which_are_added_a_series_of_letters_of_other_kings_of_the_first_dynasty_of_Babylon_%28IA_cu31924104781285%29.pdf#page=94
[gauss]: https://gdz.sub.uni-goettingen.de/download/pdf/PPN235999628/LOG_0039.pdf#page=62
[doors]: https://github.com/Protonk/swirl/blob/a127af8fd861260deee2dbbf756b859414f220e2/growth/RETURNS.md#who-gets-the-next-turn
[replay]: https://github.com/Protonk/swirl/blob/0c633d3051742dd4841464607f9da1bb5e811066/growth/intercalary.py
[tests]: https://github.com/Protonk/swirl/blob/5e81857c89b06058bc40ad77c6486ade5517bbda/tests/test_intercalary.py
