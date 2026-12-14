From Stdlib Require Import Bool Arith Lia.

(* Measure the two payments directly, without a lift or an opening. *)
Definition pays (price a b : nat) := price <= Nat.min a b.
Definition clears (price a b : nat) := price < Nat.min a b.

Lemma fixed_total a b : a + b = 28 -> (pays 14 a b <-> a = 14).
Proof. unfold pays. lia. Qed.

Lemma mask a b : pays 14 a b <-> clears 13 a b.
Proof. unfold pays, clears. lia. Qed.

(* Start with what the listener heard. No red reference is assumed. *)
Definition tape := nat -> bool.
Definition flash (x : tape) i := xorb (x i) (x (S i)).
Definition follows (x y : tape) k :=
  forall i, y (S i) = xorb (y i) (flash x (k+i)).

Lemma heard x y k : follows x y k -> forall i, flash y i = flash x (k+i).
Proof.
  intros H i. unfold flash at 1. rewrite H.
  destruct (y i), (flash x (k+i)); reflexivity.
Qed.

Lemma listeners x y z w v :
  follows x y 2 -> follows y z 2 -> follows x w 1 -> follows w v 3 ->
  forall i, flash z i = flash v i.
Proof.
  intros A B C D i. rewrite (heard _ _ _ B), (heard _ _ _ D).
  rewrite (heard _ _ _ A), (heard _ _ _ C). reflexivity.
Qed.

Lemma missing_colour (x y : tape) :
  (forall i, flash x i = flash y i) ->
  forall n, xorb (x n) (y n) = xorb (x 0) (y 0).
Proof.
  intros H n. induction n as [|n IH]; [reflexivity|].
  rewrite <- IH. specialize (H n). unfold flash in H.
  destruct (x n), (x (S n)), (y n), (y (S n)); simpl in *; congruence.
Qed.

(* Count symbols received on the six off-A slips. The receiver only needs
   frequencies of symbols 2 and 3. Report One, Two, and their intersection. *)
Record wire := { twos : nat; threes : nat }.
Definition H := Build_wire 3 2.
Definition T := Build_wire 2 1.
Definition flip w := Build_wire (threes w) (twos w).
Record counts := { one : nat; two : nat; both : nat }.
Definition readH w := Build_counts (twos w) (threes w) 0.
Definition readT w := Build_counts (twos w + threes w) (twos w) (twos w).

Definition agrees (u v : counts) (a b c d : nat) :=
  let n := a+b+c+d in
  let sum f := f (readH H)*a + f (readT T)*b + f u*c + f v*d in
  sum one = 3*n /\ sum two = 2*n /\ sum both = n.

Lemma unchanged w : readT (flip (flip w)) = readT w.
Proof. destruct w. reflexivity. Qed.

Lemma submitted a b c d :
  agrees (readT H) (readH T) a b c d <-> a=b /\ c=0 /\ d=0.
Proof. unfold agrees. simpl. lia. Qed.

Lemma exchanged a b c d :
  agrees (readT (flip H)) (readH (flip T)) a b c d <-> a=b /\ c=d.
Proof. unfold agrees. simpl. lia. Qed.
