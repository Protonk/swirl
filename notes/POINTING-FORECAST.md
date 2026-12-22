# Shall I take Dido's advice?

I'd have Alice look at her own mark once more just before fitting the
aperture. On this walk that gave her the better guess more often.
I'd keep Dido's letter too. Sometimes it catches a mistake Alice would
make alone. We can see both things go wrong in one place.

[Open the letter at mark 170](https://protonk.github.io/swirl/pointing/#letter).
The question has already earned Alice a loan. Dido reports zero and one
and Alice's mark is dark.

- Choose **Test both rules**. The letter predicts one lit section and
  Alice's own count predicts darkness. One section lights, so the
  letter rule works.
- Open the same link afresh, choose **Wait one step** and then
  **Test both rules**. Alice now has one arrival, so the two rules agree.
  At the test both sections are dark. Both predictions miss.

Either blade produces these results. Keeping the earlier darkness
prediction would have paid off in this particular delayed test. The two
openings are separate walks. Alice gets one test on each loan.

## Predictions entered before replay

For the immediate experiment, I predicted that copying Dido's letter
would beat always predicting both, and that Alice's own coarse count
might do better than the letter. The first prediction failed.

Before repeating the experiment with one extra footfall, I predicted
that both forecasts frozen at receipt would lose accuracy and that
refreshing Alice's count just before fitting would recover some of the
loss and give the strongest forecast. All three predictions about the
delayed accounting held.

## Same appointment, one change

The rules use only what Alice has received or can see before fitting.

- **Letter.** Predict the number of nonzero entries in Dido's two counts.
  The letter is the same at receipt and after waiting.
- **Own count.** Read Alice's ordinary count at her selected mark and
  predict the smaller of that count and two. In the delayed experiment,
  either keep the count from receipt or refresh it immediately before fitting.
- **Always both.** Commit to two lit sections on every loan.

All rules use the same question, wait for the same loan and test on
the same footfall. The comparison ends with that test.
The extra step is taken holding the aperture, before fitting. Receipt
is two footfalls after the question. An immediate test occurs on the
third footfall and a delayed test on the fourth. The game button
**Test both rules** uses the freshly available count at that appointment.

## The accounting

Take every one of the 2,048 starting places and every initially lit mark.
Send either the count or the count with the two unordered neighbours.
For every unique reply, make one trial for each of the two hidden blades.
Score one point for the correct number of lit sections.

| Form of question | Questions | Loans | Trials on both blades |
| --- | ---: | ---: | ---: |
| Count alone | 130,196 | 4,302 | 8,604 |
| With neighbours | 130,196 | 20,922 | 41,844 |
| Total | 260,392 | 25,224 | 50,448 |

The two timings have exactly the same questions and loans. A refusal
costs two footfalls and supplies no aperture to test. All three rules
are scored on the same 50,448 trials in each timing.

| Forecast | Immediate | One extra step |
| --- | ---: | ---: |
| Letter | 34,936 (69.25%) | 33,394 (66.19%) |
| Own count at receipt | 41,546 (82.35%) | 39,818 (78.93%) |
| Own count before fitting | 41,546 (82.35%) | 41,800 (82.86%) |
| Always both | 35,340 (70.05%) | 34,152 (67.70%) |

Refreshing the count changes 5,284 delayed forecasts. It repairs 3,292
errors and spoils 1,310 correct guesses, gaining 1,982 correct
predictions at the same delayed test.

| Form of question | Letter, immediate | Own count, immediate | Letter, delayed | Frozen count, delayed | Refreshed count, delayed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Count alone | 6,896 | 7,448 | 6,596 | 7,126 | 7,414 |
| With neighbours | 28,040 | 34,098 | 26,798 | 32,692 | 34,386 |

At the immediate test, copying Dido wins over Own count on 2,628 trials,
while Own count wins over the letter on 9,238. At the delayed test, the
letter wins over the refreshed count on 2,314 trials and the refreshed
count wins over the letter on 10,720. Each rule can supply a useful
prediction on a particular occasion even when its overall score is lower.

## Two more appointments

Start a fresh notebook and take one footfall. Send the count with its
neighbours. On the first-third blade the investigator can reproduce
these immediate tests.

| Selected mark | Question (count, neighbours) | Dido's letter | Alice's count at receipt | Tested sections |
| ---: | --- | --- | ---: | --- |
| 85 | (2, 1, 2) | (0, 2) | 2 | (0, 1) |
| 171 | (1, 1, 2) | (0, 1) | 2 | (1, 1) |

At mark 85, copying Dido gives the correct prediction of one lit section.
At 171, Own count gives the correct prediction of both. In both cases
Alice knows her ordinary count and the letter. The investigator also
knows the installed blade and the later reading.

Another appointment shows a limit on exact predictions. The opening
question at mark 77 with neighbours gives the same (1,1) letter and
ordinary compass observations under both blades, but one installation
later lights both sections and the other lights one. See
[the two walks](POINTING.md).

## The next change

Send a question only when the selected mark has exactly one arrival.
Keep the two timings and all three rules, and count refusals as well
as successful loans. This would measure whether the choice of when
to ask improves the forecast at the expense of fewer opportunities.

The finite scoring here gives equal weight to every eligible combination
of starting place, lit mark, letter form and blade. A person steering on
a continuing walk chooses different appointments and may earn different rates.

The [player rules](../swirl/dido.py) have only the received pair or one
coarse count as argument. The [experiment](../figures/pointing/forecast.py)
rebuilds exact integer bearings, enumerates the hidden starting places
and blades, and scores against the later measured sections. The
[finite check](../tests/test_pointing_forecast.py) verifies both ledgers
and the worked appointment.

Run from the root.

```sh
python3 figures/pointing/forecast.py
python3 -m unittest -v tests.test_pointing_forecast
```
