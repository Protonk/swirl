# What the listener can tell

## Prediction before checking

Move words are unchanged by reversing a slip, and both `move` and `join` commute with reversing all their inputs. A listener with no common reference for left and right therefore cannot infer a global reversal from her own move-word sequence. A stationary slip can provide a relative reference if both slips’ ordered starts are known to agree, but the arithmetic words do not certify that starting agreement. I predict a conditional positive-word test may work when a common ordered start is paid for, while another preparation can counterfeit it when that promise is removed.

## Tested common-start receipt

The traveler and stationary companion start as the same ordered slip $(a,b)$ with $0<a<b$. Alice hears one move before departure, so the sendoff is $a+b$. The traveler moves to $(a+b,b)$. Join the stationary slip with either a kept or swapped return.

- Keeping the places delivers $(2a+b,2b)$.
- Exchanging the places delivers $(a+b,a+2b)$.

Both first listener words are $2a+3b$. The second listener word adds the larger delivered entry. Thus the three words are sendoff, $2a+3b$, then the next call. For the swapped delivery, both gaps equal $a+2b$. For the kept delivery, the second gap is $2b$ when $b>2a$, or $2a+b$ when $b<2a$. Neither equals $a+2b$ for positive unequal $a,b$. The exceptional boundary $b=2a$ makes the kept delivery equal, so it produces no listener word at all. Silence cannot stand in for a third word without a bell.

For $(3,5)$, the common-start sendoff is 8. A swapped return gives $(8,13)$ and listener words 21,34, making gaps 13,13. A kept return gives $(11,10)$ and words 21,32, making gaps 13,11. Every emitted word is positive. The script checks all 50 pairs $1\le a<b\le11$, excluding the five $b=2a$ boundaries. For example, with $(1,2)$ the kept join $(4,4)$ has no word. The swapped join $(3,5)$ speaks 8,13.

## Counterfeit without a common beginning

The common-start promise is essential. In the target preparation, the stationary slip is $(3,5)$ and the traveler also starts $(3,5)$. It moves to $(8,5)$, says 8, and is swapped on return to $(5,8)$. The join is $(8,13)$. Alice hears 21, then 34.

The counterfeit keeps the same stationary slip $(3,5)$, but the traveler starts $(5,3)$. It moves to $(5,8)$ and is not swapped. The join is exactly $(8,13)$ in the same order. Its sendoff is still 8 and Alice again hears 21, then 34. The two traveler starts have the same unordered entries, so without a common reference for left and right Alice cannot tell whether they matched initially. The arithmetic word record is identical even though one preparation returned a reversal and the other did not.

The dealer can supply matching starts. Certifying agreement on loose stock would take a further instrument. The reader receives that promise separately as `matched`.

## Check and refusal

The script uses `swirl.slips.move`, `swirl.slips.join` and compares its spoken words with `swirl.nine.listen`. Its first draft recorded the resulting total instead of the number spoken before the move. The $(3,5)$ case caught that one-step lag. Moving to $(8,5)$ says 8. The next move says 13. Run `python3 notes/return-road/listener.py` from the repository root.

`figures/return-road/listen.js` gives Alice only the operations and words. `start(home, away, carry)` takes two separate positive slips. Its first `move()` performs the traveling move, returns that positive word, then applies `carry` to the moved slip. Only identity and reversal carries are allowed. `join()` consumes the traveler and stationary slip. Two following `move()` calls return their words or `null` when the slip rests. Out-of-order calls throw. A failed sendoff retires the run and cannot be followed by a join. No getter exposes either slip. `read(words, matched)` returns `null` unless the common ordered start is invoiced and the input is three increasing positive words. Otherwise it reports whether the two gaps are equal.

I refuse the unconditional claim that a returned reversal can be inferred from listener words. With a certified matched opening and the stated single travel move, equal gaps identify the swapped return away from $b=2a$. Without that promise, the $(3,5)$ counterfeit gives exactly the same delivery and calls.
