import Std

namespace Swirl

abbrev Slip := Nat × Nat

def move (s : Slip) : Option Slip :=
  if s.1 < s.2 then some (s.1 + s.2, s.2)
  else if s.2 < s.1 then some (s.1, s.1 + s.2)
  else none

def join (s t : Slip) : Slip := (s.1 + t.1, s.2 + t.2)

def admissible (e y : Nat) : Bool := decide (y < e ∧ e < y+y)

def Positive (s : Slip) : Prop := 0 < s.1 ∧ 0 < s.2

def Live (s : Slip) : Prop := 0 < s.1 ∧ 0 < s.2 ∧ s.1 ≠ s.2

/-- A guest obtained by adding a positive smaller entry to the larger. -/
def GuestAt (e : Nat) (s : Slip) : Prop :=
  ∃ y : Nat, y < e ∧ e < y+y ∧ (s = (e,y) ∨ s = (y,e))

theorem admissible_iff (e y : Nat) :
    admissible e y = true ↔ 0 < e-y ∧ e-y < y ∧ y < e := by
  simp [admissible]
  omega

theorem guestAt_iff_admissible (e : Nat) (s : Slip) :
    GuestAt e s ↔
      ∃ y : Nat, admissible e y = true ∧ (s = (e,y) ∨ s = (y,e)) := by
  simp [GuestAt, admissible, and_assoc]

/-- The address test and the retained-entry test used by a saved seat. -/
theorem guestAt_iff_address_admissible (e : Nat) (s : Slip) :
    GuestAt e s ↔ max s.1 s.2 = e ∧ admissible e (min s.1 s.2) = true := by
  constructor
  · rintro ⟨y, hy, he, rfl | rfl⟩
    · simp [admissible, Nat.max_eq_left (Nat.le_of_lt hy),
        Nat.min_eq_right (Nat.le_of_lt hy), hy, he]
    · simp [admissible, Nat.max_eq_right (Nat.le_of_lt hy),
        Nat.min_eq_left (Nat.le_of_lt hy), hy, he]
  · rintro ⟨hm, ha⟩
    rcases s with ⟨a,b⟩
    by_cases hab : a ≤ b
    · have hb : b = e := by simpa [Nat.max_eq_right hab] using hm
      have hh : a < e ∧ e < a+a := by
        simpa [Nat.min_eq_left hab, admissible] using ha
      exact ⟨a, hh.1, hh.2, Or.inr (by simp [hb])⟩
    · have hba : b ≤ a := by omega
      have h' : a = e := by simpa [Nat.max_eq_left hba] using hm
      have hh : b < e ∧ e < b+b := by
        simpa [Nat.min_eq_right hba, admissible] using ha
      exact ⟨b, hh.1, hh.2, Or.inl (by simp [h'])⟩

/-- The address called on a proper positive move is the sum before it. -/
theorem positive_move_at {s t : Slip}
    (hl : 0 < s.1) (hr : 0 < s.2) (h : move s = some t) :
    GuestAt (s.1 + s.2) t := by
  rcases s with ⟨a,b⟩
  simp [move] at h
  split at h
  · rename_i hab
    simp only [Option.some.injEq] at h
    subst t
    refine ⟨b, ?_, ?_, Or.inl rfl⟩
    all_goals simp at * <;> omega
  · split at h
    · rename_i hba
      simp only [Option.some.injEq] at h
      subst t
      refine ⟨a, ?_, ?_, Or.inr rfl⟩
      all_goals simp at * <;> omega
    · contradiction

theorem guestAt_max {e : Nat} {t : Slip} (h : GuestAt e t) :
    max t.1 t.2 = e := by
  rcases h with ⟨y, hy, _, rfl | rfl⟩
  · simp [Nat.max_eq_left (Nat.le_of_lt hy)]
  · simp [Nat.max_eq_right (Nat.le_of_lt hy)]

theorem positive_move_guest {s t : Slip}
    (hl : 0 < s.1) (hr : 0 < s.2) (h : move s = some t) :
    GuestAt (max t.1 t.2) t := by
  have hm := positive_move_at hl hr h
  rw [guestAt_max hm]
  exact hm

/-- The two inequalities give exact oriented reconstructions. -/
theorem guestAt_iff_positive_move (e : Nat) (t : Slip) :
    GuestAt e t ↔
      ∃ s : Slip, Positive s ∧ s.1 + s.2 = e ∧ move s = some t := by
  constructor
  · rintro ⟨y, hy, he, rfl | rfl⟩
    · have hlt : e-y < y := by omega
      have hsum : e-y+y = e := by omega
      refine ⟨(e-y,y), ?_, hsum, ?_⟩
      · simp [Positive]
        omega
      · simp [move, hlt, hsum]
    · have hlt : e-y < y := by omega
      have hnlt : ¬ y < e-y := by omega
      have hsum : y+(e-y) = e := by omega
      refine ⟨(y,e-y), ?_, hsum, ?_⟩
      · simp [Positive]
        omega
      · simp [move, hnlt, hlt, hsum]
  · rintro ⟨s, ⟨hl, hr⟩, hs, hm⟩
    rw [← hs]
    exact positive_move_at hl hr hm

theorem guestAt_live {e : Nat} {s : Slip} (h : GuestAt e s) : Live s := by
  rcases h with ⟨y, hy, he, rfl | rfl⟩ <;> simp [Live] <;> omega

/-- A positive free slip can move exactly when its entries are unequal. -/
theorem live_iff_positive_movable (s : Slip) :
    Live s ↔ Positive s ∧ ∃ t : Slip, move s = some t := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [Live, Positive, move, hab, Nat.ne_of_lt hab]
  · by_cases hba : b < a
    · simp [Live, Positive, move, hab, hba, Ne.symm (Nat.ne_of_lt hba)]
    · have heq : a = b := by omega
      simp [Live, Positive, move, heq]

/-- A live free slip need not satisfy the admission inequality. -/
example : Live (5,1) ∧ ¬ GuestAt 5 (5,1) := by
  constructor
  · simp [Live]
  · rintro ⟨y, hy, he, h | h⟩ <;> simp_all <;> omega

/-- Equal positive entries may be kept on a free slip at rest. -/
example : Positive (4,4) ∧ move (4,4) = none := by simp [Positive, move]

end Swirl
