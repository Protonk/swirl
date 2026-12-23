import Swirl.Discovery
import Swirl.Third
import Swirl.Spend

namespace Swirl.Listening
open Discovery Receipt Third Spend Carry

/- Predictions: the same two offers will agree at every listening length.
   With small tags either hand can reverse its reports. A bound on freshly
   paid reports should need an explicit charge against actual uses. -/

/-- At most k ordinary calls, with the same stopping rule as the hands.
    k is a bound for the proof. The listener receives only the words. -/
def hearUpTo : Nat → Slip → List Nat
  | 0, _ => []
  | k+1, s =>
    match ordinary s with
    | none => []
    | some (_, t) => mass s :: hearUpTo k t

theorem reflected (s : Slip) (k : Nat) : hearUpTo k (mirror s) = hearUpTo k s := by
  induction k generalizing s with
  | zero => rfl
  | succ k ih =>
    have hmin : min (mirror s).1 (mirror s).2 = min s.1 s.2 := Nat.min_comm _ _
    have hm : mass (mirror s) = mass s := Nat.add_comm _ _
    simp only [hearUpTo, ordinary, hmin, mirror_move, hm]
    by_cases stop : min s.1 s.2 % 3 = 0
    · simp [stop]
    · cases move s <;> simp [stop, ih]

/-- One pair defeats every length of inspection, even when the listener
    is allowed to hear the sums after the first promised addition. -/
theorem all_lengths (read : Offer → Bool) (choose : Bool → Offer)
    (h : ∀ o, permitted (spend o (choose (read o)))) :
    ∃ x b, read x ≠ read b ∧ ∀ k,
      hearUpTo k (spend x (choose (read x))) =
      hearUpTo k (spend b (choose (read b))) := by
  obtain ⟨x,b,ne,ha,hb,_⟩ := binary_cross read choose h
  refine ⟨x,b,ne,fun k => ?_⟩
  rw [ha, hb, crossed_mirror x b, reflected]

def marks (p : FirstPair) (j : Bool) : List Bool :=
  ((freeRoute p j).map (fun r => r.2.1)).getD []

/-- The extra marks here may include receipts not yet delivered.
    A permutation conserves occurrences. Nothing assumes the observer
    can see the other marks or attribute them to a hand. -/
theorem out_of_order (p q : FirstPair) (l r : Bool) (extra : List Bool)
    (fresh : (false :: false :: false :: extra).Perm (marks p l ++ marks q r)) :
    l = false ∧ r = false := by
  have n := fresh.count_eq false
  cases l <;> cases r <;> simp [marks, free_routes] at n ⊢ <;> omega

/-- The last hypothesis is a condition on how reports are obtained.
    A transmitted description alone carries no such bound. -/
theorem charged_reports {e uses reports : Nat} {xs out : List Slip}
    (he : 0 < e) (r : Run e xs out uses) (hs : ∀ a ∈ xs, ok e a)
    (paidOnce : reports ≤ uses) :
    2 * reports + cost e out ≤ cost e xs := by
  have bound := budget he r hs
  omega

end Swirl.Listening
