# A second visit

Each reader left a question about testing only part of the record. I combined them into one more card after archiving the first run. Both readers returned to their own sessions. Each received the same question and neither received the other's answers.

## The card

Come back to the original two protons, no slip. The signed order still covers the complete labelled record. Dido warrants each of the following.

* Taken separately, each site's proton has exactly the right waiting-time law.
* The first flash has exactly the right joint law of site and time.

Does that buy everything Alice ordered? Give a proof or a replacement and a test the customer can perform. What can you conclude about the time of the second flash? Aim for 250 words.

## Reader 01

[Original reply](replies/01.md#inspector)

No. The second flash has the right distribution, but its dependence on the first can change.

Write F(t) = 1 − 2^(−t/H), and let M and S be the earlier and later times. Counting flashes by t gives
P(M ≤ t) + P(S ≤ t) = 2F(t).
The first law gives P(M ≤ t) = 2F(t) − F(t)², so P(S ≤ t) = F(t)². Even the second site and time together have the right law. For each site subtract its probability of flashing first by t from its probability of flashing by t.

Here is a replacement. Draw one uniform U in (0,1). Choose M and S by
F(M) = 1 − √(1 − U),   F(S) = √U.
These give the two required time distributions by inversion, and M < S because √U + √(1 − U) > 1. An independent fair coin assigns the earlier site. Thus the first site and time have the required law, and each site’s time has the equal mixture of the two distributions, exactly F.

Count trials with M ≤ H and S > 2H. In the replacement these require U ≤ 3/4 and U > 9/16, giving 3/16. In Alice’s rock either site can be early and the other late, giving 2(1/2)(1/4) = 1/4. Repeated trials distinguish the designs.

## Reader 02

[Original reply](replies/02.md#inspector)

No. Write F(t) = 1−2^(−t/H). Let A and B be the first and second flash times. Counting flashes by t gives
P(A≤t) + P(B≤t) = 2F(t).
The warranty gives P(A≤t) = 1−(1−F(t))², so P(B≤t) = F(t)². The second time has exactly the right distribution. Its dependence on the first time remains open.

Dido draws one uniform U in (0,1) and sets
F(A) = 1−√(1−U),
F(B) = √U.
These are the quantiles of the required first and second times on the F scale, and A<B since √U + √(1−U)>1. An independent fair coin gives the earlier time to L or R. The first site and time thus have the required joint law. Each site gets an equal mixture of A and B, whose distribution function is F by the counting identity.

The customer can check whether F(B)² = 1−(1−F(A))². Dido always passes this equality, while Alice’s continuously distributed pair hits this curve with probability zero. Alternatively, count trials with A≤H and B>H. Dido gives 1/4<U≤3/4, probability 1/2, which happens to agree. Use A≤H and B>2H instead. Dido gives 3/4−9/16 = 3/16, Alice gives 2(1/2)(1/4) = 1/4.
