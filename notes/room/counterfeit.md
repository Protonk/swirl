# Two refusals at seventy-six

At [the desk](side.md) the visitor makes an ordinary addition. The paper stays if the last two writers used the same column and said different numbers. Each writer had two positive unequal entries before moving.

If both larger entries are on the left, each left-minus-right difference is positive. Their join can move. If both larger entries are on the right, the right-minus-left differences are positive instead. Distinct marks let a visitor with the right paper work the next appointment in either order.

Keep the resident `(47,76)`, whose larger entry is on the right. Try two visitors.

| Input visitor | After its move | Why the visitor leaves | What accepting would cost |
| --- | --- | --- | --- |
| `(29,48)` | `(77,48)` | Different columns | The next join is `(124,124)`, which cannot move |
| `(48,28)` | `(48,76)` | The same 76 | A join would give `(95,152)`, which could move. No positive visitor could open the desk to make that join |

The two-contact full-desk test also has to keep both contacts on the same paper. With resident papers `(13,8)` and `(34,21)`, visitor `(21,34)` moves to `(55,34)`. Its old high 34 reflects the new word 55 to 13, so it matches both marks. Visitor `(22,33)` also writes 55, but its other entry is 33 and its reflection about 33 is 11. It must miss. A word-only contact would accept this counterfeit.

## Which additions reach the desk?

A live visitor's larger-entry side flips on every move and its high entry strictly increases. With a fixed resident, every other offer has the resident's side. Of two such offers, at most one has the resident's high word, so one of the first four consecutive postmove presentations must pass. Four is sharp at an actual vacancy. Resident `(47,76)` and visitor `(2,37)` produce these offers.

| Offer | Input | New paper | Call | Why it misses or passes |
| --- | --- | --- | ---: | --- |
| 1 | `(2,37)` | `(39,37)` | 39 | Wrong side |
| 2 | `(39,37)` | `(39,76)` | 76 | Same side, equal high |
| 3 | `(39,76)` | `(115,76)` | 115 | Wrong side |
| 4 | `(115,76)` | `(115,191)` | 191 | Same column, different word. The paper stays |

The two marks are now 76 and 191. Their papers can join to give `(162,267)`, a paper that can move.

The guarantee assumes that each successive move of one continuing visitor is presented. Start the visitor at `(33,12)`. Hide its first move to `(33,45)`, then let the desk see every second move. It sees `(78,45)`, `(201,123)`, `(525,324)`, and so on. Every offered word is on the left, opposite the resident's 76. The traveller can keep reaching the desk and never get in.

The runnable check in [counterfeit.py](counterfeit.py) exercises these exact moves and joins using the live `side_offer` fitting. Its `check()` function is importable from tests.
