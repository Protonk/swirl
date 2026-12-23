# Swirl papers

Open a title for the full Markdown text. The second column links to the PDF and any companion briefings. To look for an argument in either collection, try `python3 papers/paper.py find penny`. Supply several words to require all of them, or leave them out for a list of paths.

[One Bit Is All You Need, And You Ain't Got It](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.md) is now the main paper of Underhand. [Read the PDF](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.pdf).

<!-- papers -->
| Markdown | Reading copy | Opening question |
|---|---|---|
| [A Split with a History](a-split-with-a-history/a-split-with-a-history.md) | [PDF](a-split-with-a-history/a-split-with-a-history.pdf) | Will you keep my place? |
| [Dido Deals](dido-deals/dido-deals.md) | [PDF](dido-deals/dido-deals.pdf) | Can you take Alice’s place without ever seeing a card? |
| [Gödel and Turing at the Same Bench](godel-and-turing-at-the-same-bench/godel-and-turing-at-the-same-bench.md) | [PDF](godel-and-turing-at-the-same-bench/godel-and-turing-at-the-same-bench.pdf) | Could the machines we build here still be built in a universe where halting was decidable? |
| [Just The Way It Is](just-the-way-it-is/just-the-way-it-is.md) | [PDF](just-the-way-it-is/just-the-way-it-is.pdf) · [Briefings](just-the-way-it-is/briefings/README.md) | How long ago were the first three minutes? |
| [May I Spend the Penny?](may-i-spend-the-penny/may-i-spend-the-penny.md) | [PDF](may-i-spend-the-penny/may-i-spend-the-penny.pdf) | Who tells Dido that she has kept everything the next reader could need? |
| [One Bit Is All You Need](one-bit-is-all-you-need/one-bit-is-all-you-need.md) | [PDF](one-bit-is-all-you-need/one-bit-is-all-you-need.pdf) | Can an inhabitant of a galaxy tell another inhabitant which way their galaxy is rotating? |
| [Penny For Your Thoughts?](penny-for-your-thoughts/penny-for-your-thoughts.md) | [PDF](penny-for-your-thoughts/penny-for-your-thoughts.pdf) | Alice reads a clock twice without letting any time go by. Can Dido tell? |
| [The Address of a Zero](the-address-of-a-zero/the-address-of-a-zero.md) | [PDF](the-address-of-a-zero/the-address-of-a-zero.pdf) | Which finite word gives the printer away? |
| [The Conditions of a Calculation](the-conditions-of-a-calculation/the-conditions-of-a-calculation.md) | [PDF](the-conditions-of-a-calculation/the-conditions-of-a-calculation.pdf) | The figures left by a calculation do not, by themselves, show what its maker had to learn. |
| [The Dark Window](the-dark-window/the-dark-window.md) | [PDF](the-dark-window/the-dark-window.pdf) | What is going round the pond? |
| [The First Free Choice](the-first-free-choice/the-first-free-choice.md) | [PDF](the-first-free-choice/the-first-free-choice.pdf) | The lamp says `01`. Can you deal the cards that made it say so? |
| [The Intercalary Letter](the-intercalary-letter/the-intercalary-letter.md) | [PDF](the-intercalary-letter/the-intercalary-letter.pdf) | What does it cost to keep a promise about calendars? |
| [The Middle Payment](the-middle-payment/the-middle-payment.md) | [PDF](the-middle-payment/the-middle-payment.pdf) | If the observation is over, what can we still be waiting for? |
| [The Second Yes](the-second-yes/the-second-yes.md) | [PDF](the-second-yes/the-second-yes.pdf) | Five and eight make thirteen. Did we pass nine on the way? |
| [The Two Children of 342](the-two-children-of-342/the-two-children-of-342.md) | [PDF](the-two-children-of-342/the-two-children-of-342.pdf) | If you could identify every parameter, would the experiment have just one explanation? |
| [Three Minutes Exactly](three-minutes-exactly/three-minutes-exactly.md) | [PDF](three-minutes-exactly/three-minutes-exactly.pdf) | What would a star look like in a universe where P = NP? |
| [Turn a Penny for Five Cents](turn-a-penny-for-five-cents/turn-a-penny-for-five-cents.md) | [PDF](turn-a-penny-for-five-cents/turn-a-penny-for-five-cents.pdf) | How much of the room has to change to turn over the penny in Dido’s hand? |
| [What Time Is the Goat?](what-time-is-the-goat/what-time-is-the-goat.md) | [PDF](what-time-is-the-goat/what-time-is-the-goat.pdf) | Door C opens on the first knock. Would you pay a penny to switch? |
| [Who Carries the One?](who-carries-the-one/who-carries-the-one.md) | [PDF](who-carries-the-one/who-carries-the-one.pdf) | When may Dido write the digit to the left of the point? |
| [Whose Turn Is It?](whose-turn-is-it/whose-turn-is-it.md) | [PDF](whose-turn-is-it/whose-turn-is-it.pdf) | What has to happen outside two machines before either one can take its first turn? |
<!-- /papers -->

## Make a paper

From the repository root, run

~~~sh
python3 papers/paper.py new "A Second Bell"
~~~

The Markdown file is the manuscript. Edit it directly. [Dido Deals](dido-deals/dido-deals.md) is a worked example of the [template](TEMPLATE.md). Use one title, a short abstract and an opening question on one line beginning with `> `. The question also goes in the catalogue. Use `$...$` for inline mathematics, `$$` for displays and `<!-- page break -->` when the reader should try something before turning the page. Keep any drawings beside the paper.

~~~sh
python3 papers/paper.py build a-second-bell
python3 papers/paper.py check
~~~

A named build writes the PDF beside the manuscript and refreshes the table here. Read the pages, then commit the paper directory and this index together. The offline check verifies the catalogue, the briefing order and the presence of every PDF. It runs without TeX.

Print a companion independently with `python3 papers/paper.py briefings just-the-way-it-is`. Its `briefings/README.md` table sets the page order. The offline check compares that table with the manuscript headings and the set of available sheets.

## Print and verify the collection

Run `python3 papers/paper.py build` without a name to print **all** manuscripts and companions, including the illustrated edition. All typesetting finishes before the first published file changes.

Run `python3 papers/paper.py verify` for a fresh comparison without changing any files. Give it a title or slug to limit printing to one book and its companion. It compares PDF bytes, so use the same printing tools and fonts as the original build. For books with briefing sheets it also uses Poppler's `pdfinfo` to check both printed page counts against the table.

Discovery and scaffolding use Python 3.9 or later. Printing adds Pandoc, XeLaTeX and DejaVu Sans Mono (all four faces available to TeX by filename). SVG figures use `rsvg-convert`. The [print builder](reading_copy.py) is an unmodified copy of [Landfall's standalone builder](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/reading_copy.py). The command prefers the system tools. On a Mac it also looks for MacTeX or TinyTeX, including a local installation in `.tools` here or in the adjacent Martingale checkout, and can use the fonts shipped with SageMath. A sibling checkout is optional.

The earlier illustrated *Penny For Your Thoughts?* keeps its [TeX source](penny-for-your-thoughts/penny-for-your-thoughts.tex). Its Markdown reading copy describes the drawings in text. Use `python3 papers/paper.py build penny-for-your-thoughts` to print it alone. Both this build and a full printing need pdfLaTeX and a Python interpreter with ReportLab.
