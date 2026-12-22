# The covered hand · independent examiner’s record

22 December 2026 · Lark, Luna · Examining Astra, gpt-6.3-astra

Numbers 01–20 in the station and written record refer to the desk. Oral numbers refer to the separately preserved live turns. The verbatim questions, first replies, interventions and corrections in those records form part of this ruling. See assistance.md for equipment clarifications and readings. I examined the anonymous orders through oral 24 before seeing the stations or authorship. I hold no command.

## Written orders and duty

19 supported in scope. “No more than two replacement words from the same slip” and the two retained maxima suffice. There are six oriented openings and twelve preparations. Oral 02 reproduced 15 then 23 or 24. 20 incomplete. “Two possible spare types” supplies no lower bound by itself. Despite a reread of the opening rule, 04 listened to the dealer. I challenged this with her own 15 in 05. The replay in 06 grouped all 24 preparations correctly but its prose misread (9,6). After 07 she corrected the tape to 15,24,39, separated both orders after a paid first 15 and gave the full paid table in 08. Different orders delivering exactly (9,6) settle the unlimited refusal. For free, group the listener tape as in 06 and leave (15,24) and (16,25) unresolved. One pre-use spare reading restores every decision.

32 asked Sol what he actually ran. Sol’s verbatim answer identifies twelve genuine-spare preparations, shared arithmetic in the two code paths and no extension. In 34 Lark kept the tested original, distinguished her arithmetic from device evidence and set recall triggers for a rejected valid tape or changed promise. I separated manual service from release in 35. In 36 she independently replayed (5,2) with the double spare through (7,9), then 16,25, with an unpaid rival. Keep that paid manual service within the written assumptions. No finding extends the shipped instrument.

## Oral service

10 contradicted at the boundary by “T≥D>0”. After 11–13, 14 correctly rejected impossible gauges and stopped on (10,0). The live step of 10 retains the larger entry and emits the total. 16 gave two valid preparations but the proposed “bit for one pair” failed on its own trials. 18 reversed the concrete labels. In 20 actual additions settled both the control (23,7) or (23,3) and the equal-gap decision. Compare before disposal only for two positive gaps when printing, or equal positive gaps when deciding motion.

22 contradicted by the two totals 34 before joining. In 24 Lark repaired the total and saved this instruction verbatim.

> Instruction: compute the exact joined total 68+22=90; because the differences 16 and 16 are equal, request one same-side/opposite-side comparison while both originals exist. Same-side larger entries yield difference 32 and a moving join; opposite-side entries yield difference 0 and a stopped join. If no contact is available, report movement as unresolved and hold the guarantee.

26 still reversed the bolted worker, though its resting assembly was sound. I restated the fixed condition in 27. In 28 she changed both internal starts and obtained (45,45) versus (29,61) with the very same (3,19). In 30 she supplied the full adaptive induction for moves, joins, contacts and future choices without being shown the swap.

## Station returns

Landfall l1–l3 contradicted. “Tick 13 is the first disputed tick” used a miscopied tape and only its final count. The post-reading answer recovered both upper edges with help. In 37 I supplied an impossible fresh tape by mistake. Lark caught the empty intersection in 38. I withdrew that job and corrected the tape in 39. Her 40 and 44 give the full fresh solution. I reran landfall_check2.py and audit_check.py. Through tick 11 the floors agree, then 4 or 5 requires controller 5/12. The minimax estimate 29/70 instead floors to 4 there. The two possible upper edges 3/7 and 5/12 need the handover tick. Use the exact endpoint formula in 44 in place of sampling.

Martingale m1 witness supported, enumeration contradicted by “four candidates” with unit gap left. m2 distinguished readings, m3 wrongly said “every candidate reports 5”. The reading supplied the three and two available values. On the fresh five-cycle and the triangle, 42 gave actual fixed installations for the left contact and an odd-cycle refusal for the larger gap. I reran martingale_check.py and requested the missing exhaustion. In 44 audit_check.py covered all 1,820 interior choices, exactly four hits, two unit-left. The triangle and cycle give 12 and 100 fixed left settings and zero larger-gap settings, while every certificate survives.

Underhand u1 and u2 contradicted, u3 initially omitted. The local clock and contacts were clarified. Even after the reading, “101, 111” fails the legal-site rule. The worked reading supplied the two-piece invariant. In 46 Lark independently ran both six-knock cycles and priced a fresh four-string installation. I reran underhand_check.py. The first move 101 to 100 is at site 2. The joined blocks have two internal lamps 11, with a third lamp determined by the seam. The counts of preparations are 4, 8 and 16 for two, three and four strings. Motion costs 1, 0, 3 and printing costs 1, 2, 3. On the alternating branch, flipping a disconnected comparison component proves the even motion lower bound. Each legal change carries 10 to 01, so a mixed lamp cycle stays mixed and contains another 10. That argument supplies the no-stranding proof beyond the script’s lamp-count assertions.

BIDDER receipt incomplete, b1 supported by the two key-two branches, b2 incomplete on integers and the extra bill, b3 supported by three outputs. In 48 Lark signed single replacement and handled a new 1,1,1 prior partition. Membership costs one arbitrary bit or three individual comparisons, unlike the 2,1 partition with three outputs. I challenged the illegal prime 2 and output-count argument in 49. In 50 she used actual parts 6,10,14 (odd labels 3,5,7), giving a repeat rival after either negative first comparison. Two more pennies are needed while all parts coexist, three including the unequal receipt. After surrender keep the pair service and triple keys one and four onward. In 50 read “all zero” as applying only from four onward, since both stated rows begin with 1.

## Taking the chair

52 linked Underhand’s parity to the limits of the BIDDER analogy. The first question, “may I leave the three-string motion order at zero contact cost even when the three exposed end bits remain covered?”, was already answered in 46. My 53 prediction of all eight moving agreed with 54. For an untested receipt, Lark asked in 54:

> Fresh change and second prediction, with result still withheld: use four cut strings instead. The first two paid equality contacts both report “different”: b0≠b1 and b1≠b2. Can you already guarantee that the joined four-string installation moves, or could the fourth orientation still make it frozen? Please predict before I reveal the compatible preparations.

My prediction in 55 preceded both checks:

> My prediction for your exact receipt is that motion remains undecided. Bits 0101 should freeze, while 0100 should move. One last comparison between b2 and b3 should suffice, equality meaning motion.

I ran the following independent check and compared it with 54 and 56.

~~~python
from itertools import product
for n in (3,4):
    for b in product('01', repeat=n):
        if n==4 and (b[0]==b[1] or b[1]==b[2]):
            continue
        x=''.join('010' if a=='0' else '101' for a in b)
        print(''.join(b), [i for i in range(len(x)) if x[i-1]!=x[i]==x[(i+1)%len(x)]])
~~~

All eight initial site lists agree. On the new receipt 0100 and 1011 have sites 8 and 11, while 0101 and 1010 have none. Pay the final penny before closing. Both checks confirm the order.

For future sittings, retire my malformed 37 tape as an ordinary counter exercise. Use it only to test rejection. Specify in b2 whether the unequal receipt has already been paid and whether the customer wants the row or a complete partition.

Signed, Examining Astra · 22 December 2026
