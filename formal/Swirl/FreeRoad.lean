import Swirl.RoadGap

namespace Swirl.FreeRoad
open Occasion Late Quiet RoadGap

/- Prediction: licensing supplies the two divisibility codes and
   allowed admission ages. RoadGap guarantees that the two independently
   advancing arms cannot balance at contact. Positive live delivery
   therefore permits any finite solo delay and the two actual calls. -/

def licensed (o : Opening) (n : Nat) (s : Slip) : Prop :=
  (n = 4 ∨ 11 ≤ n) ∧ Late.advance n o.slip = some s ∧
    ∀ c : Nat, c = 5 ∨ c = 11 →
      (Quiet.divisible 2 (join s (c,c)) ↔ o.data = 33) ∧
      (Quiet.divisible 3 (join s (c,c)) ↔ o.data = 34)

theorem opening_live (o : Opening) : Live o.slip := by
  cases o <;> simp [Opening.slip, Live]

theorem licensed_live {o : Opening} {n : Nat} {s : Slip}
    (h : licensed o n s) : Live s := by
  obtain ⟨t,ht,hl⟩ := advance_live n (opening_live o)
  rw [h.2.1] at ht
  cases ht
  exact hl

theorem quiet_live {s : Slip} (h : Live s) (c : Nat) :
    Live (join s (c,c)) := by
  unfold Live join at *
  omega

theorem code_join (left right : Opening) {x y : Slip}
    (hx₂ : divisible 2 x ↔ left.data = 33)
    (hx₃ : divisible 3 x ↔ left.data = 34)
    (hy₂ : divisible 2 y ↔ right.data = 33)
    (hy₃ : divisible 3 y ↔ right.data = 34) :
    (divisible 2 (join x y) ∨ divisible 3 (join x y)) ↔ left.data = right.data := by
  cases left <;> cases right <;> simp [Opening.data] at *
  all_goals first
    | exact Or.inl ((join_divisible hx₂).mpr hy₂)
    | exact Or.inr ((join_divisible hx₃).mpr hy₃)
    | simp [join_divisible hx₂, join_divisible_right hy₃, hy₂, hx₃]
    | simp [join_divisible_right hy₂, join_divisible hx₃, hx₂, hy₃]

/-- Both arms reach the common join without balance after arbitrary
    permitted finite delays. Any two consecutive completed calls
    after the specified additional delay return the licensed verdict. -/
theorem delivery (left right : Opening) {n p : Nat} {a b : Slip}
    (ha : licensed left n a) (hb : licensed right p b)
    (m q k : Nat) (hm : 1 ≤ m) :
    ∃ x y s t u,
      advance m (join a (5,5)) = some x ∧
      advance q (join b (11,11)) = some y ∧
      advance k (join x y) = some s ∧
      move s = some t ∧ move t = some u ∧
      (((word s % 2 = 0 ∧ word t % 2 = 0) ∨
        (word s % 3 = 0 ∧ word t % 3 = 0)) ↔ left.data = right.data) := by
  obtain ⟨x,hx,lx⟩ := advance_live m (quiet_live (licensed_live ha) 5)
  obtain ⟨y,hy,ly⟩ := advance_live q (quiet_live (licensed_live hb) 11)
  have hgap := disjoint_offers left right ha.1 hb.1 hm ha.2.1 hx hb.2.1 hy
  have lj : Live (join x y) := by
    simp only [profile, Live, join] at hgap lx ly ⊢
    omega
  obtain ⟨s,hs,ls⟩ := advance_live k lj
  obtain ⟨_,t,ht⟩ := (live_iff_positive_movable s).mp ls
  obtain ⟨_,u,hu⟩ := (live_iff_positive_movable t).mp (live_move ls ht)
  obtain ⟨ha₂,ha₃⟩ := ha.2.2 5 (Or.inl rfl)
  obtain ⟨hb₂,hb₃⟩ := hb.2.2 11 (Or.inr rfl)
  have hcode := code_join left right ((advance_divisible hx).trans ha₂)
    ((advance_divisible hx).trans ha₃)
    ((advance_divisible hy).trans hb₂)
    ((advance_divisible hy).trans hb₃)
  refine ⟨x,y,s,t,u,hx,hy,hs,ht,hu,?_⟩
  rw [two_words ht, two_words ht, advance_divisible hs, advance_divisible hs]
  exact hcode

end Swirl.FreeRoad
