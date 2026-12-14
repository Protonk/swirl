import Swirl
open Swirl

-- Each perturbation fails alone. Refine the unit while keeping the same distances.
theorem thresholds :
    (pegs 4 17 32 13 ∧ ¬ pegs 4 17 32 14) ∧
    (pegs 4 18 32 14 ∧ ¬ strictPegs 4 18 32 14) ∧
    (strictPegs 8 35 64 26 ∧ ¬ pegs 8 35 64 28) ∧
    (pegs 4 19 33 14 ∧ 19 - 4 ≠ (14 : Nat)) := by
  unfold pegs strictPegs
  omega

-- A single black card at site 1 changes the descendant's first colour.
-- The first lamp can witness each isolated change of start time.
theorem descendants :
    (∀ x i, lamp (deal 3 (deal 1 x)) i = lamp (deal 2 (deal 2 x)) i) ∧
    (∃ x, deal 3 (deal 1 x) 0 ≠ deal 2 (deal 2 x) 0) ∧
    (∃ x, lamp (deal 2 (deal 1 x)) 0 ≠ lamp (deal 2 (deal 2 x)) 0 ∧
          lamp (deal 3 (deal 2 x)) 0 ≠ lamp (deal 2 (deal 2 x)) 0) := by
  refine ⟨twoDeals, ⟨fun i => i == 1, ?_⟩, ⟨fun i => decide (5 ≤ i), ?_⟩⟩ <;> decide

theorem crossings :
    ¬ book id id 1 1 1 1 ∧ book swap swap 1 1 1 1 ∧
    ¬ book swap swap 0 0 1 0 ∧ ¬ book swap swap 0 0 0 1 := by
  simp [original, renamed]

#print axioms paid
#print axioms integerMask
#print axioms thresholds
#print axioms descendants
#print axioms sameDecoder
#print axioms original
#print axioms renamed
#print axioms crossings
