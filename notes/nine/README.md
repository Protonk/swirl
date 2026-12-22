# A listener at nine

## Prediction before testing

Give the listener only the last replacement word, and (when granted) a public stock total of 21, together with the rule that a first join may make zero or one move before the third slip joins. I predict that 30 certifies the kept entry 9 of the first join under these promises. Without them, the two words 14 and 30 will not certify 9. The proposed counterfeit joins (4,3) with (4,3), moves, then joins (5,3). It should give the same spoken words and the same final ordered slip as (5,2),(4,3) first, followed by (4,3). Any continuation with the same subsequent helpers will then agree.

If we repeat the first join and move on fresh slips with the same respective preparations, supplying the final partner ourselves as (4,3) should distinguish the kept entries 8 and 9 by one final replacement. The listener needs the shared first sum 14 as a setup promise. This cannot recreate a destroyed original.

Words alone should not distinguish a first pair from its reflection. If the first moved pair retains either 8 or 9 and the first total was 14, I predict an asymmetric fresh helper (3,1) followed by two legal replacements gives four distinct second words for the four possibilities of kept entry and side. The listener hears only the last of these two words. I expect a helper of total three to collide, and a helper of total two to preserve the symmetry. I expect this small repair to fail for a wider class of first pairs of total 14. Retained 11 on the left should share second word 44 with retained 9 on the right. I will test these within the declared finite stock and opponent ranges below.

## What one word buys

Let the joined first pair have total T and larger entry H. If it moves once, its new entries are T and H, in their actual order. Let the last partner have total u. Provided the final replacement is legal, its word W is T + u with zero intervening moves, and T + u + H with one. The reader gets only W and the two public totals. Hence W − T − u is zero or H. For two joined strictly positive slips, the moved case has floor(T/2) < H ≤ T − 2. An observed word outside this range and the zero case breaks the promised deal.

In the stock of three sum-seven slips, the two possible first maxima are 8 and 9. The six choices of first pair and zero or one move give last words 21, 21, 21, 29, 30, 30. Twenty-one says that there was no move on the first join. It does not settle which first pair was chosen. Thirty gives H = 9. Even with an unbounded allowance of moves on the first join alone, a second move would increase the total by another 14, giving a last word of at least 43. The low word 30 excludes that possibility. But it matters that the extra work happened at the first join. With the same stock, move (5,2) and one (4,3) separately to (5,7) and (4,7). Join (4,7) with the untouched (4,3), making (8,10), and then add (5,7). The result is again (13,17) and the last word is again 30. There was no move on the first join, and nine never appeared as an entry.

| First join | After saying 14 | Last partner | Final slip | Last word |
| --- | --- | --- | --- | ---: |
| (9,5) | (9,14) | (4,3) | (13,17) | 30 |
| (8,6) | (8,14) | (5,3) | (13,17) | 30 |

Both histories leave the same (30,17) after the last move. Any subsequent common join or move acts on identical ordered slips, so there can be no distinction even after an arbitrary number of legal continuation acts. In fact, if the first two slips each sum to seven and the last partner is untrusted, the same two words and final slip admit every H = 8, 9, 10, 11, 12. The moved first join must be (H,14), since 14 plus a positive entry cannot give the final left entry 13. Supply partner (13 − H,3). All five first joins (H,14 − H) can be made by two positive sum-seven slips. Their total input changes with H.

## A fresh partner

Repeat the respective first preparations with fresh slips and take the last partner from the receiver's own paper. With (4,3) the two earlier maxima 9 and 8 yield 30 and 29. The smallest positive partner (1,1) would equally yield 25 and 24. An actual join and one final replacement suffice for the magnitude, given the known first total and the move on the first join promise. The new result addresses the fresh preparation. It cannot recover which erased history made an earlier delivered slip.

Now change the deal: the fresh first join has already moved, its first total is 14, and its kept magnitude is one of 8 and 9. Either orientation is possible. Give the receiver an ordered slip (3,1). After really joining it, let the new slip make two legal replacements. Hand the listener only the second word.

| Kept and its side | Moved first pair | With helper | First receiver word | Second receiver word |
| --- | --- | --- | ---: | ---: |
| 8 left | (8,14) | (11,15) | 26 | 41 |
| 9 left | (9,14) | (12,15) | 27 | 42 |
| 8 right | (14,8) | (17,9) | 26 | 43 |
| 9 right | (14,9) | (17,10) | 27 | 44 |

For a joined pair (a,b), the second word is a + b + max(a,b), if its first move was legal. A mirror gives the same first word for every common helper, so one final replacement cannot distinguish orientation. A symmetric helper preserves reflection. If the magnitude is already known to be nine, the smallest asymmetric positive helper (2,1) suffices in two replacements. To distinguish both magnitude and side among all four promised candidates, either positive helper of total three gives a collision. With (2,1), retained nine on the left and eight on the right both yield 41. The two asymmetric helpers of total four, (3,1) and (1,3), succeed. No candidate rests before its word in these four-case deals.

The wider promise fails. Even with the same first total 14, join (5,2) with (6,1) to make (11,3), then move to (11,14). With receiver (3,1), its two words are 29 and 44, while the narrower nine-right case gives 27 and 44. The second word alone cannot decide between them. Also an unstepped (6,8) with (3,1) rests, so the moved-pair probe cannot be used there without changing the deal. Silence earns no verdict.

## Replay and bounds

The [reader](../../swirl/dido.py) uses only the final word and public totals or the announced fresh-partner probe. The [investigator](listener.py) preserves all hidden inputs and outcomes using the generated join and move. The [checks](../../tests/test_nine_listener.py) cover the six stock histories, all 1,470 preparations from two ordered sum-seven slips with last partner entries 1 through 7, excluding balanced first joins (15 give the genuine final slip and both words), and all 2,275 legal first-stage schedules with first joined coordinates 2 through 8 and partner coordinates 1 through 5. In the last range 2,076 produce a final word and 199 stop before it. Only the spoken cases enter the reader. The narrow probe compares all four rivals against every positive helper of total two through four, and the identical final-state proof has a finite replay of every common script through four acts with helpers (1,1), (1,2), (3,1) or a move.

~~~sh
python3 notes/nine/listener.py
python3 -m unittest -v tests.test_nine_listener
~~~
