import Swirl.Quiet

namespace Swirl.Quiet
open Occasion Late

/- Could two perfectly live operands cancel each other, leaving Dido
   a quiet slip? Compare their possible gaps without synchronizing them.
   Neither the gaps nor the indices are read by the installation. -/

def profile (s : Slip) : Slip :=
  (max s.1 s.2 - min s.1 s.2, min s.1 s.2)

def grow (p : Slip) : Slip := (p.2, p.1+p.2)

def gaps (p : Slip) : Nat → Slip
  | 0 => p
  | n+1 => grow (gaps p n)

theorem profile_move {s t : Slip} (h : move s = some t) :
    profile t = grow (profile s) := by
  rcases s with ⟨a,b⟩
  simp [move] at h
  split at h
  · simp at h
    subst t
    simp [profile, grow]
    omega
  · split at h
    · simp at h
      subst t
      simp [profile, grow]
      omega
    · contradiction

theorem gaps_next (p : Slip) (n : Nat) :
    gaps (grow p) n = gaps p (n+1) := by
  induction n with
  | zero => rfl
  | succ n ih => exact congrArg grow ih

theorem profile_advance {n : Nat} {s t : Slip} (h : advance n s = some t) :
    profile t = gaps (profile s) n := by
  induction n generalizing s with
  | zero => simp [advance] at h; subst t; rfl
  | succ n ih =>
    cases hm : move s with
    | none => simp [advance, hm] at h
    | some u =>
      simp [advance, hm] at h
      rw [ih h, profile_move hm, gaps_next]

def below (p q : Slip) : Prop := p.1 < q.1 ∧ p.2 < q.2

theorem gaps_below {p q : Slip} (h : below p q) (n : Nat) :
    below (gaps p n) (gaps q n) := by
  induction n with
  | zero => exact h
  | succ n ih =>
    simp only [below, gaps, grow] at *
    omega

theorem disjoint {p q : Slip} (h : below p q) (k : below q (grow p)) (i j : Nat) :
    (gaps p i).1 ≠ (gaps q j).1 := by
  have between (n : Nat) : (gaps p n).1 < (gaps q n).1 ∧
      (gaps q n).1 < (gaps p (n+1)).1 := by
    rw [← gaps_next]
    exact ⟨(gaps_below h n).1, (gaps_below k n).1⟩
  have rising {m n : Nat} (hm : m ≤ n) : (gaps p m).1 ≤ (gaps p n).1 := by
    induction hm with
    | refl => exact Nat.le_refl _
    | @step r _ ih =>
      have h := between r
      exact Nat.le_trans ih (Nat.le_of_lt (Nat.lt_trans h.1 h.2))
  by_cases hij : i ≤ j
  · exact Nat.ne_of_lt (Nat.lt_of_le_of_lt (rising hij) (between j).1)
  · exact Nat.ne_of_gt (Nat.lt_of_lt_of_le (between j).2 (rising (by omega)))

theorem fitted (l r : Opening) :
    ∃ a b, arm l 5 1 = some a ∧ arm r 11 0 = some b ∧ Live a ∧ Live b ∧
      below (profile b) (profile a) ∧ below (profile a) (grow (profile b)) := by
  cases l <;> cases r <;> exact ⟨_, _, rfl, rfl, by unfold Live below; decide⟩

theorem independent (l r : Opening) (i j : Nat) :
    ∃ a b x y, arm l 5 1 = some a ∧ arm r 11 0 = some b ∧
      advance i a = some x ∧ advance j b = some y ∧ Live (join x y) := by
  obtain ⟨a,b,ha,hb,la,lb,h,k⟩ := fitted l r
  obtain ⟨x,hx,lx⟩ := advance_live i la
  obtain ⟨y,hy,ly⟩ := advance_live j lb
  refine ⟨a,b,x,y,ha,hb,hx,hy,?_⟩
  have ne := disjoint h k j i
  rw [← profile_advance hx, ← profile_advance hy] at ne
  simp only [profile, Live, join] at ne lx ly ⊢
  omega

/-- The indices specify any finite choices of solo moves on three
    separate roads. They make no promise that someone will act. -/
theorem available (l r : Opening) (i j k : Nat) :
    ∃ a b x y s t u, arm l 5 1 = some a ∧ arm r 11 0 = some b ∧
      advance i a = some x ∧ advance j b = some y ∧
      advance k (join x y) = some s ∧ move s = some t ∧ move t = some u := by
  obtain ⟨a,b,x,y,ha,hb,hx,hy,h⟩ := independent l r i j
  obtain ⟨s,hs,ls⟩ := advance_live k h
  obtain ⟨_,t,ht⟩ := (live_iff_positive_movable s).mp ls
  obtain ⟨_,u,hu⟩ := (live_iff_positive_movable t).mp (live_move ls ht)
  exact ⟨a,b,x,y,s,t,u,ha,hb,hx,hy,hs,ht,hu⟩

end Swirl.Quiet
