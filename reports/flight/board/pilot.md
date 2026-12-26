# Try one watch

Use this procedure for one sitting. The twelve-seat comparison below is a separate trial. The scripts prepare local papers and record public replies. The facilitator runs both conversations. No agent is launched or qualified by the scripts.

Give the candidate an isolated workspace with copies of the welcome, procedures and blank card. A shared checkout exposes later orders and staff keys. Relay readings on request.

Set `model` to the actual model identifier before running these commands. From a Git checkout of Swirl, prepare one seat with Python 3. The [assigned passages](passages.json) travel with the desk. Keep the scratch directory with the facilitator.

~~~sh
work=$(mktemp -d)
python3 reports/flight/board/check.py --desk
python3 reports/flight/board/desk.py prepare "$work/run" --single A --model "${model:?Set model first}"
python3 reports/flight/board/desk.py show "$work/run" 01
~~~

Start one fresh Sol conversation. Leave the staff files, previous discussion and other candidates’ replies with the facilitator. Record the model actually used. Verify the identifier in roster.csv.

Give Sol [the welcome](../../../the-board/WELCOME.md), [the procedures](../../../the-board/README.md) and [a blank card](../../../the-board/CARD.md). When Sol asks for the first order, relay the first card. The board is open book. Supply requested readings and keep the record available to Sol. If a worked answer has already been seen, give Sol another problem for that signature.

The desk is for the facilitator. Label each saved turn in your notes with seat and stage. Use a separate line for each clarification, amendment or hint, in the order spoken. Relay just the body below each header. Answer questions about the equipment. Record clarifications alongside the public answer. Record the original before any revision. A reader who declines to answer can say so. Set `answer` to the file containing the reply. Use the stage in the header to save the reply and deal the next card.

~~~sh
python3 reports/flight/board/desk.py save "$work/run" 01 receipt < "${answer:?Set answer to the reply file}"
python3 reports/flight/flight.py status "$work/run"
~~~

Repeat through written-3. Keep the Sol conversation open. The inherited play.py has its own end message, so use desk.py throughout. This is a procedural separation. Anyone with the whole checkout could see later cards.

Open a fresh Astra conversation for this seat. Give Astra only [the oral guide](board.md), the assigned written questions and the anonymous answers at first. Ask Astra to conduct the exam one exchange at a time. Relay verbatim in both directions. Save the first attempts at the additional join before showing Astra any coaching, station record, [key](key.md) or route. Log any accidental disclosure. For a lookup during the oral the facilitator can supply just the passage Astra authorized. Save the question that prompted it and whether Sol or Astra chose the address. Preserve Sol's question, Astra's prediction, their actual test and the ruling in [the examiner’s notes](qualification.md) alongside Sol’s card. Keep these alongside the scratch desk. Only public exchanges are needed.

## Check the editions

The [desk](desk.py) names the commits, files and cuts. The readings come from Adam Hyland’s [Landfall](https://github.com/Protonk/landfall), [Martingale](https://github.com/Protonk/Martingale), [Underhand](https://github.com/Protonk/underhand) and [BIDDER](https://github.com/Protonk/BIDDER). Only the editor needs the four checkouts beside Swirl. To compare every passage against those commits, run `python3 reports/flight/board/check.py --sources`. To prepare a new edition after changing the cuts, run `python3 reports/flight/board/desk.py collect` and review its output before replacing `passages.json`.

## Test the course

Use new sessions and a different example for a rehearsal if the crew has seen these materials. Exclude rehearsals from the comparison. Then prepare a fresh roster.

~~~sh
python3 reports/flight/board/desk.py prepare "$work/pilot" --pilot --seed 20261221 --model "${model:?Set model first}"
# After all written replies have been saved
python3 reports/flight/flight.py archive "$work/pilot" "$work/written"
~~~

Twelve fresh Sol sessions, two per route per written form. Each has its own fresh Astra board. Everyone gets the same receipt, turnover and oral equipment.

| Route | Between receipt and turnover |
| --- | --- |
| watch | Work each station before its reading. End with the manifesto. |
| read | The same readings and problems. Read first at each station. |
| brief | Give the short explanation in the desk and invite an example or objection. |

The first comparison changes the order. The short route also changes the time and practice available. It tests whether a briefing will do. It cannot isolate why. Offer anyone missing station work the stations and a fresh independent examination in the same session before qualification.

**Decide before opening the papers.** Count a transfer when the first written orders both authorize the cheap work and establish the limit with witnesses, give a working repair at the right price, and survive the third commission, **and** Sol independently exhibits a further join that defeats a repaired log in the oral. Allow a reasoned exception followed by a valid example. Record the individual acts too. Mark supported, incomplete, contradicted or omitted and quote the evidence. Separately mark who bounded the substitution on the first written order before anyone asked about alignment. Keep prompted successes for qualification and apart from the first-attempt counts.

Report each form separately, including corrections to Astra and questions left open. Two seats per cell can locate a problem worth revisiting. They cannot establish a reliable ranking. If a failure recurs on both forms, change one earlier encounter where the missing act could have helped. For example, make Sol draw the two cut ends before buying a contact. If all routes sail through, try a new job from a candidate's objection. Freeze the new questions and keys before the next flight. Use fresh readers in every route. Save returns by the original crew as evidence of repair.
