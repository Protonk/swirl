import Swirl.Interleave

namespace Swirl.RoadGap
open Occasion Quiet Late

/- Prediction: profiles evolve linearly, so an added equal operand
   adds (0,c) to the profile. Its later contribution is c times the
   Fibonacci pair. All admission ages n≥4 leave the gap in the same
   strict band for each total age d, independently of admission age
   and orientation, for c≤11. -/

def fib (n : Nat) : Nat := (gaps (0,1) n).1

def g (d : Nat) : Nat := (gaps (20,33) d).1

def family (o : Opening) : Nat := if o.data = 33 then 0 else 1

def scale (c : Nat) (p : Slip) : Slip := (c*p.1,c*p.2)

theorem gaps_add (p q : Slip) (n : Nat) :
    gaps (join p q) n = join (gaps p n) (gaps q n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [gaps, ih, gaps, gaps]
    simp [grow, join]
    omega

theorem gaps_scale (c : Nat) (p : Slip) (n : Nat) :
    gaps (scale c p) n = scale c (gaps p n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [gaps, ih, gaps]
    simp [grow, scale, Nat.mul_add]

theorem gaps_comp (p : Slip) (n m : Nat) :
    gaps (gaps p n) m = gaps p (n+m) := by
  induction m with
  | zero => simp [gaps]
  | succ m ih => simp [gaps, ih]

theorem advance_comp (s : Slip) (n m : Nat) :
    (advance n s).bind (advance m) = advance (n+m) s := by
  induction n generalizing s with
  | zero => simp [advance]
  | succ n ih =>
    rw [Nat.succ_add]
    simp [advance, Option.bind_assoc, ih]

theorem profile_quiet (s : Slip) (c : Nat) :
    profile (join s (c,c)) = join (profile s) (0,c) := by
  rcases s with ⟨a,b⟩
  simp [profile, join]
  omega

theorem four_profile (o : Opening) {s : Slip}
    (h : advance 4 o.slip = some s) :
    profile s = join (20,33) (scale (family o) (1,1)) := by
  cases o <;> simp [advance, Opening.slip, move] at h <;> subst s <;> decide

theorem profile_formula (o : Opening) {r m c : Nat} {s t : Slip}
    (hs : advance (4+r) o.slip = some s)
    (ht : advance m (join s (c,c)) = some t) :
    profile t = join (gaps (20,33) (r+m))
      (join (scale (family o) (gaps (1,1) (r+m)))
        (scale c (gaps (0,1) m))) := by
  rw [← advance_comp] at hs
  cases h₄ : advance 4 o.slip with
  | none => simp [h₄] at hs
  | some u =>
    simp [h₄] at hs
    rw [profile_advance ht, profile_quiet, profile_advance hs, four_profile o h₄]
    rw [gaps_add, gaps_comp, gaps_add, gaps_scale]
    have h : (0,c) = scale c (0,1) := by simp [scale]
    rw [h, gaps_scale]
    simp [join]
    omega

theorem gap_formula (o : Opening) {n m c : Nat} {s t : Slip}
    (hn : 4 ≤ n) (hs : advance n o.slip = some s)
    (ht : advance m (join s (c,c)) = some t) :
    (profile t).1 = g (n+m-4) + family o * fib (n+m-4+1) + c*fib m := by
  obtain ⟨r,hr⟩ : ∃ r, n = 4+r := ⟨n-4, by omega⟩
  subst n
  rw [profile_formula o hs ht]
  have h : 4+r+m-4 = r+m := by omega
  rw [h]
  simp [g, fib, join, scale, ← gaps_next, grow]
  omega

theorem fib_rising (n : Nat) : fib n ≤ fib (n+1) := by
  have h : (gaps (0,1) n).1 ≤ (gaps (0,1) n).2 := by
    induction n with
    | zero => decide
    | succ n ih =>
      simp [gaps, grow]
  exact h

theorem fib_monotone {m d : Nat} (h : m ≤ d) : fib m ≤ fib d := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step d _ ih => exact Nat.le_trans ih (fib_rising d)

theorem g_rising (d : Nat) : g d < g (d+1) := by
  have h : below (20,33) (grow (20,33)) := by simp [below, grow]
  have hd := gaps_below h d
  rw [gaps_next] at hd
  exact hd.1

theorem g_monotone {m d : Nat} (h : m ≤ d) : g m ≤ g d := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step d _ ih => exact Nat.le_trans ih (Nat.le_of_lt (g_rising d))

theorem band_upper (d : Nat) :
    g d + fib (d+1) + 11*fib d < g (d+1) := by
  have h : below (21,45) (grow (20,33)) := by simp [below, grow]
  have hd := (gaps_below h d).1
  rw [gaps_next] at hd
  have he : (21,45) = join (20,33) (join (grow (0,1)) (scale 11 (0,1))) := rfl
  rw [he, gaps_add, gaps_add, gaps_scale, gaps_next] at hd
  simp [g, fib, join, scale] at *
  omega

theorem family_le (o : Opening) : family o ≤ 1 := by
  cases o <;> decide

theorem gap_band (o : Opening) {n m c : Nat} {s t : Slip}
    (hn : 4 ≤ n) (hc : c ≤ 11) (hs : advance n o.slip = some s)
    (ht : advance m (join s (c,c)) = some t) :
    g (n+m-4) ≤ (profile t).1 ∧ (profile t).1 < g (n+m-4+1) := by
  rw [gap_formula o hn hs ht]
  constructor
  · omega
  · have hm : m ≤ n+m-4 := by omega
    have h₁ := Nat.mul_le_mul_right (fib (n+m-4+1)) (family_le o)
    have h₂ := Nat.mul_le_mul_right (fib m) hc
    have h₃ := Nat.mul_le_mul_left 11 (fib_monotone hm)
    have hu := band_upper (n+m-4)
    simp at h₁
    omega

/-- Different total ages lie in strictly disjoint gap bands, even
    with independent admission and post-contact move counts. -/
theorem different_ages (left right : Opening) {n m p q : Nat} {s t u v : Slip}
    (hn : 4 ≤ n) (hp : 4 ≤ p)
    (hs : advance n left.slip = some s) (ht : advance m (join s (5,5)) = some t)
    (hu : advance p right.slip = some u) (hv : advance q (join u (11,11)) = some v)
    (hne : n+m-4 ≠ p+q-4) :
    (profile t).1 ≠ (profile v).1 := by
  obtain ⟨h₁,h₂⟩ := gap_band left hn (by decide) hs ht
  obtain ⟨h₃,h₄⟩ := gap_band right hp (by decide) hu hv
  by_cases h : n+m-4 < p+q-4
  · have h' := g_monotone (show n+m-4+1 ≤ p+q-4 by omega)
    omega
  · have h' := g_monotone (show p+q-4+1 ≤ n+m-4 by omega)
    omega

theorem fib_next (n : Nat) :
    fib (n+2) = fib (n+1) + fib n := by
  unfold fib
  simp [gaps, grow]
  omega

theorem fib_positive {n : Nat} (hn : 1 ≤ n) : 0 < fib n := by
  have h := fib_monotone hn
  have h₁ : fib 1 = 1 := rfl
  omega

theorem fib_late (m d : Nat) (h : m+7 ≤ d) : 11*fib m < fib d := by
  have h₁ := fib_next m
  have h₂ := fib_next (m+1)
  have h₃ := fib_next (m+2)
  have h₄ := fib_next (m+3)
  have h₅ := fib_next (m+4)
  have h₆ := fib_next (m+5)
  have hr := fib_rising m
  have hp := fib_positive (show 1 ≤ m+1 by omega)
  have hm := fib_monotone h
  simp only [Nat.add_assoc, Nat.reduceAdd] at h₁ h₂ h₃ h₄ h₅ h₆
  omega

theorem fib_scaled_ne {m q : Nat} (hm : 1 ≤ m) :
    5*fib m ≠ 11*fib q := by
  have hmp := fib_positive hm
  rcases q with _ | q
  · have h : fib 0 = 0 := rfl
    omega
  rcases q with _ | q
  · change 5*fib m ≠ 11*fib 1
    have h₁ : fib 1 = 1 := rfl
    by_cases h : m ≤ 3
    · have h' := fib_monotone h
      have h₃ : fib 3 = 2 := rfl
      omega
    · have h' := fib_monotone (show 4 ≤ m by omega)
      have h₄ : fib 4 = 3 := rfl
      omega
  change 5*fib m ≠ 11*fib (q+2)
  have ha := fib_next q
  have hb := fib_next (q+1)
  have hc := fib_next (q+2)
  have hr := fib_rising q
  have hr' := fib_rising (q+1)
  have hp := fib_positive (show 1 ≤ q+2 by omega)
  simp only [Nat.add_assoc, Nat.reduceAdd] at ha hb hc hr hr'
  by_cases h : m ≤ q+3
  · have h' := fib_monotone h
    omega
  · have h' := fib_monotone (show q+4 ≤ m by omega)
    omega

theorem disjoint_offers (left right : Opening) {n m p q : Nat} {s t u v : Slip}
    (hn : n = 4 ∨ 11 ≤ n) (hp : p = 4 ∨ 11 ≤ p) (hm : 1 ≤ m)
    (hs : advance n left.slip = some s) (ht : advance m (join s (5,5)) = some t)
    (hu : advance p right.slip = some u) (hv : advance q (join u (11,11)) = some v) :
    (profile t).1 ≠ (profile v).1 := by
  have hn' : 4 ≤ n := by omega
  have hp' : 4 ≤ p := by omega
  by_cases hne : n+m-4 = p+q-4
  · have hf := gap_formula left hn' hs ht
    have hg := gap_formula right hp' hu hv
    rw [← hne] at hg
    let d := n+m-4
    change (profile t).1 = g d + family left * fib (d+1) + 5*fib m at hf
    change (profile v).1 = g d + family right * fib (d+1) + 11*fib q at hg
    have hd : 1 ≤ d := by dsimp [d]; omega
    have hfd := fib_positive hd
    have hstep := fib_rising d
    have hmax : fib (d+1) ≤ 2*fib d := by
      obtain ⟨k,hk⟩ : ∃ k, d = k+1 := ⟨d-1,by omega⟩
      rw [hk]
      have hrec := fib_next k
      have hr := fib_rising k
      simp only [Nat.add_assoc, Nat.reduceAdd]
      omega
    have hscaled := fib_scaled_ne (q := q) hm
    have hml : n = 4 ∨ 5*fib m < fib d := by
      rcases hn with h | h
      · exact Or.inl h
      · have h' := fib_late m d (by dsimp [d]; omega)
        exact Or.inr (by omega)
    have hql : p = 4 ∨ 11*fib q < fib d := by
      rcases hp with h | h
      · exact Or.inl h
      · exact Or.inr (fib_late q d (by dsimp [d]; omega))
    have hearly : n = 4 → m = d := by dsimp [d]; omega
    have hearly' : p = 4 → q = d := by dsimp [d]; omega
    have hleft : 5*fib m = 5*fib d ∨ 5*fib m < fib d := by
      rcases hml with h | h
      · exact Or.inl (by rw [hearly h])
      · exact Or.inr h
    have hright : 11*fib q = 11*fib d ∨ 11*fib q < fib d := by
      rcases hql with h | h
      · exact Or.inl (by rw [hearly' h])
      · exact Or.inr h
    have hl : family left = 0 ∨ family left = 1 := by
      cases left <;> decide
    have hr : family right = 0 ∨ family right = 1 := by
      cases right <;> decide
    rcases hl with h | h <;> rcases hr with h' | h' <;>
      rw [h] at hf <;> rw [h'] at hg <;> simp only [Nat.zero_mul, Nat.one_mul, Nat.add_zero] at hf hg <;>
      rcases hleft with hl | hl <;> rcases hright with hr | hr <;> omega
  · exact different_ages left right hn' hp' hs ht hu hv hne

end Swirl.RoadGap
