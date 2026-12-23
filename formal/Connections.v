(** Arithmetic shared by the three papers. Each Note is printed verbatim.
    These are independent comparisons of records. The Lean histories
    establish the availability of the inputs. *)
From Stdlib Require Import List Bool PeanoNat Lia.
Import ListNotations.

Definition slip := (nat * nat)%type.
Definition A : slip := (21,34).
Definition E : slip := (30,55).
Definition P : slip := (34,21).
Definition Q : slip := (55,30).
Definition add (s t : slip) : slip := (fst s + fst t, snd s + snd t).
Definition J := add A E.
Definition word (s : slip) := fst s + snd s.
Definition high (s : slip) := Nat.max (fst s) (snd s).
Definition right (s : slip) := snd s <? fst s.
(* Used only on unequal inputs at a move. *)
Definition write (s : slip) : slip :=
  if right s then (fst s, word s) else (word s, snd s).
Definition answer (s : slip) := Nat.odd (high s).
Definition helped (s : slip) := add s (if answer s then P else add P Q).
Definition second (s : slip) := answer (write (helped s)).
Definition via (x : slip) := add (add A P) x.
Definition around := add A (add P Q).

(** Note: The same (34,21) that lets Eve say 140 and the joined slip say 195 makes a table with Alice. *)
Theorem first_choice :
  word (add E P) = 140 /\ word (add J P) = 195 /\ add A P = (55,55).
Proof. repeat split. Qed.

(** Note: No test of the two answers separates a real pair of yeses from Eve's first answer followed by Alice's second. *)
Theorem same_job : ~ exists f : bool * bool -> bool,
  f (answer J, second J) = true /\ f (answer E, second A) = false.
Proof. intros [f [h k]]. change (f (true,true) = true) in h.
  change (f (true,true) = false) in k. congruence. Qed.

Fixpoint listen (fuel : nat) (s : slip) : list nat :=
  match fuel with
  | 0 => []
  | S n => if (fst s =? snd s) || (Nat.min (fst s) (snd s) mod 3 =? 0)
           then [] else word s :: listen n (write s)
  end.

(** Note: After help, Alice and the joined slip sound alike for as long as we listen. Joining the table to (55,30) reproduces Alice's delivery alone. *)
Theorem solo : (forall n, listen n (helped A) = listen n (helped J)) /\
  helped A = via Q /\ helped J <> via Q.
Proof. split. intros [|[|[|n]]]; reflexivity. split; [reflexivity|discriminate]. Qed.

(** Note: The side of 195 separates Alice from the joined slip. It cannot separate Alice's two ways of reaching 195. *)
Theorem written_side :
  (word (helped A),right (helped A)) = (195,true) /\
  (word (helped J),right (helped J)) = (195,false) /\
  (word (via Q),right (via Q)) = (word around,right around).
Proof. repeat split. Qed.

Definition big : slip := (60,6).
Definition small : slip := (12,6).
Definition paid tag x := add x (add P tag).

(** Note: Regrouping three column sums preserves both entries. Letting the joined slip move before (34,21) arrives changes its first call from 261 to 206. *)
Theorem grouping :
  (forall a b c, add a (add b c) = add (add a b) c) /\
  word (paid big J) = 261 /\ word (add J big) = 206.
Proof. split. intros [a b] [c d] [e f]. unfold add; simpl. now rewrite !Nat.add_assoc.
  split; reflexivity. Qed.

(** Note: Two receipts can come from one hand. Three have to reach both hands if each has only two places to spend and a place cannot be spent twice. *)
Theorem both_hands :
  (forall l r : nat, l <= 2 -> r <= 2 -> l+r = 3 -> 0 < l /\ 0 < r) /\
  (exists l r : nat, l <= 2 /\ r <= 2 /\ l+r = 2 /\ r = 0).
Proof. split. intros; lia. exists 2,0; lia. Qed.

Definition leftE := paid big E.
Definition rightE := paid small E.
Definition received := [word leftE; word rightE; word (write leftE)].
Definition other_hand (made : bool) :=
  if made then write (write rightE) else write rightE.

(** Note: Even the words 206, 158, 330 leave two possible right slips. Only one already bears 240. *)
Theorem fourth_call : received = [206;158;330] /\
  other_hand false = (158,82) /\ other_hand true = (158,240) /\
  word (other_hand false) = 240 /\ word (other_hand true) = 398.
Proof. repeat split. Qed.

Definition marks s := [Nat.odd (word s); Nat.odd (word (write s))].

(** Note: Keeping (12,6) in reserve changes both calls for each arrival but preserves both marks. The marks cannot inventory the spare. *)
Theorem spare : forall x, x = E \/ x = J ->
  marks (paid small x) = marks (add x P) /\
  word (paid small x) <> word (add x P) /\
  word (write (paid small x)) <> word (write (add x P)).
Proof. intros x [->| ->]; split; [reflexivity|split; discriminate|reflexivity|split; discriminate]. Qed.

Definition reports (echo : bool) :=
  let left := paid small E in
  let other := paid small (if echo then J else E) in
  [word left; if echo then word left else word other; word (write left)].

(** Note: No test of the three numbers can tell whether a second slip paid for the second 158. *)
Theorem exact_echo : reports false = [158;158;240] /\
  ~ exists test : list nat -> bool, forall b, test (reports b) = b.
Proof. split. reflexivity. intros [test h]. pose proof (h true) as ht.
  specialize (h false). change (test [158;158;240] = true) in ht.
  change (test [158;158;240] = false) in h. congruence. Qed.

(* A count of reports can exceed the supply of fresh work only
   if some reports do not carry the charge in the premise. *)
(** Note: If each fresh report costs a table use and each use costs two credits, four credits cannot pay for three fresh reports. *)
Theorem opening_credit : forall reports uses remaining opening : nat,
  reports <= uses -> 2 * uses + remaining <= opening -> opening <= 4 -> reports < 3.
Proof. intros; lia. Qed.

Definition delivery s := (word s,write s).
Definition contents (used : bool) := (delivery (if used then via Q else around), E).

(** Note: Even a receipt giving 195 on the right, both entries after the call and the unused slip fails to decide whether a table was spent. *)
Theorem hidden_use : contents true = ((195,(110,195)),E) /\
  right (via Q) = true /\ right around = true /\
  ~ exists test : (nat * slip * slip) -> bool, forall b, test (contents b) = b.
Proof. repeat split. intros [test h]. pose proof (h true) as ht.
  specialize (h false). change (test (contents true) = false) in h. congruence. Qed.

Definition two_deliveries (q e : bool) :=
  (delivery (if q then via Q else around), delivery (if e then via E else add J P)).

(** Note: The two 195s can be separate additions. Replacing either route through a table by its alternative leaves both deliveries unchanged. *)
Theorem double_delivery : forall q e,
  two_deliveries q e = ((195,(110,195)),(195,(195,110))).
Proof. intros [] []; reflexivity. Qed.

(** Note: Two slips totalling 55 apiece make the table precisely when their left entries add to 55. Alice's slip fits its reverse and fails with another like itself. *)
Theorem fit : (forall s t, word s = 55 -> word t = 55 ->
  (add s t = (55,55) <-> fst s + fst t = 55)) /\
  add A P = (55,55) /\ add A A <> (55,55).
Proof. split.
  - intros [a b] [c d]. unfold word, add; simpl. intros h k. split.
    + intro p. now injection p.
    + intro p. rewrite p. f_equal. lia.
  - split; [reflexivity|discriminate].
Qed.
