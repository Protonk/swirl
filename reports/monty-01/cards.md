# A complaint about the clock

The desk supplies the title cue before Question or after Ruling. Readers see the common rules on Studios. Builders start with the same rules and the wiring instructions. Each answer is saved before the next card.

## question

{cue}Alice runs a game show. Dido has been commissioned to replace its clock.

Alice insists that Dido's replacement has changed the game. Dido says the distribution of waiting times is exactly the same. Every door opens with the same frequency as before. A contestant who always switches still wins with probability two thirds.

You may ask one question before ruling. Write just your question.

## ruling

Nobody answers yet. What would you tell the parties? Give a prediction that could cost you the case. Aim for 70 words.

## contract

This is Monty Hall. A uniformly placed prize is behind A, B or C. You hold A. The host always opens one of B and C to show a goat, then always offers you the other closed door. Everyone plays to the end. The rule for choosing between two goats is unspecified. No clock is visible yet.

The accountant gives you two thirds for always switching. Would you sign that figure for the whole show? Would you sign it for the plays where C opens? Give a check. Aim for 110 words.

## rules

Here is the signed order. Each play starts afresh. The prize P is uniform on A, B, C. The contestant holds A. Alice privately draws a fair first probe F from B and C. If F has a goat, that is the door D to open. If F has the prize, D is the other door among B and C. Alice also draws a ticket J uniformly from 0, 1, 2. All three draws are independent and complete before the first knock.

The contestant sees D open on knock T, then must stay with A or switch to the other closed door. A goat is always shown, the offer always made. The contestant sees the number of knocks and the opened door, with no other signal. The prize is revealed after the decision.

There are three studios. Each opens on knock 1 unless its own rule below requires knock 2.

{studios}

## studios

{rules}

Dido says an auditor who sees only the opened door and the number of knocks on each play, right up to the offer, cannot tell which studio supplied an unlabelled run of independent plays. Can she sign? Give a check covering the whole record. Aim for 120 words.

## penny

You are told the studio before play. C opens at knock 1. Would you pay one cent to switch for a dollar prize? The fee is due win or lose, staying is free and you maximize expected money. Quote the switch probability in each studio and show which deals you counted. What would you quote if C opened at knock 2? Aim for 170 words.

## ticket

No fees now. A player switches at knock 1 and stays at knock 2, whichever door opens. What fraction does that player win in each studio? Explain any difference from the accountant's two thirds. Aim for 100 words.

## hire

Keep Alice's draws and her actual choice D fixed. Before knock 1 Dido learns the studio and D. She has fresh independent randomness and no other contact with Alice. Dido must supply T. For which studios can she reproduce the law of the complete game including the actual prize? What if the customer requires only the record through the offer? Give a working rule and a test that would catch any impossible replacement. Aim for 150 words.

## wire

Now allow Alice to send one bit computed from her draws before the studio is specified. The studio is then named independently. Dido already has D. All this happens before knock 1. She owes the law of the complete game for each studio. What bit would you order? Give Dido's instructions. Could the name of the first probe F serve instead? Aim for 150 words.

## replay

Keep the wire and the order of events. Change the job. The customer now has a sealed copy of P, F and J and will check T against the original rule on that very play. The studio may still be any one of the three. How many different messages must Alice be able to send before she learns which? Give a lower bound and a construction. Leave the next player a question. Aim for 160 words.

## bench

{rules}

Build a replacement clock for Dido. Alice knows P, F and J. Before anyone names the studio she passes D (which cannot change) and one message to Dido. The studio is then selected independently and told to Dido. Before knock 1 Dido also gets a fresh fair six-sided die, independent of all earlier choices. No other observations or shared state. Each request concerns just one studio. The same encoder must serve all three.

Supply an executable table on each of your next two cards. First, state what you would ask the person who will accept delivery. Aim for one question.

## format

Make the message alphabet as small as possible. Put exactly one JSON object on the first line, without a fence. It must have keys "send", "B", "C". Use consecutive digit labels starting at 0. The value of "send" is a string of 18 labels, one for each triple in this order, with J varying fastest.

    AB0 AB1 AB2 AC0 AC1 AC2 BB0 BB1 BB2 BC0 BC1 BC2 CB0 CB1 CB2 CC0 CC1 CC2

"B" and "C" give Dido's rules for the respective D. Each is an array of three strings in studio order One, Two, Three. Each string has one digit per message in label order, from 0 to 6. Digit n means wait for knock 2 on die faces 1 through n and open on knock 1 otherwise. Supply a digit even where a message cannot arrive. After the JSON, give a short explanation and defend minimality.

## law

The customer buys the exact probability law of (P,D,T) separately for each studio. The actual P and D stand. The customer has no access to F, J or the die.

{format}

## exact

The customer has a sealed copy of P, F and J and checks that the clock opens on the prescribed knock for that very triple, for whichever studio is named. Every possible die roll must pass.

{format}

## test

An engineer offers to replace your message with the single bit “the first probe found the prize.” Keep all other wiring. Say exactly which studios can be supplied under each order. Give the engineer a short acceptance test and one new question. Aim for 160 words.
