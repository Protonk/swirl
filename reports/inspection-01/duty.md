# The third zero · Reed · 23 December 2026

First report verbatim

On reread before enumeration I added the two-live-replacement reading. It defeats 000: (60,6) with J sends 0 then 1, (12,6) with E sends 00. Take first hand once then second twice. If marking arrival join then first replacement, 000 works but counting zeros in 1000 fails. Marking both joins makes three zeros impossible. I will record conditional findings.

Run python3 -B reproduce.py for the original order.md. This reads the sum on the resulting slip as the sum of both entries. For each arrival pair, the six choices of two places for the left hand exhaust complete orders of taking four marks. All finite observed words are prefixes, since the reader must return each hand's slip before that hand advances and every partial order here can be extended by servicing remaining marks. Conversely, produce and take each mark on demand. This uses no obligation to finish. The hand labels in the replay belong to the tester alone.

* Mark the arrival join and first replacement. For prefix 000 each hand must contribute since each has at most two marks. Each hand's first zero excludes J. But JE gives 1000 in order left, left, right, right. Even a 000 rule fails with replay by taking right E twice then repeating that second mark with left J idle.
* Mark the two live replacements. JE and EE both give 000 with left once then right twice. For JE, return (145,261), then (158,82), then (158,240). For EE substitute (124,206) for the first. Right E is certain since right J starts with one. Left can replace once more and send 1 for J or 0 for E. Sign EE on 0000. No completion time is promised.
* Mark both joins. Each preparation emits one, hence at most two zeros. No actionable trigger.

Signed Reed, candidate for Astra inspection only.
