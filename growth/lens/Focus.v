From Stdlib Require Import List Bool Arith.
From Toromi Require Import Records Tape.
Import ListNotations.

(* Split the chronological tape into a prefix and suffix at each cut.
   Pack the extra observation at the front of the record. *)
Definition legal := seq 0 (length tape).
Definition rotation i := skipn i tape ++ firstn i tape.
Definition bare i := map fst (firstn 9 (rotation i)).
Definition read i :=
  (if snd (nth 8 (rotation i) (0,false)) then 1 else 0) :: bare i.
Definition ask i (_ : unit) := fst (nth 9 (rotation i) (0,false)).
Definition test obs := lookup (list_eq_dec Nat.eq_dec) Nat.eq_dec legal obs ask.
Definition nines := repeat 78 9.

Lemma collision :
  test bare nines tt = ambiguous /\
  test read (1 :: nines) tt = value 74 /\
  test read (0 :: nines) tt = value 66.
Proof. vm_compute. repeat split. Qed.

Lemma every_cut :
  length tape = 36 /\
  forallb (fun i => match test read (read i) tt with
    | value n => Nat.eqb n (ask i tt) | _ => false end) legal = true.
Proof. vm_compute. split; reflexivity. Qed.

Print Assumptions collision.
Print Assumptions every_cut.
