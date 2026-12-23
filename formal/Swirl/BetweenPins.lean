import Swirl.Slip

namespace Swirl.BetweenPins

/- Prediction. A positive operation increases the maximum. Between
   consecutive observed calls, skipped moves and joins can only make
   a subsequent minimum catch the previous maximum in two ways. -/

/-- Follow one actual descendant, recording missed ordinary moves and
    the sum of all positively supplied columns. No labels go to the reader. -/
inductive Run : Slip → Slip → Nat → Slip → Prop where
  | stop (s : Slip) : Run s s 0 (0,0)
  | walk {s t u : Slip} {n : Nat} {j : Slip} :
      move s = some t → Run t u n j → Run s u (n+1) j
  | meet {s d u : Slip} {n : Nat} {j : Slip} :
      Positive d → Run (join s d) u n j → Run s u n (join d j)

private theorem move_coords {s t : Slip} (m : move s = some t) :
    s.1 ≤ t.1 ∧ s.2 ≤ t.2 := by
  rcases s with ⟨a,b⟩
  simp only [move] at m
  split at m
  · simp at m
    subst t
    simp
  · split at m
    · simp at m
      subst t
      simp
    · contradiction

private theorem move_min {s t : Slip} (m : move s = some t) :
    min t.1 t.2 = max s.1 s.2 := by
  rcases s with ⟨a,b⟩
  simp only [move] at m
  split at m
  · rename_i h
    simp at m
    subst t
    simp [Nat.min_eq_right (show b ≤ a+b by omega),
      Nat.max_eq_right (Nat.le_of_lt h)]
  · split at m
    · rename_i h
      simp at m
      subst t
      simp [Nat.min_eq_left (show a ≤ a+b by omega),
        Nat.max_eq_left (Nat.le_of_lt h)]
    · contradiction

private theorem move_max {s t : Slip} (pos : Positive s)
    (m : move s = some t) : max s.1 s.2 < max t.1 t.2 := by
  rcases s with ⟨a,b⟩
  simp only [Positive] at pos
  simp only [move] at m
  split at m
  · rename_i h
    simp at m
    subst t
    simp [Nat.max_eq_right (Nat.le_of_lt h),
      Nat.max_eq_left (show b ≤ a+b by omega)]
    omega
  · split at m
    · rename_i h
      simp at m
      subst t
      simp [Nat.max_eq_left (Nat.le_of_lt h),
        Nat.max_eq_right (show a ≤ a+b by omega)]
      omega
    · contradiction

theorem coordinates {s t : Slip} {n : Nat} {j : Slip} (r : Run s t n j) :
    s.1 ≤ t.1 ∧ s.2 ≤ t.2 := by
  induction r with
  | stop => simp
  | walk m _ ih =>
    have le := move_coords m
    omega
  | meet _ _ ih =>
    simp [join] at ih
    omega

theorem joins_only {s t : Slip} {n : Nat} {j : Slip}
    (r : Run s t n j) (zero : n = 0) : t = join s j := by
  induction r with
  | stop => simp [join]
  | walk => omega
  | meet _ _ ih =>
    rw [ih zero]
    simp [join,Nat.add_assoc]

theorem join_totals {s t : Slip} {n : Nat} {j : Slip} (r : Run s t n j) :
    j = (0,0) ∨ Positive j := by
  induction r with
  | stop => exact Or.inl rfl
  | walk _ _ ih => exact ih
  | meet pos _ _ =>
    right
    simp [join,Positive] at *
    omega

theorem move_controls_min {s t : Slip} {n : Nat} {j : Slip}
    (r : Run s t n j) (positive : 0 < n) :
    max s.1 s.2 ≤ min t.1 t.2 := by
  induction r with
  | stop => omega
  | walk m rest _ =>
    have h := move_min m
    have le := coordinates rest
    omega
  | meet _ _ ih =>
    specialize ih positive
    simp [join] at ih
    omega

theorem max_unchanged {s t : Slip} {n : Nat} {j : Slip}
    (r : Run s t n j) (pos : Positive s)
    (same : max s.1 s.2 = max t.1 t.2) :
    n = 0 ∧ j = (0,0) ∧ t = s := by
  cases r with
  | stop => simp
  | walk m rest =>
    have lt := move_max pos m
    have le := coordinates rest
    omega
  | meet hp rest =>
    have le := coordinates rest
    simp [join,Positive] at le hp
    omega

/-- Catching the retained entry of the next actual operation at the
    previous maximum rules out every intervening operation on this line. -/
theorem caught_after {s t u : Slip} {n : Nat} {j : Slip}
    (r : Run s t n j) (pos : Positive s) (m : move t = some u)
    (caught : min u.1 u.2 = max s.1 s.2) :
    n = 0 ∧ j = (0,0) ∧ t = s := by
  apply max_unchanged r pos
  rw [← move_min m]
  exact caught.symm

theorem max_grows {s t : Slip} {n : Nat} {j : Slip}
    (r : Run s t n j) (pos : Positive s) (changed : 0 < n ∨ Positive j) :
    max s.1 s.2 < max t.1 t.2 := by
  have le := coordinates r
  by_cases eq : max s.1 s.2 = max t.1 t.2
  · obtain ⟨hn,hj,_⟩ := max_unchanged r pos eq
    simp [hn,hj,Positive] at changed
  · omega

theorem classify {a b : Nat} {s j : Slip} {n : Nat}
    (ha : 0 < a) (hab : a < b)
    (r : Run (a+b,b) s n j) (target : min s.1 s.2 = a+b) :
    (n = 0 ∧ ∃ p : Nat, 0 < p ∧ j = (p,a) ∧ s = (a+b+p,a+b)) ∨
    (n = 1 ∧ j = (0,0) ∧ s = (a+b,a+b+b)) := by
  cases r with
  | stop =>
    simp at target
    omega
  | @walk start mid out count totals m rest =>
    have hba : b < a+b := by omega
    simp [move,show ¬a+b < b by omega,hba] at m
    subst mid
    have le := coordinates rest
    simp at le
    have no : count = 0 := by
      by_cases hn : count = 0
      · exact hn
      · have hh := move_controls_min rest (by omega)
        simp at hh
        omega
    have eq := joins_only rest no
    rcases join_totals rest with hz | hp
    · rw [hz] at eq
      simp [join] at eq
      right
      exact ⟨by omega,hz,eq⟩
    · simp [Positive,join] at hp eq
      have e1 := congrArg Prod.fst eq
      have e2 := congrArg Prod.snd eq
      simp at e1 e2
      omega
  | @meet start incoming out count totals pos rest =>
    have no : n = 0 := by
      by_cases hn : n = 0
      · exact hn
      · have hh := move_controls_min rest (by omega)
        simp [join,Positive] at hh pos
        omega
    have eq := joins_only rest no
    have hp : Positive (join incoming totals) := by
      unfold Positive at pos ⊢
      simp [join]
      omega
    rcases incoming with ⟨p,q⟩
    rcases totals with ⟨i,j⟩
    rcases s with ⟨u,v⟩
    simp [join,Positive] at eq hp
    simp at target
    left
    refine ⟨no,p+i,by omega,?_,?_⟩
    · simp [join]
      omega
    · simp
      omega

/-- Both alternatives are available in the unguarded arithmetic. -/
theorem both_possible {a b p : Nat} (ha : 0 < a) (_hab : a < b) (hp : 0 < p) :
    Run (a+b,b) (a+b+p,a+b) 0 (p,a) ∧
    Run (a+b,b) (a+b,a+b+b) 1 (0,0) := by
  have first : Run (a+b,b) (join (a+b,b) (p,a)) 0 (join (p,a) (0,0)) :=
    .meet ⟨hp,ha⟩ (.stop _)
  constructor
  · simpa [join,Nat.add_comm,Nat.add_left_comm,Nat.add_assoc] using first
  · exact .walk (by simp [move,show ¬ a+b < b by omega,show b < a+b by omega])
      (.stop _)

end Swirl.BetweenPins
