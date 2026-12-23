import Swirl.Inherited

namespace Swirl.Alone
open Spend ThreeHands Receipt Reach

/- Prediction. An earlier entrance of the visitor spoils the
   inference from an even call. It also leaves a live original
   for a third person. The untouched tail may include either
   waiting slip, never a second copy of a spent spare. -/

theorem early (rest : List Slip) :
    LegalRun 56 ((3,4) :: (5,3) :: (3,5) :: rest)
      ((26,46) :: rest) 0 [15,23,46] := by
  refine .meet (e := 56) (n := 0) (s := (3,4)) (t := (5,3)) (tail := (3,5) :: rest)
    (.refl _) (by simp [JoinAllowed, held, Live]) ?_
  refine .walk (s := (8,7)) (t := (8,15)) (.refl _) (by simp [held, Live]) (by decide) ?_
  refine .walk (s := (8,15)) (t := (23,15)) (.refl _) (by simp [held, Live]) (by decide) ?_
  refine .meet (e := 56) (n := 0) (s := (23,15)) (t := (3,5)) (tail := rest)
    (.refl _) (by simp [JoinAllowed, held, Live]) ?_
  exact .walk (s := (26,20)) (t := (26,46)) (.refl _) (by simp [held, Live]) (by decide) (.stop _)

theorem in_hand :
    ordinary (26,46) = some (false,(72,46)) ∧
    ordinary (72,46) = some (false,(72,118)) ∧
    ordinary (72,118) = none := by decide

theorem other_supply :
    JoinAllowed (6,11) (20,9) ∧
    join (6,11) (20,9) = (26,20) ∧
    ordinary (26,20) = some (false,(26,46)) := by
  simp [JoinAllowed, held, Live, join, ordinary, mark, move]

/-- No 46 can be made with the stock at the actual third release.
    Exhaustion with an enabled action left over fails the check. -/
def excludes (w : Nat) (xs : Stock) : Nat → Bool
  | 0 => (actions xs).isEmpty
  | n+1 => (actions xs).all (fun (v,ys) => v != some w && excludes w ys n)

theorem no_late_46 (o : Bool) : excludes 46 (opening o) 10 = true := by
  cases o <;> decide

end Swirl.Alone
