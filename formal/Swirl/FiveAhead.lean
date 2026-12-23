import Swirl.Offer

namespace Swirl.FiveAhead
open Occasion Late

/- A fresh reader armed with the entire future stream of remainders
   still has no way to date its attachment. -/

def alike (x y : Slip) : Prop :=
  (x.1 < x.2 ↔ y.1 < y.2) ∧ x.1 % 6 = y.1 % 6 ∧ x.2 % 6 = y.2 % 6

theorem next_word {x y : Slip} (r : alike x y) :
    word x % 6 = word y % 6 ∧ word x % 2 = word y % 2 ∧ word x % 3 = word y % 3 := by
  unfold alike at r
  unfold word
  omega

theorem preserved {x y a b : Slip} (h : alike x y)
    (lx : Live x) (ly : Live y) (hx : move x = some a) (hy : move y = some b) :
    alike a b := by
  unfold Live at lx ly
  unfold alike at h ⊢
  by_cases le : x.1 < x.2
  · simp [move, le, h.1.mp le] at hx hy
    subst a b
    simp only
    omega
  · have hx' : x.2 < x.1 := by omega
    have hy' : y.2 < y.1 := by omega
    simp [move, le, hx', hy', Nat.not_lt.mpr (Nat.le_of_lt hy')] at hx hy
    subst a b
    simp only
    omega

theorem forever {x y : Slip} (h : alike x y) (lx : Live x) (ly : Live y) (n : Nat) :
    ∃ a b, advance n x = some a ∧ advance n y = some b ∧ Live a ∧ Live b ∧ alike a b := by
  induction n generalizing x y with
  | zero => exact ⟨x,y,rfl,rfl,lx,ly,h⟩
  | succ n ih =>
    obtain ⟨_,a,ha⟩ := (live_iff_positive_movable x).mp lx
    obtain ⟨_,b,hb⟩ := (live_iff_positive_movable y).mp ly
    obtain ⟨s,t,hs,ht,p⟩ :=
      ih (preserved h lx ly ha hb) (live_move lx ha) (live_move ly hb)
    exact ⟨s,t,by simp [advance,ha,hs],by simp [advance,hb,ht],p⟩

theorem displaced :
    advance 5 Opening.a.slip = some (53,86) ∧ alike (53,86) Opening.br.slip ∧
    Opening.a.data ≠ Opening.br.data := by
  unfold alike
  decide

theorem two_deliveries :
    alike (433,696) (103,162) ∧
    word (433,696) = 1129 ∧ word (103,162) = 265 := by
  unfold alike
  decide

end Swirl.FiveAhead
