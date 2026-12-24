import Swirl.TwoOnes
import Swirl.OnRoad

/- Prediction. Drop even the fixed 3 on the upstream visitor. Two
   successful meetings may now be counterfeit. A reflection on each
   surviving paper should recover the missing guarantee. -/
namespace Swirl.TwoMirrors
open Room Vacancy Feeder Cradle

def reflected (s : Slip) : Int := Grip.image (high s) (low s)

def agrees (j t : Slip) : Bool :=
  Grip.touches (reflected j) (reflected t)

/-- The surviving joint paper retains the size of the entry erased by
    the first visitor, measured against the small mark that stayed. -/
theorem joint {s u r : Slip} (hs : Live s) (large : 3 < high s)
    (m : move s = some u) (crossed : move (join u (3,2)) = some r) :
    12 ≤ high r ∧ reflected (join r (lodged r)) =
      (high (lodged r) : Int) + low s - 3 := by
  rcases s with ⟨a,b⟩
  simp [Live,high] at hs large
  rcases (show a < b ∨ b < a by omega) with lt|gt
  · simp [move,lt] at m
    subst u
    simp [move,join,show ¬a+b+3 < b+2 by omega,show b+2 < a+b+3 by omega] at crossed
    subst r
    simp [reflected,Grip.image,lodged,Side.writtenLeft,join,high,low,
      show ¬ a+b+3+(b+2) < a+b+3 by omega]
    omega
  · simp [move,gt,show ¬a<b by omega] at m
    subst u
    simp [move,join,show ¬a+b+2 < a+3 by omega] at crossed
    rw [← crossed.2]
    simp [reflected,Grip.image,lodged,Side.writtenLeft,join,high,low,
      show a+b+2 < a+3+(a+b+2) by omega]
    omega

/-- The worker's reflection is the existing second contact. -/
theorem leaving {r a b j t : Slip} (big : 12 ≤ high r)
    (last : run r (join (join a b) (7,9)) (1,2) (1,2) = some ((none,some j),some t)) :
    j = join r (lodged r) ∧ reflected t = high (lodged r) := by
  let f := join (join (join a b) (7,9)) (sent r)
  have second : OpenDesk.offer (full r (lodged r)) f =
      some ((none,some j),some t) := by
    unfold run at last
    rw [paid big] at last
    exact last
  have pf : Positive f := by simp [f,join,Positive]; omega
  have small : high (lodged r) < high r := by
    cases e : Side.writtenLeft r <;> simp [lodged,e,high] <;> unfold high at big <;> omega
  have eq : j = join r (lodged r) := by
    cases h : move f <;> cases k : Knock.knocks (high r) (high (lodged r)) f <;>
      simp [OpenDesk.offer,full,h,k] at second
    exact second.1.symm
  subst j
  refine ⟨rfl,?_⟩
  have hit := Knock.exchange.mp (OpenDesk.fire.mp second)
  have shape := OnRoad.after_hit small pf hit
  simp [reflected,Grip.image,shape.2.1,shape.2.2.2]
  omega

private theorem tall {a b s u : Slip} (ha : GuestAt (high a) a)
    (hb : GuestAt (high b) b) (hs : Live s) (hit : Knock.Hit (high a) (high b) s u) :
    3 < high s := by
  have ps : Positive s := ⟨hs.1,hs.2.1⟩
  obtain ⟨l,_,_,_⟩ := ha
  obtain ⟨r,_,_,_⟩ := hb
  rcases (Knock.either_grip ps).mp hit with k|k
  · have lt := (Grip.any_arrival ps k).1
    have e : high s = high b := ((Grip.invitation ps).mp ⟨u,k⟩).1
    omega
  · have lt := (Grip.any_arrival ps k).1
    have e : high s = high a := ((Grip.invitation ps).mp ⟨u,k⟩).1
    omega

/-- The first visitor's erased value is not given. The final papers
    supply an equality test for it and a consequence for both earlier
    workers. The hypotheses describe custody through the two meetings. -/
theorem read {p q a b s u r j t : Slip} (hp : Live p) (hq : Live q) (hs : Live s)
    (ma : move p = some a) (mb : move q = some b)
    (first : OpenDesk.offer (full a b) s = some ((none,some (join a b)),some u))
    (crossed : move (join u (3,2)) = some r)
    (last : run r (join (join a b) (7,9)) (1,2) (1,2) = some ((none,some j),some t)) :
    (agrees j t = true ↔ low s = 3) ∧
    (agrees j t = true → (p.2 = 1 ∧ 1 < p.1) ∧ (q.2 = 1 ∧ 1 < q.1)) := by
  have hit := OpenDesk.fire.mp first
  have large := tall (positive_move_guest hp.1 hp.2.1 ma)
    (positive_move_guest hq.1 hq.2.1 mb) hs hit
  have ⟨big,formula⟩ := joint hs large hit.1 crossed
  have ⟨ej,et⟩ := leaving big last
  have eq : agrees j t = true ↔ low s = 3 := by
    simp [agrees,Grip.touches,ej,formula,et]
    omega
  refine ⟨eq,fun yes => ?_⟩
  have lo := eq.mp yes
  obtain ⟨rev,es⟩ : ∃ rev, s = worker (high s) rev := by
    rcases s with ⟨c,d⟩
    simp [high,low] at lo large
    by_cases lt : c < d
    · exact ⟨false,by simp [worker,high]; omega⟩
    · exact ⟨true,by simp [worker,high]; omega⟩
  rw [es] at first
  have eu := (OpenDesk.fire.mp first).1
  rw [worker_actual large rev] at eu
  rw [← Option.some.inj eu] at crossed
  obtain ⟨z,hz,cross,_,_,_⟩ := crossing large rev
  simp [joinFull,full] at hz
  subst z
  simp [across,transfer,crossed] at cross
  rw [cross.2] at last
  exact TwoOnes.converse large rev hp hq ma mb first last

/-- Directly on a completed seven-paper run. Only the three small
    supplies and the already moving hand are fixed by the wiring. -/
theorem at_exit {p q s j t : Slip} (hp : Live p) (hq : Live q) (hs : Live s)
    (out : Underway.play p q s (7,2) (1,2) (1,2) (1,2) =
      some (.delivered ((none,some j),some t))) :
    (agrees j t = true ↔ low s = 3) ∧
    (agrees j t = true → (p.2 = 1 ∧ 1 < p.1) ∧ (q.2 = 1 ∧ 1 < q.1)) := by
  obtain ⟨a,ma⟩ := ((live_iff_positive_movable _).mp hp).2
  obtain ⟨b,mb⟩ := ((live_iff_positive_movable _).mp hq).2
  obtain ⟨u,mu⟩ := ((live_iff_positive_movable _).mp hs).2
  have k : Knock.knocks (high a) (high b) s = true := by
    cases h : Knock.knocks (high a) (high b) s
    · simp [Underway.play,fixed_papers.1,fixed_papers.2,ma,mb,full,OpenDesk.offer,mu,h] at out
    · rfl
  have first := OpenDesk.fire (a:=a) (b:=b) |>.mpr ⟨mu,k⟩
  simp [Underway.play,fixed_papers.1,fixed_papers.2,ma,mb,first] at out
  cases cross : move (join u (3,2)) with
  | none => simp [Underway.connect,joinFull,full,across,transfer,cross] at out
  | some r =>
    simp [Underway.connect,joinFull,full,across,transfer,cross] at out
    apply read hp hq hs ma mb first cross
    cases z : run r (join (join a b) (7,9)) (1,2) (1,2) <;>
      simp [z] at out <;> exact congrArg some out

/-- Agreement enables work. The output of the crossing stays on
    the desk, the traveller still has the paper that made contact. -/
def guarded (j t : Slip) : Option Result := do
  if agrees j t then
    let (_,p) ← across (none,some j)
    return (p,some t)
  else none

theorem continued {k : Nat} (hk : 3 < k) (rev : Bool) :
    let r := resident k rev
    let j := join r (lodged r)
    let t := (centre k + centre k - high (lodged r), centre k)
    ∃ next, guarded j t = some ((some next,none),some t) ∧ GuestAt (high next) next := by
  intro r j t
  obtain ⟨w,next,m,g⟩ := Underway.another hk rev
  have same : agrees j t = true := by
    cases rev <;>
      simp [j,t,r,agrees,reflected,Grip.touches,Grip.image,high,low,lodged,join,
        Side.writtenLeft,resident,centre] <;> split <;> simp <;> omega
  change across (none,some j) = some (w,(some next,none)) at m
  exact ⟨next,by simp [guarded,same,m],g⟩

theorem same_worker :
    Underway.play (30,1) (33,1) (3,34) (7,2) (1,2) (1,2) (1,2) =
      some (.delivered ((none,some (43,81)),some (147,76))) ∧
    Underway.play (28,6) (4,31) (1,35) (7,2) (1,2) (1,2) (1,2) =
      some (.delivered ((none,some (42,81)),some (147,76))) ∧
    guarded (43,81) (147,76) = some ((some (124,81),none),some (147,76)) ∧
    guarded (42,81) (147,76) = none := by
  exact ⟨rfl,rfl,rfl,rfl⟩

end Swirl.TwoMirrors
