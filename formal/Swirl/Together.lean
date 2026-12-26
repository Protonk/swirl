import Swirl.TwoMirrors

/- Two unrelated travellers. With both final checks I expect one
   extra addition to suffice. Without either check try paths of
   lengths five and eleven. Neither worker compares the two slips. -/
namespace Swirl.Together
open Room Vacancy Cradle OnRoad TwoMirrors

/-- A description for the proof. The two hands receive just the papers. -/
def Traveller (t : Slip) : Prop :=
  Live t ∧ (gap t + 3 = low t ∨ gap t + 5 = low t)

/-- The traveller may have been equipped by a different first meeting.
    Only the two contacts at the last desk matter here. -/
theorem departure {r s j t : Slip} (big : 12 ≤ high r) (ps : Positive s)
    (last : run r s (1,2) (1,2) = some ((none,some j),some t)) :
    Traveller t ∧ low t = high r ∧ j = join r (lodged r) ∧
      reflected t = high (lodged r) := by
  let f := join s (sent r)
  have final : OpenDesk.offer (full r (lodged r)) f =
      some ((none,some j),some t) := by
    unfold run at last
    rw [paid big] at last
    exact last
  have ej : j = join r (lodged r) := by
    cases m : move f <;> cases k : Knock.knocks (high r) (high (lodged r)) f <;>
      simp [OpenDesk.offer,full,m,k] at final
    exact final.1.symm
  subst j
  have small : high (lodged r) = 3 ∨ high (lodged r) = 5 := by
    cases h : Side.writtenLeft r <;> simp [lodged,h,high]
  have pf : Positive f := by
    unfold Positive at ps
    simp [Positive,f,join]
    omega
  have hit := Knock.exchange.mp (OpenDesk.fire.mp final)
  have shape := after_hit (by omega) pf hit
  have live := (Knock.consequence pf hit).2
  refine ⟨⟨live,by omega⟩,shape.2.1,rfl,?_⟩
  simp [reflected,Grip.image,shape.2.1,shape.2.2.2]
  omega

/-- Retaining the final mirror check makes the entry kept even.
    No equation connects the incoming load to the first visitor. -/
theorem checked {v u r s j t : Slip} (hv : Live v) (large : 3 < high v)
    (m : move v = some u) (crossed : move (join u (3,2)) = some r)
    (ps : Positive s) (last : run r s (1,2) (1,2) = some ((none,some j),some t))
    (yes : agrees j t = true) : Traveller t ∧ low t % 2 = 0 := by
  obtain ⟨big,formula⟩ := TwoMirrors.joint hv large m crossed
  obtain ⟨ht,lo,ej,et⟩ := departure big ps last
  simp [agrees,Grip.touches,ej,formula,et] at yes
  have three : low v = 3 := by omega
  have pj : Positive (join u (3,2)) := by simp [Positive,join]
  have h := move_marks pj crossed
  have g := move_marks ⟨hv.1,hv.2.1⟩ m
  refine ⟨ht,?_⟩
  rw [lo,h.2.1]
  simp only [high,low,join] at three g ⊢
  omega

/-- Gap after n additions, starting with the current gap and low entry. -/
def nextGap : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | n+1, a, b => nextGap n b (a+b)

theorem walk {s : Slip} (hs : Live s) (n : Nat) :
    ∃ u, Road s n u ∧ Live u ∧ gap u = nextGap n (gap s) (low s) := by
  induction n generalizing s with
  | zero => exact ⟨s,.stop s,hs,rfl⟩
  | succ n ih =>
    obtain ⟨ps,t,m⟩ := (live_iff_positive_movable _).mp hs
    obtain ⟨u,path,hu,h⟩ := ih (guestAt_live (positive_move_guest ps.1 ps.2 m))
    have marks := move_marks ps m
    have sum : gap s + low s = high s := by unfold gap high low; omega
    exact ⟨u,.walk m path,hu,by rw [h,nextGap,marks.2.2,marks.1,sum]⟩

def Works (a b : Slip) (i j : Nat) : Prop :=
  ∃ u v, Road a i u ∧ Road b j v ∧ Live (join u v)

def travel : Nat → Slip → Option Slip
  | 0, s => some s
  | n+1, s => (move s).bind (travel n)

def share (a b : Slip) (i j : Nat) : Option Slip := do
  let u ← travel i a
  let v ← travel j b
  return join u v

theorem execute {s t : Slip} {n : Nat} (p : Road s n t) : travel n s = some t := by
  induction p with
  | stop => rfl
  | walk m _ ih => simp [travel,m,ih]

theorem usable {a b : Slip} {i j : Nat} (works : Works a b i j) :
    ∃ t, share a b i j = some t ∧ Live t := by
  obtain ⟨u,v,p,q,l⟩ := works
  exact ⟨_,by simp [share,execute p,execute q],l⟩

theorem different {a b : Slip} (ha : Live a) (hb : Live b) (i j : Nat)
    (ne : nextGap i (gap a) (low a) ≠ nextGap j (gap b) (low b)) :
    Works a b i j := by
  obtain ⟨u,p,hu,gu⟩ := walk ha i
  obtain ⟨v,q,hv,gv⟩ := walk hb j
  rw [← gu,← gv] at ne
  refine ⟨u,v,p,q,?_⟩
  simp only [Live,join,gap,high,low] at hu hv ne ⊢
  omega

theorem one {a b : Slip} (ha : Traveller a) (hb : Traveller b)
    (ea : low a % 2 = 0) (eb : low b % 2 = 0) : Works a b 0 1 := by
  apply different ha.1 hb.1
  have h := ha.2
  simp only [nextGap]
  omega

/-- The checked hand takes one step. Two steps on the other road bring
    its original (odd) high entry into the gap, whatever the height. -/
theorem one_check {a b : Slip} (ha : Traveller a) (hb : Traveller b)
    (ea : low a % 2 = 0) : Works a b 1 2 := by
  apply different ha.1 hb.1
  have h := hb.2
  simp only [nextGap]
  omega

theorem five_eleven {a b : Slip} (ha : Traveller a) (hb : Traveller b) :
    Works a b 5 11 := by
  apply different ha.1 hb.1
  have h := ha.2
  have k := hb.2
  have five : nextGap 5 (gap a) (low a) = 3 * gap a + 5 * low a := by
    simp only [nextGap]; omega
  have eleven : nextGap 11 (gap b) (low b) = 55 * gap b + 89 * low b := by
    simp only [nextGap]; omega
  rw [five,eleven]
  omega

/-- A single chosen vacancy, with every refusal actually returned. -/
theorem seat {a b r : Slip} {i j : Nat} (works : Works a b i j)
    (hr : GuestAt (high r) r) :
    ∃ u v t n, Road a i u ∧ Road b j v ∧ OpenDesk.Fill r (join u v) t n ∧
      1 ≤ n ∧ n ≤ 4 ∧ OpenDesk.ready r t := by
  obtain ⟨u,v,p,q,l⟩ := works
  obtain ⟨t,n,fill⟩ := OpenDesk.stranger hr l
  exact ⟨u,v,t,n,p,q,fill⟩

end Swirl.Together
