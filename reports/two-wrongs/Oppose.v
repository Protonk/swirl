From SwirlAudit Require Import Swirl.
From Stdlib Require Import Bool Arith Lia.

Example thresholds :
  (pays 13 13 15 /\ ~ pays 14 13 15) /\
  (pays 14 14 14 /\ ~ clears 14 14 14) /\
  (clears 26 27 29 /\ ~ pays 28 27 29) /\
  (pays 14 15 14 /\ 15 <> 14).
Proof. unfold pays, clears. lia. Qed.

(* The actual dealers start red, then toggle once for each report. *)
Fixpoint face (x : tape) k :=
  match k with
  | 0 => false
  | S i => xorb (face x i) (flash x i)
  end.
Definition deal k x : tape := fun i => face x (k+i).

Lemma obeys k x : follows x (deal k x) k.
Proof. intro i. unfold deal. rewrite Nat.add_succ_r. reflexivity. Qed.

Example descendants (x : tape) :
  forall i, flash (deal 2 (deal 2 x)) i = flash (deal 3 (deal 1 x)) i.
Proof. eapply listeners; apply obeys. Qed.

Example different_cards :
  let x := fun n => Nat.eqb n 1 in
  deal 2 (deal 2 x) 0 <> deal 3 (deal 1 x) 0.
Proof. discriminate. Qed.

Example crossings :
  ~ agrees (readT H) (readH T) 1 1 1 1 /\
  agrees (readT (flip H)) (readH (flip T)) 1 1 1 1 /\
  ~ agrees (readT (flip H)) (readH (flip T)) 0 0 1 0 /\
  ~ agrees (readT (flip H)) (readH (flip T)) 0 0 0 1.
Proof. rewrite submitted, !exchanged. lia. Qed.

Print Assumptions fixed_total.
Print Assumptions mask.
Print Assumptions thresholds.
Print Assumptions descendants.
Print Assumptions different_cards.
Print Assumptions missing_colour.
Print Assumptions unchanged.
Print Assumptions submitted.
Print Assumptions exchanged.
Print Assumptions crossings.
