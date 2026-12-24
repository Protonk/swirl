import Swirl.Room

/- Prediction. A visitor can carry the mirror. A single move should
   touch the two resident marks in either order, even if the right
   place has the smaller mark. No order is read between papers. -/
namespace Swirl.Knock
open Room Vacancy

/-- A contact with both displayed marks, on the same move. -/
def matchesPair (x y reflected kept : Int) : Bool :=
  decide ((x = reflected ∧ y = kept) ∨ (y = reflected ∧ x = kept))

/-- The worker retains the larger entry of its own input. Reflect the
    new word about that entry. Neither resident lends a second number. -/
def knocks (x y : Nat) (s : Slip) : Bool :=
  matchesPair x y (Grip.image (s.1+s.2 : Nat) (high s)) (high s)

def Hit (x y : Nat) (s t : Slip) : Prop :=
  move s = some t ∧ knocks x y s = true

/-- Either placement of the same two marks gives the same answer.
    Both alternatives refer to exactly the same input and successor. -/
theorem either_grip {x y : Nat} {s t : Slip} (ps : Positive s) :
    Hit x y s t ↔
      Grip.step (Grip.arm true x y) s = some (.spent,.receiver,t) ∨
      Grip.step (Grip.arm true y x) s = some (.spent,.receiver,t) := by
  rcases s with ⟨a,b⟩
  simp only [Positive] at ps
  by_cases lt : a < b
  · simp [Hit,knocks,high,matchesPair,Grip.arm,Grip.caught,Grip.fits,
      Grip.touches,Grip.image,Grip.beside,move,lt,Nat.max_eq_right (Nat.le_of_lt lt)]
    by_cases e : (a+b,b) = t
    · subst t; simp; omega
    · simp [e]
  · by_cases gt : b < a
    · simp [Hit,knocks,high,matchesPair,Grip.arm,Grip.caught,Grip.fits,
        Grip.touches,Grip.image,Grip.beside,move,lt,gt,Nat.max_eq_left (Nat.le_of_lt gt)]
      by_cases e : (a,a+b) = t
      · subst t; simp; omega
      · simp [e]
    · simp [Hit,move,lt,gt,Grip.arm,Grip.caught]

theorem exchange {x y : Nat} {s t : Slip} :
    Hit x y s t ↔ Hit y x s t := by
  simp [Hit,knocks,matchesPair,or_comm]

/-- Any touching paper can move again. Equal marks would require
    erasing zero. No two equal marks admit a positive visitor. -/
theorem consequence {x y : Nat} {s t : Slip} (ps : Positive s)
    (h : Hit x y s t) : x ≠ y ∧ Live t := by
  refine ⟨?_,guestAt_live (positive_move_guest ps.1 ps.2 h.1)⟩
  rcases (either_grip ps).mp h with g|g
  · exact Nat.ne_of_lt (Grip.any_arrival ps g).1
  · exact Ne.symm (Nat.ne_of_lt (Grip.any_arrival ps g).1)

/-- The witness belongs to the investigator. The fitting chooses no opening. -/
theorem possible {x y : Nat} (hx : 0 < x) (lt : x < y) :
    ∃ s t, Positive s ∧ Hit x y s t := by
  have ps : Positive (y-x,y) := by simp [Positive]; omega
  exact ⟨_,_,ps,(either_grip ps).mpr (.inl (Grip.possible hx lt))⟩

end Swirl.Knock
