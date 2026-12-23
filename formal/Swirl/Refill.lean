import Swirl.Slip

namespace Swirl.Refill

/- Prediction. Immediate refill may once yield an increasing pair,
   but cannot do so twice. Waiting until the third presented move of
   the caught visitor suffices for any valid original postmoves. -/

def first (x y l r : Nat) : Nat := x+y+l+r
def target (x y : Nat) : Nat := 2*y-x
def next (x y : Nat) : Nat := 3*y-x
def later (x y : Nat) : Nat := 5*y-2*x
def third (x y : Nat) : Nat := 8*y-3*x

/-- The high mark of the joined original papers strictly exceeds the
    larger old mark. Aligned high columns attain the upper bound. -/
theorem joined_high {s t : Slip} {x y l r : Nat}
    (hl : 0 < l ∧ l < x) (hr : 0 < r ∧ r < y) (_hxy : x < y)
    (hs : s = (x,l) ∨ s = (l,x)) (ht : t = (y,r) ∨ t = (r,y)) :
    y < max (join s t).1 (join s t).2 ∧
    max (join s t).1 (join s t).2 ≤ x+y ∧
    (join s t).1 + (join s t).2 = first x y l r := by
  rcases hs with rfl|rfl <;> rcases ht with rfl|rfl <;>
    simp [join,first] <;> omega

/-- At most three presentations suffice for the retained minimum to
    exceed the resident's smaller entry. The first never qualifies. -/
theorem retained_bound {x y M : Nat} (hxy : x < y)
    (hM : y < M ∧ M ≤ x+y) :
    y < M ∧ M < next x y := by
  unfold next
  omega

theorem visitor_calls {x y : Nat} (hx : 0 < x) (hxy : x < y) :
    move (target x y,y) = some (target x y,next x y) ∧
    move (target x y,next x y) = some (later x y,next x y) ∧
    move (later x y,next x y) = some (later x y,third x y) ∧
    target x y+y = next x y ∧
    target x y+next x y = later x y ∧
    later x y+next x y = third x y := by
  simp [move,target,next,later,third,
    show ¬ 2*y-x < y by omega,show y < 2*y-x by omega,
    show 2*y-x < 3*y-x by omega,
    show ¬ 5*y-2*x < 3*y-x by omega,
    show 3*y-x < 5*y-2*x by omega] <;> omega

/-- If the first immediate refill is increasing, the next immediate
    refill is decreasing. The strict inequality holds even without
    assuming the first increase. -/
theorem immediate_refill {x y l r M : Nat} (hxy : x < y)
    (_hl : x < 2*l) (hr : y < 2*r) (hM : y < M) :
    3*next x y-first x y l r <
      first x y l r + next x y + M + target x y := by
  unfold first next target
  omega

/-- Exact deficit of the second immediate refill, with no truncation
    because the first pair was increasing. -/
theorem refill_gap {x y l r M : Nat} (hxy : x < y)
    (hl : x < 2*l) (hr : y < 2*r) (hM : y < M)
    (inc : first x y l r < next x y) :
    (first x y l r + next x y + M + target x y) -
      (3*next x y-first x y l r) = 3*x+2*l+2*r+M-2*y ∧
    4*x+3 ≤ 3*x+2*l+2*r+M-2*y := by
  unfold first next target at *
  omega

/-- Two extra moves in the unguarded continuation always suffice. -/
theorem two_extra {x y l r : Nat} (hxy : x < y)
    (hl : l < x) (hr : r < y) :
    first x y l r < third x y := by
  unfold first third
  omega

/-- Valid postmove examples: one extra call may still be too small. -/
theorem one_extra_can_fail :
    move (1,12) = some (13,12) ∧ move (1,13) = some (14,13) ∧
    later 13 14 < first 13 14 12 13 ∧
    first 13 14 12 13 < third 13 14 := by decide

theorem first_can_increase :
    move (5,8) = some (13,8) ∧ move (13,21) = some (34,21) ∧
    first 13 34 8 21 < next 13 34 := by decide

end Swirl.Refill
