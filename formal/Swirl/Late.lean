import Swirl.Occasion

namespace Swirl.Late

open Occasion

/- Prediction before checking: ordinary moves preserve the property
   that both columns are even, in both directions. Two consecutive
   spoken sums expose that property. The fixed installation should
   encode the original third call in the parity vector of its handoff,
   independently of the original orientation. -/

def bothEven (s : Slip) : Prop := s.1 % 2 = 0 ∧ s.2 % 2 = 0

theorem move_even_iff {s t : Slip} (h : move s = some t) :
    bothEven t ↔ bothEven s := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [move, hab] at h
    subst t
    simp [bothEven]
    omega
  · by_cases hba : b < a
    · simp [move, hab, hba] at h
      subst t
      simp [bothEven]
      omega
    · simp [move, hab, hba] at h

theorem two_calls {s t : Slip} (h : move s = some t) :
    (word s % 2 = 0 ∧ word t % 2 = 0) ↔ bothEven s := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [move, hab] at h
    subst t
    simp [word, bothEven]
    omega
  · by_cases hba : b < a
    · simp [move, hab, hba] at h
      subst t
      simp [word, bothEven]
      omega
    · simp [move, hab, hba] at h

def advance : Nat → Slip → Option Slip
  | 0, s => some s
  | n+1, s => (move s).bind (advance n)

theorem advance_even_iff {n : Nat} {s t : Slip}
    (h : advance n s = some t) : bothEven t ↔ bothEven s := by
  induction n generalizing s with
  | zero => simp [advance] at h; subst t; rfl
  | succ n ih =>
    cases hm : move s with
    | none => simp [advance, hm] at h
    | some u =>
      simp [advance, hm] at h
      exact (ih h).trans (move_even_iff hm)

theorem live_move {s t : Slip} (hp : Live s) (hm : move s = some t) :
    Live t := by
  rcases s with ⟨a,b⟩
  have hp' := hp.1
  have hq := hp.2.1
  simp at hp' hq
  by_cases hab : a < b
  · simp [move, hab] at hm
    subst t
    simp [Live]
    omega
  · by_cases hba : b < a
    · simp [move, hab, hba] at hm
      subst t
      simp [Live]
      omega
    · simp [move, hab, hba] at hm

theorem advance_live (n : Nat) {s : Slip} (h : Live s) :
    ∃ t, advance n s = some t ∧ Live t := by
  induction n generalizing s with
  | zero => exact ⟨s,rfl,h⟩
  | succ n ih =>
    obtain ⟨_,u,hu⟩ := (live_iff_positive_movable s).mp h
    obtain ⟨t,ht,hl⟩ := ih (live_move h hu)
    exact ⟨t,by simp [advance,hu,ht],hl⟩

/-- Four ordinary moves, spend a held slip, then two ordinary moves. -/
def handoff (s : Slip) : Option Slip := do
  let t ← advance 4 s
  advance 2 (join t (1,5))

def expected : Opening → Slip
  | .a => (146,92)
  | .ar => (92,150)
  | .b => (151,95)
  | .br => (95,155)

theorem handoff_exact (o : Opening) :
    handoff o.slip = some (expected o) := by
  cases o <;> decide

theorem handoff_live (o : Opening) : Live (expected o) := by
  cases o <;> simp [expected, Live]

theorem third_call (o : Opening) :
    (advance 2 o.slip).map word = some o.data := by
  cases o <;> decide

def delivery (left right : Opening) : Slip := join (expected left) (expected right)

theorem delivery_live (left right : Opening) : Live (delivery left right) := by
  cases left <;> cases right <;> simp [delivery, expected, join, Live]

theorem delivery_even (left right : Opening) :
    bothEven (delivery left right) ↔ left.data = right.data := by
  cases left <;> cases right <;> simp [delivery, expected, join, bothEven, Opening.data]

/-- The observer need not know n. Every later pair of genuine calls
    gives the same verdict, regardless of how many moves intervened. -/
theorem late_agreement (left right : Opening) {n : Nat} {s t : Slip}
    (hs : advance n (delivery left right) = some s)
    (ht : move s = some t) :
    (word s % 2 = 0 ∧ word t % 2 = 0) ↔ left.data = right.data :=
  (two_calls ht).trans ((advance_even_iff hs).trans (delivery_even left right))

/-- Any finite delay still leaves a live slip that can make two calls. -/
theorem late_exists (left right : Opening) (n : Nat) :
    ∃ s t u, advance n (delivery left right) = some s ∧
      move s = some t ∧ move t = some u := by
  obtain ⟨s,hs,hl⟩ := advance_live n (delivery_live left right)
  obtain ⟨_,t,ht⟩ := (live_iff_positive_movable s).mp hl
  obtain ⟨_,u,hu⟩ := (live_iff_positive_movable t).mp (live_move hl ht)
  exact ⟨s,t,u,hs,ht,hu⟩

end Swirl.Late
