import Swirl.Grip
import Swirl.Vacancy
import Swirl.Refill

/- Prediction. Passing the caught visitor straight back can close the
   next entrance. Compare the two entries about to be overwritten
   instead. Waiting for that comparison to succeed should leave a live
   join in either orientation. No vacancy, count or phase bit at start. -/
namespace Swirl.Room
open Vacancy

def high (s : Slip) := max s.1 s.2
def low (s : Slip) := min s.1 s.2

/-- A cross-paper comparison. Both operands are selected locally. -/
def accepts (resident visitor : Slip) : Bool :=
  decide ((if resident.1 < resident.2 then resident.1 else resident.2) <
          (if visitor.1 < visitor.2 then visitor.1 else visitor.2))

/-- What the two places and the visiting worker hold after the event.
    The visit consumes the worker's input. None means it lodged here. -/
abbrev Result := Places × Option Slip

/-- On contact consume both resident slips into the right place.
    With only the left place occupied, a successful offer stays.
    A miss in either mode returns the moved paper to its worker. -/
def offer (p : Places) (s : Slip) : Option Result :=
  match p with
  | (some a,some b) => do
    let (_,owner,t) ← Grip.step (Grip.arm true (high a) (high b)) s
    match owner with
    | .worker => return (p,some t)
    | .receiver =>
      let q ← joinFull p
      return (q.swap,some t)
  | (some a,none) =>
    if accepts a s then do
      let (_,q) ← arrive p s
      return (q,none)
    else do
      let t ← move s
      return (p,some t)
  | _ => none

/-- Only the right resident can move across. No external caller can
    enter while the left place waits for that transfer. -/
def across (p : Places) : Option (Nat × Places) :=
  match p with
  | (none,some _) => transfer p
  | _ => none

/-- Both resident marks have actual positive predecessors, the
    setting can be met and the consequent join can move. -/
def Ready (a b : Slip) : Prop :=
  GuestAt (high a) a ∧ GuestAt (high b) b ∧ high a < high b ∧ Live (join a b)

theorem fire {a b s t : Slip}
    (hit : Grip.step (Grip.arm true (high a) (high b)) s = some (.spent,.receiver,t)) :
    offer (full a b) s = some ((none,some (join a b)),some t) := by
  simp [offer,full,hit,joinFull]

theorem across_iff {j : Slip} (pos : Positive j) :
    (∃ w q, across (none,some j) = some (w,q)) ↔ Live j := by
  rw [live_iff_positive_movable]
  cases h : move j <;> simp [across,transfer,h,pos]

theorem accepted {a s t : Slip} (m : move s = some t) :
    offer (some a,none) s = some (full a t,none) ↔ low a < low s := by
  simp [offer,full,arrive,accepts,low,m]
  split <;> split <;> omega

theorem safe {a s t : Slip} (ha : GuestAt (high a) a) (ps : Positive s)
    (m : move s = some t) (ok : low a < low s) :
    Ready a t ∧ high a + 3 ≤ high t := by
  have ht := positive_move_guest ps.1 ps.2 m
  refine ⟨⟨ha,ht,?_⟩,?_⟩
  all_goals
    rcases a with ⟨c,d⟩
    rcases s with ⟨u,v⟩
    obtain ⟨i,hi,lt,h⟩ := ha
    simp only [move] at m
    split at m
    · simp only [Option.some.injEq] at m
      subst t
      simp [Live,high,low,join] at *
      omega
    · split at m
      · simp only [Option.some.injEq] at m
        subst t
        simp [Live,high,low,join] at *
        omega
      · contradiction

/-- No action enabled by this apparatus makes both places vacant.
    We never test for global completion or use a dark pair as a cue. -/
theorem never_both {p q : Places} {s : Slip} {o : Option Slip} {w : Nat}
    (event : offer p s = some (q,o) ∨ across p = some (w,q)) :
    q ≠ (none,none) := by
  rintro rfl
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> simp [offer,across,transfer,arrive,joinFull] at event
  · revert event
    rename_i t
    cases move t <;> simp
  · revert event
    cases move s <;> simp <;> split <;> simp
  · rename_i a b
    revert event
    cases Grip.step (Grip.arm true (high a) (high b)) s with
    | none => simp
    | some r =>
      rcases r with ⟨_,h,_⟩
      cases h <;> simp

private theorem bounds {a b r : Slip} (ready : Ready a b)
    (m : move (join a b) = some r) :
    high b < low r ∧ low r ≤ high a + high b := by
  have ⟨ha,hb,_,_⟩ := ready
  obtain ⟨i,li,hi,ea⟩ := ha
  obtain ⟨j,lj,hj,eb⟩ := hb
  have hm : low r = high (join a b) := by
    simp only [move] at m
    split at m
    · simp at m
      subst r
      unfold low high
      simp
      omega
    · split at m
      · simp at m
        subst r
        unfold low high
        simp
        omega
      · contradiction
  rw [hm]
  have bound := Refill.joined_high ⟨by omega,li⟩ ⟨by omega,lj⟩ ready.2.2.1 ea eb
  exact ⟨bound.1,bound.2.1⟩

/-- One or two misses, followed by a real deposit. These are
    alternative traces of the same rule, not a timer. -/
def Returns (r t v : Slip) : Prop :=
  ∃ u, offer (some r,none) t = some ((some r,none),some u) ∧
    (offer (some r,none) u = some (full r v,none) ∨
      ∃ w, offer (some r,none) u = some ((some r,none),some w) ∧
        offer (some r,none) w = some (full r v,none))

private theorem pass {r s t : Slip} (m : move s = some t) (le : low s ≤ low r) :
    offer (some r,none) s = some ((some r,none),some t) := by
  have no : accepts r s = false := by
    simp [accepts]
    unfold low at le
    split <;> split <;> omega
  simp [offer,no,m]

private theorem next_pair {s t : Slip} (hs : Positive s) (m : move s = some t) :
    Positive t ∧ low t = high s ∧ high t = s.1+s.2 := by
  have hi := guestAt_max (positive_move_at hs.1 hs.2 m)
  rcases s with ⟨a,b⟩
  simp only [move] at m
  split at m
  · simp at m
    subst t
    simp [Positive,low,high] at *
    omega
  · split at m
    · simp at m
      subst t
      simp [Positive,low,high] at *
      omega
    · contradiction

private theorem advances {s : Slip} (hs : Live s) :
    ∃ t, move s = some t ∧ Live t ∧ low t = high s ∧ high t = s.1+s.2 := by
  obtain ⟨ps,t,m⟩ := (live_iff_positive_movable _).mp hs
  have l := guestAt_live (positive_move_guest ps.1 ps.2 m)
  exact ⟨t,m,l,(next_pair ps m).2⟩

/-- If the actual caught visitor keeps presenting itself after
    the transfer, it leaves a mark within three of its own moves.
    The refreshed papers can receive another visitor and work again. -/
theorem return_ready {a b s t r : Slip} (ready : Ready a b)
    (ps : Positive s)
    (hit : Grip.step (Grip.arm true (high a) (high b)) s = some (.spent,.receiver,t))
    (m : move (join a b) = some r) :
    ∃ v, Returns r t v ∧ Ready r v := by
  have ⟨hlo,hhi⟩ := bounds ready m
  have ⟨_,_,lt,pj⟩ := ready
  have hr := positive_move_guest pj.1 pj.2.1 m
  have ⟨_,shape,_⟩ := Grip.any_arrival ps hit
  have live : Live t := by
    rcases shape with rfl|rfl <;> simp [Live] <;> omega
  obtain ⟨u,mu,lu,h1,h2⟩ := advances live
  have miss : low t ≤ low r := by
    rcases shape with rfl|rfl <;> simp [low] at * <;> omega
  have bound : low r < high u := by
    rcases shape with rfl|rfl <;> simp at h2 <;> omega
  obtain ⟨w,mw,lw,h3,_⟩ := advances lu
  by_cases h : low r < low u
  · exact ⟨w,⟨u,pass mu miss,Or.inl ((accepted mw).mpr h)⟩,
      (safe hr ⟨lu.1,lu.2.1⟩ mw h).1⟩
  · obtain ⟨v,mv,_⟩ := advances lw
    have ok : low r < low w := by omega
    exact ⟨v,⟨u,pass mu miss,Or.inr ⟨w,pass mw (by omega),(accepted mv).mpr ok⟩⟩,
      (safe hr ⟨lw.1,lw.2.1⟩ mv ok).1⟩


/-- One supplied slip makes a contact, leaves with its successor
    and comes back to fill the vacancy. No other stock is offered. -/
def Round (a b s r v : Slip) : Prop :=
  Positive s ∧ ∃ t w,
    offer (full a b) s = some ((none,some (join a b)),some t) ∧
    across (none,some (join a b)) = some (w,(some r,none)) ∧
    Returns r t v

theorem renew {a b : Slip} (ready : Ready a b) :
    ∃ s r v, Round a b s r v ∧ Ready r v := by
  have lt := ready.2.2.1
  have hx : 0 < high a := by
    obtain ⟨_,_,h,_⟩ := ready.1
    omega
  have hit := Grip.possible hx lt
  have ps : Positive (high b-high a,high b) := by simp [Positive]; omega
  obtain ⟨r,m⟩ := ((live_iff_positive_movable _).mp ready.2.2.2).2
  obtain ⟨v,ret,fresh⟩ := return_ready ready ps hit m
  exact ⟨_,r,v,⟨ps,_,(join a b).1+(join a b).2,fire hit,
    by simp [across,transfer,m],ret⟩,fresh⟩

/-- The list belongs to the provisioner. Its length is never tested
    by an inhabitant. A round starts and ends with both places full. -/
inductive Rounds : Slip → Slip → List Slip → Prop where
  | done (a b : Slip) : Rounds a b []
  | more {a b s r v : Slip} {ss : List Slip} :
      Round a b s r v → Rounds r v ss → Rounds a b (s :: ss)

theorem provision {a b : Slip} (ready : Ready a b) (n : Nat) :
    ∃ stock, Rounds a b stock ∧ stock.length = n := by
  induction n generalizing a b with
  | zero => exact ⟨[],.done a b,rfl⟩
  | succ n ih =>
    obtain ⟨s,r,v,round,again⟩ := renew ready
    obtain ⟨ss,rest,len⟩ := ih again
    exact ⟨s::ss,.more round rest,by simp [len]⟩

/-- The initial pair can itself come from two actual calls. -/
theorem start :
    move (5,8) = some (13,8) ∧ move (13,21) = some (34,21) ∧
    Ready (13,8) (34,21) := by
  simp [Ready,high,guestAt_iff_address_admissible,admissible,Live,join,move]

/-- An empty place with no means of receiving the next mark. -/
example :
    offer (full (3,2) (3,4)) (1,4) = some ((none,some (6,6)),some (5,4)) ∧
    across (none,some (6,6)) = none ∧
    (∀ s, offer (none,some (6,6)) s = none) := by
  exact ⟨by decide,by decide,fun _ => rfl⟩

end Swirl.Room
