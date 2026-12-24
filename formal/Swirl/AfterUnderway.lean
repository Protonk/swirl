import Swirl.TwoMirrors

namespace Swirl.AfterUnderway
open Room Vacancy Feeder Cradle OpenDesk TwoMirrors PreviousMove

/- Prediction. The guarded transfer leaves one genuine resident.
   The worker that made the contact can fill its vacancy by one or
   two actual offers. The fresh marks classify any next visitor's
   possible preceding ordinary moves. -/

def leftPaper (k : Nat) (rev : Bool) : Slip :=
  if rev then (2*k+11,3*k+18) else (3*k+22,2*k+13)

def leavingPaper (k : Nat) (rev : Bool) : Slip :=
  (centre k+centre k-high (lodged (resident k rev)),centre k)

def rightPaper (k : Nat) (rev : Bool) : Slip :=
  if rev then (4*k+13,6*k+21) else (10*k+30,6*k+19)

def presentations (rev : Bool) : Nat := if rev then 1 else 2

private theorem lodged_side {k : Nat} (hk : 3 < k) (rev : Bool) :
    Side.writtenLeft (resident k rev) = rev := by
  obtain ⟨_,_,_,_,_,side⟩ := Feeder.crossing hk rev
  exact side

private theorem cross_move {k : Nat} (hk : 3 < k) (rev : Bool) :
    move (join (resident k rev) (lodged (resident k rev))) = some (leftPaper k rev) := by
  have side := lodged_side hk rev
  unfold lodged
  rw [side]
  cases rev <;>
    simp [resident,centre,leftPaper,join,move,
      show k < 2*k+4 by omega,show ¬ 2*k+8 < k+4 by omega] <;> omega

theorem guarded_crossing {k : Nat} (hk : 3 < k) (rev : Bool) :
    guarded (join (resident k rev) (lodged (resident k rev))) (leavingPaper k rev) =
      some ((some (leftPaper k rev),none),some (leavingPaper k rev)) ∧
    GuestAt (high (leftPaper k rev)) (leftPaper k rev) := by
  obtain ⟨next,h,guest⟩ := continued hk rev
  change guarded (join (resident k rev) (lodged (resident k rev))) (leavingPaper k rev) =
    some ((some next,none),some (leavingPaper k rev)) at h
  unfold guarded at h
  split at h
  · rename_i yes
    simp [across,transfer,cross_move hk rev] at h
    subst next
    exact ⟨by simp [guarded,yes,across,transfer,cross_move hk rev],guest⟩
  · simp at h

private theorem leaving_shape {k : Nat} (hk : 3 < k) (rev : Bool) :
    leavingPaper k rev =
      (if rev then (4*k+13,2*k+8) else (4*k+11,2*k+8)) := by
  have side := lodged_side hk rev
  cases rev <;> simp [leavingPaper,lodged,side,high,centre] <;> omega

theorem refill {k : Nat} (hk : 3 < k) (rev : Bool) :
    Fill (leftPaper k rev) (leavingPaper k rev) (rightPaper k rev) (presentations rev) ∧
    ready (leftPaper k rev) (rightPaper k rev) := by
  have resident := (guarded_crossing hk rev).2
  have shape := leaving_shape hk rev
  cases rev
  · have firstMove : move (leavingPaper k false) = some (4*k+11,6*k+19) := by
      simp [shape,move,show ¬ 4*k+11 < 2*k+8 by omega,show 2*k+8 < 4*k+11 by omega]
      omega
    have reject : Side.accepts (leftPaper k false) (4*k+11,6*k+19) = false := by
      simp [Side.accepts,Side.seats,Side.writtenLeft,leftPaper,
        show 2*k+13 < 3*k+22 by omega,show ¬6*k+19 < 4*k+11 by omega]
    have miss : OpenDesk.offer (some (leftPaper k false),none) (leavingPaper k false) =
        some ((some (leftPaper k false),none),some (4*k+11,6*k+19)) := by
      simp [OpenDesk.offer,firstMove,reject]
    have secondMove : move (4*k+11,6*k+19) = some (rightPaper k false) := by
      simp [move,rightPaper,show 4*k+11 < 6*k+19 by omega]
      omega
    have accept : Side.accepts (leftPaper k false) (rightPaper k false) = true := by
      simp [Side.accepts,Side.seats,Side.writtenLeft,leftPaper,rightPaper,high,
        show 2*k+13 < 3*k+22 by omega,show 6*k+19 < 10*k+30 by omega]
      omega
    have seat : OpenDesk.offer (some (leftPaper k false),none) (4*k+11,6*k+19) =
        some (full (leftPaper k false) (rightPaper k false),none) := by
      simp [OpenDesk.offer,secondMove,accept,full]
    exact ⟨.more miss (.last seat),OpenDesk.sound resident (by simp [Positive]) seat⟩
  · have nextMove : move (leavingPaper k true) = some (rightPaper k true) := by
      simp [shape,move,rightPaper,show ¬4*k+13 < 2*k+8 by omega,show 2*k+8 < 4*k+13 by omega]
      omega
    have accept : Side.accepts (leftPaper k true) (rightPaper k true) = true := by
      simp [Side.accepts,Side.seats,Side.writtenLeft,leftPaper,rightPaper,high,
        show ¬3*k+18 < 2*k+11 by omega,show ¬6*k+21 < 4*k+13 by omega]
      omega
    have seat : OpenDesk.offer (some (leftPaper k true),none) (leavingPaper k true) =
        some (full (leftPaper k true) (rightPaper k true),none) := by
      simp [OpenDesk.offer,nextMove,accept,full]
    exact ⟨.last seat,OpenDesk.sound resident (by simp [shape,Positive]) seat⟩

theorem true_marks {k : Nat} (hk : 3 < k) :
    high (leftPaper k true) = 3*k+18 ∧ high (rightPaper k true) = 6*k+21 ∧
    ¬ Previous (3*k+18) (6*k+21) := by
  refine ⟨by simp [high,leftPaper]; omega,by simp [high,rightPaper]; omega,?_⟩
  rw [previous_iff (by omega) (by omega)]
  omega

theorem false_marks {k : Nat} (hk : 3 < k) :
    high (leftPaper k false) = 3*k+22 ∧ high (rightPaper k false) = 10*k+30 ∧
    Previous (3*k+22) (10*k+30) ∧ (Twice (3*k+22) (10*k+30) ↔ k < 36) := by
  refine ⟨by simp [high,leftPaper]; omega,by simp [high,rightPaper]; omega,?_,?_⟩
  · rw [previous_iff (by omega) (by omega)]
    omega
  · rw [twice_iff (by omega) (by omega)]
    omega

example : high (leftPaper 34 true) = 120 ∧ high (rightPaper 34 true) = 225 ∧
    high (leftPaper 34 false) = 124 ∧ high (rightPaper 34 false) = 370 := by decide

end Swirl.AfterUnderway
