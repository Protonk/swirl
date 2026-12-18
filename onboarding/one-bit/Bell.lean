import Underhand.Finite.Join

/-!
# How long has it been quiet?

Alice chooses three pieces independently and joins them all at once.
One tick means one actual exchange anywhere on the ring. One bell
marks a change at the chosen switch. Only the ticks before the first
bell are at issue. A quiet run need only be possible in some order.
-/

namespace Swirl.Bell

open Underhand.Circuit

abbrev Ends := Bool × Bool × Bool
abbrev Door := Fin 3

def agree (p : Ends) : Bool := p.1 == p.2.1 && p.2.1 == p.2.2

/-- Number the three switches of the first piece 0, 1, 2.
Moving the clerk rotates the reading, leaving the splice alone. -/
def state (i : Door) (p : Ends) : Bool × Row :=
  let w := (atB p.1 ++ atB p.2.1 ++ atB p.2.2).rotateLeft i.val
  (w.headD false, places w)

/-- A tick is counted even when the bell stays silent. -/
def possible (i : Door) (n : Nat) (p : Ends) : Prop := Quiet n (state i p)

/-- Silence is evidence only when the record can actually be obtained. -/
def certifies (i : Door) (n : Nat) : Prop :=
  (∃ p, possible i n p) ∧ ∀ p, possible i n p → agree p = true

/-- The investigator has three switches to choose from and eight settings. -/
theorem budget (i : Door) (p : Ends) :
    inv (state i p).2 =
      if agree p then 12 - 3*i.val
      else if p.1 == p.2.1 then 2 - i.val
      else if p.2.1 == p.2.2 then 5 - i.val
      else 8 - i.val := by
  rcases p with ⟨a,b,c⟩
  decide +revert

theorem silence (i : Door) (n : Nat) (p : Ends) :
    possible i n p ↔ n ≤ inv (state i p).2 :=
  quiet_iff _ _

/-- The greatest wait among disagreeing triples is attained by 101.
Here 101 names three ends, not the three switches of one piece. -/
theorem mixed (i : Door) (n : Nat) :
    (∃ p, possible i n p ∧ agree p = false) ↔ n ≤ 8 - i.val := by
  constructor
  · rintro ⟨p,h,ne⟩
    rw [silence, budget, ne] at h
    simp only [Bool.false_eq_true, ↓reduceIte] at h
    split at h
    · omega
    · split at h <;> omega
  · intro h
    refine ⟨(true,false,true), ?_, rfl⟩
    rw [silence, budget]
    exact h

theorem unanimous (i : Door) (n : Nat) :
    (∃ p, possible i n p ∧ agree p = true) ↔ n ≤ 12 - 3*i.val := by
  constructor
  · rintro ⟨p,h,eq⟩
    rw [silence, budget, if_pos eq] at h
    exact h
  · intro h
    refine ⟨(true,true,true), ?_, rfl⟩
    rw [silence, budget]
    exact h

/-- A nonempty interval for two doors, and an empty one for the third. -/
theorem when (i : Door) (n : Nat) :
    certifies i n ↔ 8 - i.val < n ∧ n ≤ 12 - 3*i.val := by
  constructor
  · rintro ⟨⟨p,h⟩, all⟩
    refine ⟨Nat.lt_of_not_ge ?_, (unanimous i n).mp ⟨p,h,all p h⟩⟩
    intro small
    obtain ⟨q,can,no⟩ := (mixed i n).mpr small
    simp [all q can] at no
  · rintro ⟨lo, hi⟩
    obtain ⟨p,h,_⟩ := (unanimous i n).mpr hi
    refine ⟨⟨p,h⟩, fun q can => ?_⟩
    cases e : agree q with
    | true => rfl
    | false => exact (Nat.not_le.mpr lo ((mixed i n).mp ⟨q,can,e⟩)).elim

example : ¬ certifies 0 8 ∧ certifies 0 9 := by rw [when, when]; decide
example : certifies 1 8 ∧ certifies 1 9 := by rw [when, when]; decide
example (n : Nat) : ¬ certifies 2 n := by
  rw [when]
  exact fun h => Nat.not_le.mpr h.1 h.2

end Swirl.Bell
