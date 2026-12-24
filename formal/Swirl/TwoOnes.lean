import Swirl.Underway

namespace Swirl.TwoOnes
open Room Vacancy Knock Feeder Cradle

/- Prediction. The earlier contacts may come from arbitrary genuine
   postmoves. If the later contact works, the received material forces
   both earlier erasures to have been ones in the right column. -/

private theorem first_marks {x y k : Nat} (hk : 3 < k) (rev : Bool)
    (hit : knocks x y (worker k rev) = true) : x+y = 2*k-3 := by
  cases rev <;>
    simp [knocks,matchesPair,high,worker,Grip.image,
      Nat.max_eq_left (show 3 ≤ k by omega),Nat.max_eq_right (show 3 ≤ k by omega)] at hit <;>
    omega

private theorem right_one {p a : Slip} (m : move p = some a)
    (diff : a.2 = a.1+1) : p.2 = 1 ∧ 1 < p.1 := by
  rcases p with ⟨u,v⟩
  simp only [move] at m
  split at m
  · simp at m
    subst a
    simp at diff
    omega
  · split at m
    · simp at m
      subst a
      simp at diff ⊢
      omega
    · contradiction

/-- No assumption on the order or sizes of the opening columns.
    Both observations are actual contacts on the stated papers. -/
theorem converse {k : Nat} (hk : 3 < k) (rev : Bool)
    {p q a b u j t : Slip} (hp : Live p) (hq : Live q)
    (ma : move p = some a) (mb : move q = some b)
    (first : OpenDesk.offer (full a b) (worker k rev) =
      some ((none,some (join a b)),some u))
    (last : run (resident k rev) (join (join a b) (7,9)) (1,2) (1,2) =
      some ((none,some j),some t)) :
    (p.2 = 1 ∧ 1 < p.1) ∧ (q.2 = 1 ∧ 1 < q.1) := by
  have ha := guestAt_live (positive_move_guest hp.1 hp.2.1 ma)
  have hb := guestAt_live (positive_move_guest hq.1 hq.2.1 mb)
  have hsum := first_marks hk rev (OpenDesk.fire.mp first).2
  obtain ⟨_,_,_,_,height,_⟩ := crossing hk rev
  let r := resident k rev
  let f := join (join (join a b) (7,9)) (sent r)
  have big : 12 ≤ high r := by
    change 12 ≤ high (resident k rev)
    rw [height]
    unfold centre
    omega
  have hi : high r = centre k := height
  have second : OpenDesk.offer (full r (lodged r)) f =
      some ((none,some j),some t) := by
    unfold run at last
    rw [paid big] at last
    exact last
  have actual : Hit (high r) (high (lodged r)) f t := by
    cases m : move f with
    | none => simp [OpenDesk.offer,full,m] at second
    | some v =>
      cases c : knocks (high r) (high (lodged r)) f
      · simp [OpenDesk.offer,full,m,c] at second
      · simp [OpenDesk.offer,full,m,c] at second
        obtain ⟨_,e⟩ := second
        exact ⟨m.trans (congrArg some e),c⟩
  have paidCols : (sent r).1 ≤ 3 ∧ (sent r).2 = 2 ∧
      high (lodged r) + (sent r).1 = 6 ∧ high (lodged r) ≤ 5 := by
    cases side : Side.writtenLeft r <;> simp [sent,lodged,side,high]
  have pf : Positive f := by
    simp [f,join,Positive]
    omega
  have shape : high f = high r ∧ low f + high (lodged r) = high r := by
    rcases (either_grip pf).mp actual with direct|exchanged
    · have bad := (Grip.any_arrival pf direct).1
      omega
    · have data := (Grip.invitation pf).mp ⟨t,exchanged⟩
      exact ⟨data.1,data.2.1⟩
  have smallFirst : f.1 < high r := by
    have aa : a.1 ≤ high a := Nat.le_max_left _ _
    have bb : b.1 ≤ high b := Nat.le_max_left _ _
    simp [f,join,centre] at hi ⊢
    omega
  have sndHigh : f.2 = high r := by
    have h := shape.1
    change max f.1 f.2 = high r at h
    omega
  have fstLow : f.1 + high (lodged r) = high r := by
    have h := shape.2
    change min f.1 f.2 + high (lodged r) = high r at h
    omega
  have aRight : a.2 = high a := by
    have aa : a.2 ≤ high a := Nat.le_max_right _ _
    have bb : b.2 ≤ high b := Nat.le_max_right _ _
    simp [f,join,centre] at hi sndHigh
    omega
  have bRight : b.2 = high b := by
    have bb : b.2 ≤ high b := Nat.le_max_right _ _
    simp [f,join,centre] at hi sndHigh
    omega
  have aLt : a.1 < a.2 := by
    unfold high at aRight
    unfold Live at ha
    omega
  have bLt : b.1 < b.2 := by
    unfold high at bRight
    unfold Live at hb
    omega
  simp [f,join,centre] at hi fstLow
  exact ⟨right_one ma (by omega),right_one mb (by omega)⟩

end Swirl.TwoOnes
