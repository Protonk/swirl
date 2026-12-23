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

(** Note: Two receipts can come from one hand. Three must include one from each hand if each has two places and each place can be used once. *)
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
(** Note: If each fresh report costs a separate table use and each use costs two credits, four credits cannot pay for three fresh reports. *)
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

(* The two left inputs require two original left deliveries. These
   expressions specify values. Custody is proved in the Lean histories. *)
Definition first_return (opposite q e : bool) :=
  snd (if opposite then fst (two_deliveries q e) else snd (two_deliveries false q)).
Definition next_return (q e : bool) := snd (snd (two_deliveries q e)).
Definition together opposite q e :=
  add (write (first_return opposite q e)) (write (next_return q e)).

(** Note: Each returned slip can say 305. Swapping the first right delivery for another left one changes the joined pair from (500,500) to (390,610), regardless of the earlier uses of table 55. *)
Theorem in_hand : forall o q e,
  word (first_return o q e) = 305 /\ word (next_return q e) = 305 /\
  together o q e = if o then (500,500) else (390,610).
Proof.
  intros o q e. unfold together, first_return, next_return.
  rewrite (double_delivery q e), (double_delivery false q).
  destruct o; repeat split.
Qed.

Definition visitor : slip := (500,300).
Definition ready o q e := add (together o q e) visitor.

(** Note: The visitor brings both pairs to a call of 1800. When it meets the right return first, the same (1000,800) is possible without a table at 500. *)
Theorem return_post : forall o q e,
  ready o q e = (if o then (1000,800) else (890,910)) /\
  word (ready o q e) = 1800 /\
  (add (write (next_return q e)) (add (write (first_return o q e)) visitor)
   = ready o q e).
Proof.
  intros o q e. unfold ready.
  split. { rewrite (proj2 (proj2 (in_hand o q e))). destruct o; reflexivity. }
  split. { rewrite (proj2 (proj2 (in_hand o q e))). destruct o; reflexivity. }
  rewrite (proj1 grouping). unfold together.
  assert (comm : forall x y, add x y = add y x).
  { intros [a b] [c d]. unfold add; simpl. now rewrite (Nat.add_comm c a), (Nat.add_comm d b). }
  now rewrite (comm (write (next_return q e))).
Qed.

Definition help (onRight : bool) : slip := if onRight then (3,5) else (5,3).
Definition rests s := write (write s).
Definition fresh s :=
  if (fst s =? snd s) || (Nat.min (fst s) (snd s) mod 3 =? 0)
  then None else Some (word s).
Definition try_spare s b := fresh (add (rests s) (help b)).
Definition chosen s := help (right s).
Definition bits s := map (fun b : bool => if b then 1 else 0) (marks s).

(* A row is absent if a claimed call cannot be made. *)
Definition row s :=
  match fresh s, fresh (write s), try_spare s (right s) with
  | Some a, Some b, Some c =>
      [a;b] ++ bits s ++ [fst (rests s); snd (rests s); fst (chosen s); snd (chosen s); c]
  | _, _, _ => []
  end.

Definition rows q e := [row (ready true q e); row (ready false q e)].
Definition offered s :=
  match try_spare s true with
  | Some n => Some n
  | None => fresh (add (add (rests s) (help true)) (help false))
  end.

(** Note: No choice based on the two marks buys the third zero in both cases. The side of 1800 suffices. Leaving the second spare within reach also suffices. *)
Theorem one_more_zero : forall q e,
  rows q e = [[1800;2800;0;0;2800;1800;3;5;4608];
              [1800;2710;0;0;1800;2710;5;3;4518]] /\
  (~ exists choose : list bool -> bool, forall o,
      try_spare (ready o q e) (choose (marks (ready o q e))) <> None) /\
  (forall o, offered (ready o q e) = Some (if o then 4608 else 4526)).
Proof.
  intros q e. split.
  - unfold rows. rewrite (proj1 (return_post true q e)), (proj1 (return_post false q e)).
    vm_compute. reflexivity.
  - split.
    + intros [choose h]. pose proof (h true) as h1. specialize (h false).
      rewrite (proj1 (return_post true q e)) in h1.
      rewrite (proj1 (return_post false q e)) in h.
      change (try_spare (1000,800) (choose [false;false]) <> None) in h1.
      change (try_spare (890,910) (choose [false;false]) <> None) in h.
      destruct (choose [false;false]); [apply h|apply h1]; vm_compute; reflexivity.
    + intros o. rewrite (proj1 (return_post o q e)). destruct o; vm_compute; reflexivity.
Qed.

(** Note: Supply (1000,800) ready-made. Every test of that slip gives the same answer, even the experiment that goes on to earn the third zero at 4608. *)
Theorem supplied : forall q e,
  (forall test : slip -> bool, test (1000,800) = test (ready true q e)) /\
  row (1000,800) = [1800;2800;0;0;2800;1800;3;5;4608].
Proof.
  intros q e. pose proof (proj1 (return_post true q e)) as eq.
  change (ready true q e = (1000,800)) in eq.
  split.
  - intros test. now rewrite eq.
  - rewrite <- eq. pose proof (proj1 (one_more_zero q e)) as sheet.
    unfold rows in sheet. now injection sheet.
Qed.

(* The release gives the visitor access to the successor only. *)
Definition successor s :=
  let t := add (rests s) (help true) in
  match fresh t with
  | Some _ => write t
  | None => write (add t (help false))
  end.

Definition stopped s :=
  negb (fst s =? snd s) && (Nat.min (fst s) (snd s) mod 3 =? 0).

(* Each advance returns the actual word, successor and any unused visitor. *)
Definition advance (s : slip) (v : option slip) :=
  match fresh s, v with
  | Some w, _ => Some (w, write s, v)
  | None, Some t =>
      if stopped s && stopped t then
        option_map (fun w => (w, write (add s t), @None slip)) (fresh (add s t))
      else None
  | None, None => None
  end.

Definition two_calls s v :=
  match advance s v with
  | Some (a,t,u) =>
      match advance t u with
      | Some (b,_,r) => Some (a,b,u,r)
      | _ => None
      end
  | _ => None
  end.

Definition five_marks s :=
  match offered s, two_calls (successor s) (Some (3,4)) with
  | Some a, Some (b,c,_,_) => Some (marks s ++ [Nat.odd a; Nat.odd b; Nat.odd c])
  | _, _ => None
  end.

(** Note: Both preparations of 195 allow the same five marks with different places for the meeting. Give the visitor the spare and the pair can supply two calls on their own. *)
Theorem fourth_speaker : forall o q e,
  five_marks (ready o q e) = Some [false;false;false;true;false] /\
  two_calls (successor (ready o q e)) None = None /\
  two_calls (add (3,4) (help false)) None = Some (15,23,None,None) /\
  two_calls (successor (ready o q e)) (Some (3,4)) =
    Some (if o then (7411,12026,Some (3,4),None) else (7251,11780,None,None)).
Proof.
  intros o q e. unfold five_marks.
  rewrite (proj2 (proj2 (one_more_zero q e)) o).
  rewrite (proj1 (return_post o q e)).
  destruct o; vm_compute; repeat split.
Qed.

(* Give the reader the actual result and let them try a further addition.
   The Boolean records a spare original for the comparison alone. *)
Definition X : slip := (6,7).
Definition Y : slip := (4,3).
Definition Z : slip := (6,10).
Definition route36 (unused : bool) :=
  if unused then write (add Y Z) else add Z (add X Y).
Definition following s := option_map Nat.odd (fresh (write s)).

(** Note: The first two ways to make 36 deliver the same slip. On the third, the next addition is odd. *)
Theorem work_left :
  add Z (add X Y) = add (add Z X) Y /\
  write (write (route36 false)) = (36,56) /\
  (forall unused, fresh (route36 unused) = Some 36 /\
    following (route36 unused) = Some unused).
Proof.
  split. apply (proj1 grouping).
  split. reflexivity. intros []; split; reflexivity.
Qed.

Definition arm : slip := (21,35).
Definition other : slip := (35,21).
Definition guest56 := write (write (route36 false)).
Definition table56 := add guest56 (add arm other).
Definition shorter := add (write (add (add X arm) other)) Z.
Definition route204 (unused : bool) := if unused then shorter else table56.

(** Note: The test after 36 works after 204. An odd next sum identifies the delivery with an original left over. An even sum leaves open whether a table was made. *)
Theorem another_table :
  table56 = add (add guest56 arm) other /\
  write table56 = (204,112) /\
  (forall unused, fresh (route204 unused) = Some 204 /\
    following (route204 unused) = following (route36 unused)).
Proof.
  split. apply (proj1 grouping).
  unfold route204, table56, guest56.
  rewrite (proj1 (proj2 work_left)).
  split. reflexivity.
  intros u. rewrite (proj2 (proj2 (proj2 work_left) u)).
  destruct u; split; reflexivity.
Qed.

Definition before46 := add (write (write (add (3,4) (help false)))) (help true).

(** Note: Give me the same old mail in either case and I cannot use it to predict the next bit after 36 or after 204. Taking the actual slip after 46 lets me say 72 and 118. *)
Theorem old_box :
  (forall msg : list bool, forall read : list bool -> bool,
    exists unused, following (route36 unused) <> Some (read msg) /\
                   following (route204 unused) <> Some (read msg)) /\
  fresh before46 = Some 46 /\
  two_calls (write before46) None = Some (72,118,None,None).
Proof.
  split.
  - intros msg read. exists (negb (read msg)).
    rewrite (proj2 (proj2 (proj2 another_table) _)).
    rewrite (proj2 (proj2 (proj2 work_left) _)).
    destruct (read msg); split; discriminate.
  - split; reflexivity.
Qed.
