import Swirl.Return

namespace Swirl.Passage

open Meeting

/-- Gate remains open two Fibonacci steps later. -/
theorem gate_step (e y : Nat) (hy : y < e) (he : e < y+y)
    (h : thirteenGate e y = true) :
    y+e < e+e+y ∧ e+e+y < (e+y)+(e+y) ∧
      thirteenGate (e+e+y) (e+y) = true := by
  have hg := (thirteen_gate_iff e y hy he).mp h
  refine ⟨by omega, by omega, ?_⟩
  exact (thirteen_gate_iff _ _ (by omega) (by omega)).mpr (by omega)

/-- The first cut release calls y and then e, arriving left-heavy. -/
theorem first_route (e y : Nat) (hy : y < e) (he : e < y+y)
    (h : thirteenGate e y = true) :
    (e-y)+(y+y-e) = y ∧
    move (e-y,y+y-e) = some (e-y,y) ∧
    move (e-y,y) = some (e,y) := by
  simp [thirteenGate] at h
  have hs : e-y+(y+y-e) = y := by omega
  have hlt : ¬ e-y < y+y-e := by omega
  have hxy : e-y < y := by omega
  simp [move, hs, hlt, h.2, hxy] <;> omega

/-- Second release returns in one move, right-heavy. -/
theorem second_route (e y : Nat) (hy : y < e) (he : e < y+y) :
    y+(e-y) = e ∧ move (y,e-y) = some (y,e) := by
  have h : e-y < y := by omega
  have hn : ¬ y < e-y := by omega
  simp [move, h, hn] <;> omega

/-- The third release visits the intervening word before the next table.
    A caller passing a missing table follows this same two-move route. -/
theorem loose_right (e y : Nat) (hy : y < e) (he : e < y+y) :
    e < y+e ∧ y+e < e+e+y ∧
    move (y,e) = some (y+e,e) ∧
    move (y+e,e) = some (y+e,e+e+y) := by
  have hp : 0 < y := by omega
  have hlt : ¬ y+e < e := by omega
  have hgt : e < y+e := by omega
  simp [move, hy, hlt, hgt] <;> omega

theorem loose_left (e y : Nat) (hy : y < e) (he : e < y+y) :
    move (e,y) = some (e,e+y) ∧
    move (e,e+y) = some (e+e+y,e+y) := by
  have hn : ¬ e < y := by omega
  have hgt : e < e+y := by omega
  simp [move, hn, hy, hgt] <;> omega

/-- The word recurrence after a positive move adds the retained larger
    entry to the new word. Interval bounds advance under the same rule. -/
def advance (n : Nat) (a b : Nat) : Nat :=
  match n with
  | 0 => a
  | n+1 => advance n b (a+b)

theorem advance_between (n a b lo hi next : Nat)
    (ha : lo < a ∧ a < hi) (hb : hi < b ∧ b < next)
    (hr : next = lo+hi) :
    advance n lo hi < advance n a b ∧
      advance n a b < advance n hi next := by
  induction n generalizing a b lo hi next with
  | zero => exact ha
  | succ n ih =>
    simp only [advance]
    rw [← hr]
    apply ih
    · exact hb
    · omega
    · omega

/-- After equal orientations meet, the departing slip is (3e,e+2y)
    or its reflection. Its first two words lie in consecutive open
    Fibonacci intervals; the recurrence preserves the strict bounds. -/
theorem spent_bounds (e y n : Nat) (hy : y < e) (he : e < y+y) :
    advance n (3*e+2*y) (5*e+3*y) <
      advance n (4*e+2*y) (7*e+2*y) ∧
    advance n (4*e+2*y) (7*e+2*y) <
      advance n (5*e+3*y) (8*e+5*y) := by
  apply advance_between <;> omega

theorem spent_first_moves (e y : Nat) (hy : y < e) (he : e < y+y) :
    move (3*e,e+2*y) = some (3*e,4*e+2*y) ∧
    move (3*e,4*e+2*y) = some (7*e+2*y,4*e+2*y) := by
  have h : ¬ 3*e < e+2*y := by omega
  have h' : e+2*y < 3*e := by omega
  have h'' : 3*e < 4*e+2*y := by omega
  simp [move, h, h', h''] <;> omega

/-- Word zero is the next actual call. A quiet slip gives no word. -/
def nthWord : Nat → Slip → Option Nat
  | 0, s => (move s).map fun _ => s.1+s.2
  | n+1, s => (move s).bind (nthWord n)

/-- Both orientations of a live pair follow the same word recurrence. -/
theorem nthWord_advance (n a b : Nat) (ha : 0 < a) (hab : a < b) :
    nthWord n (a,b) = some (advance n (a+b) (a+b+b)) ∧
    nthWord n (b,a) = some (advance n (a+b) (a+b+b)) := by
  induction n generalizing a b with
  | zero =>
    have hn : ¬ b < a := by omega
    simp [nthWord, move, advance, hab, hn, Nat.add_comm]
  | succ n ih =>
    have hn : ¬ b < a := by omega
    have hb : 0 < b := by omega
    have hnext : b < a+b := by omega
    have h := ih b (a+b) hb hnext
    simp only [nthWord, move, hab, hn, if_true,
      if_false, Option.bind_some, advance]
    have h₁ : b+(a+b) = a+b+b := by omega
    have h₂ : (a+b+b)+(a+b) = a+b+(a+b+b) := by omega
    rw [h₁,h₂] at h
    rw [show b+a = a+b by omega]
    exact ⟨h.2,h.1⟩

theorem spent_nthWord (e y n : Nat) (hy : y < e) (he : e < y+y) :
    nthWord n (3*e,e+2*y) = some (advance n (4*e+2*y) (7*e+2*y)) ∧
    nthWord n (e+2*y,3*e) = some (advance n (4*e+2*y) (7*e+2*y)) := by
  have h := nthWord_advance n (e+2*y) (3*e) (by omega) (by omega)
  have h₁ : e+2*y+3*e = 4*e+2*y := by omega
  have h₂ : 4*e+2*y+3*e = 7*e+2*y := by omega
  rw [h₁,h₂] at h
  exact ⟨h.2,h.1⟩

/-- Every actual call of either spent orientation lies strictly between
    the same consecutive Fibonacci bounds. -/
theorem spent_actual_bounds (e y n : Nat) (hy : y < e) (he : e < y+y) :
    ∃ w : Nat, nthWord n (3*e,e+2*y) = some w ∧
      nthWord n (e+2*y,3*e) = some w ∧
      advance n (3*e+2*y) (5*e+3*y) < w ∧
      w < advance n (5*e+3*y) (8*e+5*y) := by
  exact ⟨_, (spent_nthWord e y n hy he).1, (spent_nthWord e y n hy he).2,
    spent_bounds e y n hy he⟩

end Swirl.Passage
