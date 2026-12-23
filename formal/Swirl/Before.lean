import Swirl.ReturnPost

namespace Swirl.Before
open Spend ReturnPost ThreeHands

/- Prediction. Let visitors in from the beginning, with no limit on
   their number. One or zero 195 calls still cannot give Alice her own
   1800. It should suffice to follow low-cost results up to that total. -/

/-- These lists include every possible slip of total at most 1800
    obtainable at cost zero or one 195. Overestimates are harmless. -/
def free : List Slip := [precursor true, precursor false, spare, (1000,600)]
def oncePaid : List Slip :=
  [returned true, returned false, heldReturn true, heldReturn false, (805,495), (695,605)]

/-- Lower bound on how many 195 calls have gone into this slip. A slip
    above 1800 can never return to 1800, so forget its cost entirely. -/
def need (s : Slip) :=
  if 1800 < mass s ∨ s ∈ free then 0 else if s ∈ oncePaid then 1 else 2

def due (xs : List Slip) := (xs.map need).sum

theorem bounded (s : Slip) : need s ≤ 2 := by
  unfold need
  split
  · decide
  · split <;> decide

theorem small {s : Slip} (h : need s < 2) (bound : mass s ≤ 1800) :
    s ∈ free ++ oncePaid := by
  apply Classical.byContradiction
  intro h'
  simp only [List.mem_append, not_or] at h'
  simp [need, Nat.not_lt_of_le bound, h'.1, h'.2] at h

theorem on_target {s : Slip} (h : mass s = 1800) : need s = 2 := by
  have checked : (free ++ oncePaid).all (fun t => mass t != 1800) := by decide
  have b := bounded s
  apply Classical.byContradiction
  intro ne
  have k := List.all_eq_true.mp checked s (small (by omega) (by omega))
  simp [h] at k

theorem step {s t : Slip} (ok : ¬ held s) (m : move s = some t) :
    need t ≤ need s + (if mass s = 195 then 1 else 0) := by
  by_cases gt : 1800 < mass s
  · have h : 1800 < mass t := by
      unfold mass at *
      unfold move at m
      split at m
      · simp at m; subst t; omega
      · split at m <;> simp at m; subst t; omega
    simp [need, h]
  have b := bounded t
  by_cases lt : need s < 2
  · have mem := small lt (by omega)
    simp only [free, oncePaid, List.cons_append, List.nil_append, List.mem_cons,
      List.not_mem_nil, or_false] at mem
    rcases mem with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
      simp [precursor, returned, InHand.delivery, heldReturn, InHand.stopped, spare,
        held, Live, move] at ok m <;> subst t <;> decide
  omega

/-- The finite list only includes unequal pairs. A table would already
    carry two charges (or have overshot the target). -/
theorem meet {s t : Slip} (h : JoinAllowed s t) :
    need (join s t) ≤ need s + need t := by
  have b := bounded (join s t)
  by_cases gt : 1800 < mass (join s t)
  · simp [need, gt]
  by_cases lt : need s + need t < 2
  · have sm : mass (join s t) = mass s + mass t := by simp [join, mass]; omega
    have ms := small (s := s) (by omega) (by omega)
    have mt := small (s := t) (by omega) (by omega)
    let low := free ++ oncePaid
    have checked : low.all (fun a => a.1 != a.2 &&
        low.all (fun b => min a.1 a.2 % 3 != 0 || min b.1 b.2 % 3 != 0 ||
          decide (need (join a b) ≤ need a + need b))) := by decide
    have hs := List.all_eq_true.mp checked s ms
    have ht := List.all_eq_true.mp checked t mt
    simp only [Bool.and_eq_true, bne_iff_ne] at hs ht
    have hp := List.all_eq_true.mp hs.2 t mt
    rcases h with h|h|h
    · simpa [h.1.2, h.2.2] using hp
    · exact False.elim (hs.1 h.1)
    · exact False.elim (ht.1 h.1)
  omega

def before (words : List Nat) : Nat :=
  (words.takeWhile (· != 1800)).count 195

theorem before_call {xs out : List Slip} {address n : Nat} {words : List Nat}
    (r : LegalRun address xs out n words) (made : 1800 ∈ words) :
    2 ≤ due xs + before words := by
  induction r with
  | stop xs => simp at made
  | @walk xs tail out n s t words pick free' m later ih =>
    unfold due at *
    rw [perm_sum (pick.map need)]
    simp only [List.map_cons, List.sum_cons] at *
    by_cases h : mass s = 1800
    · rw [on_target h]; omega
    have k := step free' m
    specialize ih (by simpa [Ne.symm h] using made)
    simp only [before, List.takeWhile_cons, bne_iff_ne, if_pos h, List.count_cons, beq_iff_eq] at *
    omega
  | @meet xs tail out n s t words pick legal later ih =>
    specialize ih made
    unfold due at *
    rw [perm_sum (pick.map need)]
    simp only [List.map_cons, List.sum_cons] at *
    have k := meet legal
    omega

theorem two_earlier {xs out : List Slip} {address n : Nat} {words : List Nat}
    (opening : ∀ s ∈ xs, s = precursor true ∨ s = precursor false ∨ s = spare)
    (r : LegalRun address xs out n words) (made : 1800 ∈ words) :
    2 ≤ before words := by
  have zero : due xs = 0 := by
    clear r
    induction xs with
    | nil => rfl
    | cons s tail ih =>
      simp only [List.forall_mem_cons] at opening
      have h := ih opening.2
      have hs : need s = 0 := by rcases opening.1 with rfl|rfl|rfl <;> decide
      simp [due] at h ⊢
      simp [hs, h]
  simpa [zero] using before_call r made

/-- Each paid 195 needed a different original of total 195.
    The observer need never have been told the size of the stock. -/
theorem two_originals {xs out : List Slip} {address n : Nat} {words : List Nat}
    (opening : ∀ s ∈ xs, s = precursor true ∨ s = precursor false ∨ s = spare)
    (r : LegalRun address xs out n words) (made : 1800 ∈ words) :
    2 ≤ wordStock 195 xs := by
  have good : ∀ s ∈ xs, ok 195 s := by
    intro s hs
    rcases opening s hs with rfl|rfl|rfl <;> simp [ok, Positive, precursor, spare, mass]
  have before_le : before words ≤ words.count 195 :=
    List.Sublist.count_le 195 (List.takeWhile_sublist _)
  have cost := word_budget (by decide) r good
  have paid := two_earlier opening r made
  omega

/-- An unrestricted import can be spent without a single prior call. -/
theorem imported :
    LegalRun 500 [(1000,800)] [(1000,1800)] 0 [1800] ∧ before [1800] = 0 := by
  exact ⟨.walk (s := (1000,800)) (t := (1000,1800)) (tail := [])
    (by decide) (by simp [held, Live]) (by decide) (.stop _), rfl⟩

/-- The two histories agree even on every spoken word, with the guest
    available throughout. Only one uses the table at 500. -/
theorem two_ways (through : Bool) :
    LegalRun 500 [precursor true,precursor false,spare] [(1000,1800)]
      (if through then 1 else 0) [195,305,195,305,1800] := by
  have last : LegalRun 500 [(1000,800)] [(1000,1800)] 0 [1800] := imported.1
  have finish : LegalRun 500 [(195,305),(305,195),spare] [(1000,1800)]
      (if through then 1 else 0) [1800] := by
    cases through
    · have quick : LegalRun 500 [(805,495),(195,305)] [(1000,1800)] 0 [1800] :=
        .meet (s := (805,495)) (t := (195,305)) (tail := [])
          (by decide) (by simp [JoinAllowed, held, Live]) last
      exact .meet (s := (305,195)) (t := spare) (tail := [(195,305)])
        (by decide) (by simp [JoinAllowed, held, Live, spare]) quick
    · have seat : LegalRun 500 [(500,500),spare] [(1000,1800)] 1 [1800] :=
        .meet (s := (500,500)) (t := spare) (tail := [])
          (by decide) (by simp [JoinAllowed, held, Live, spare, Fits, GuestAt]) last
      exact .meet (s := (195,305)) (t := (305,195)) (tail := [spare])
        (by decide) (by simp [JoinAllowed, held, Live]) seat
  refine .walk (s := (110,85)) (t := (110,195)) (tail := [(85,110),spare])
    (by decide) (by simp [held, Live]) (by decide) ?_
  refine .walk (s := (110,195)) (t := (305,195)) (tail := [(85,110),spare])
    (by decide) (by simp [held, Live]) (by decide) ?_
  refine .walk (s := (85,110)) (t := (195,110)) (tail := [(305,195),spare])
    (by decide) (by simp [held, Live]) (by decide) ?_
  exact .walk (s := (195,110)) (t := (195,305)) (tail := [(305,195),spare])
    (by decide) (by simp [held, Live]) (by decide) finish

end Swirl.Before
