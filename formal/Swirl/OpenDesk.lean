import Swirl.Knock
import Swirl.Side

/- Two places, as in Room. The visitor carries the mirror. The refill
   uses the two written columns and equality of the words. Neither
   participant sees the other paper's lower entry. -/
namespace Swirl.OpenDesk
open Room Vacancy Knock

def ready (a b : Slip) : Prop := Ready a b ∨ Ready b a

def offer (p : Places) (s : Slip) : Option Result :=
  match p with
  | (some a,some b) => do
    let t ← move s
    if knocks (high a) (high b) s then
      return ((none,some (join a b)),some t)
    else return (p,some t)
  | (some a,none) => do
    let t ← move s
    if Side.accepts a t then return (full a t,none)
    else return (p,some t)
  | _ => none

theorem fire {a b s t : Slip} :
    offer (full a b) s = some ((none,some (join a b)),some t) ↔
    Hit (high a) (high b) s t := by
  cases h : move s <;> cases k : knocks (high a) (high b) s <;>
    simp [offer,full,Hit,h,k]

theorem cross {a b : Slip} (h : ready a b) :
    ∃ w r, across (none,some (join a b)) = some (w,(some r,none)) ∧
    GuestAt (high r) r := by
  have live : Live (join a b) := by
    rcases h with ab|ba
    · exact ab.2.2.2
    · rw [show join a b = join b a by simp [join,Nat.add_comm]]
      exact ba.2.2.2
  obtain ⟨p,r,m⟩ := (live_iff_positive_movable _).mp live
  exact ⟨(join a b).1+(join a b).2,r,by simp [across,transfer,m],positive_move_guest p.1 p.2 m⟩

/-- The record of successive actual visits belongs to the experiment.
    A miss returns the moved paper. A deposit leaves no copy. -/
inductive Fill (r : Slip) : Slip → Slip → Nat → Prop where
  | last {s t} : offer (some r,none) s = some (full r t,none) → Fill r s t 1
  | more {s t u n} : offer (some r,none) s = some ((some r,none),some t) →
      Fill r t u n → Fill r s u (n+1)

theorem land {r s t : Slip} {n : Nat} (path : Side.Offers r s t n) : Fill r s t n := by
  induction path with
  | seat m yes => exact .last (by simp [offer,m,yes])
  | miss m no _ ih => exact .more (by simp [offer,m,no]) ih

/-- No provenance test. Any actual deposit preserves readiness. -/
theorem sound {r s t : Slip} (hr : GuestAt (high r) r) (ps : Positive s)
    (arrival : offer (some r,none) s = some (full r t,none)) : ready r t := by
  cases m : move s with
  | none => simp [offer,m] at arrival
  | some u =>
    cases k : Side.accepts r u <;> simp [offer,m,k,full] at arrival
    subst u
    exact Side.safe hr (positive_move_guest ps.1 ps.2 m) k

theorem stranger {r s : Slip} (hr : GuestAt (high r) r) (ls : Live s) :
    ∃ t n, Fill r s t n ∧ 1 ≤ n ∧ n ≤ 4 ∧ ready r t := by
  obtain ⟨t,n,path,lo,hi,h⟩ := Side.progress_ready hr ls
  exact ⟨t,n,land path,lo,hi,h⟩

def Round (a b s r v : Slip) : Prop :=
  Positive s ∧ ∃ t w n,
    offer (full a b) s = some ((none,some (join a b)),some t) ∧
    across (none,some (join a b)) = some (w,(some r,none)) ∧
    Fill r t v n ∧ 1 ≤ n ∧ n ≤ 4

/-- Only the proof selects a matching input. The visitor who triggered
    the join can itself replenish the desk if every next move reaches it. -/
theorem renew {a b : Slip} (h : ready a b) :
    ∃ s r v, Round a b s r v ∧ ready r v := by
  have supply : ∃ s t, Positive s ∧ Hit (high a) (high b) s t := by
    rcases h with ab|ba
    · exact possible (by obtain ⟨_,_,lt,_⟩ := ab.1; omega) ab.2.2.1
    · obtain ⟨s,t,ps,hit⟩ := possible (by obtain ⟨_,_,lt,_⟩ := ba.1; omega) ba.2.2.1
      exact ⟨s,t,ps,exchange.mp hit⟩
  obtain ⟨s,t,ps,hit⟩ := supply
  obtain ⟨w,r,m,hr⟩ := cross h
  obtain ⟨v,n,path,lo,hi,hv⟩ := stranger hr (consequence ps hit).2
  exact ⟨s,r,v,⟨ps,t,w,n,fire.mpr hit,m,path,lo,hi⟩,hv⟩

inductive Rounds : Slip → Slip → List Slip → Prop where
  | done (a b : Slip) : Rounds a b []
  | more {a b s r v : Slip} {ss : List Slip} :
      Round a b s r v → Rounds r v ss → Rounds a b (s :: ss)

theorem provision {a b : Slip} (h : ready a b) (n : Nat) :
    ∃ stock, Rounds a b stock ∧ stock.length = n := by
  induction n generalizing a b with
  | zero => exact ⟨[],.done a b,rfl⟩
  | succ n ih =>
    obtain ⟨s,r,v,round,again⟩ := renew h
    obtain ⟨ss,rest,len⟩ := ih again
    exact ⟨s::ss,.more round rest,by simp [len]⟩

/-- Even a reader who knows the entire visitor cannot reproduce the
    old comparison from the resident's displayed word and column. -/
theorem hidden (read : Nat → Bool → Slip → Bool) :
    ¬ (∀ r ∈ [(47,76),(42,76)],
      read (high r) (Side.writtenLeft r) (46,44) = Room.accepts r (46,44)) := by
  intro h
  have first : read 76 false (46,44) = false := h (47,76) (by simp)
  have other : read 76 false (46,44) = true := h (42,76) (by simp)
  exact Bool.false_ne_true (first.symm.trans other)

/-- Any two different words offered on the required side cover the
    vacancy. They need share neither a history nor a visitor. -/
theorem separate {r t u : Slip} (ht : Side.writtenLeft t = Side.writtenLeft r)
    (hu : Side.writtenLeft u = Side.writtenLeft r) (diff : high t ≠ high u) :
    Side.accepts r t = true ∨ Side.accepts r u = true := by
  simp [Side.accepts,Side.seats,ht,hu]
  omega

/-- Four offers really occur after a successful knock and crossing.
    The second writes 20 in the same column as the resident's 20. -/
theorem fourth :
    move (4,1) = some (4,5) ∧ move (5,1) = some (5,6) ∧
    ready (4,5) (5,6) ∧
    offer (full (4,5) (5,6)) (1,6) = some ((none,some (9,11)),some (7,6)) ∧
    across (none,some (9,11)) = some (20,(some (20,11),none)) ∧
    Fill (20,11) (7,6) (53,33) 4 := by
  have h : Ready (4,5) (5,6) := by
    simp [Ready,high,guestAt_iff_address_admissible,admissible,Live,join]
  exact ⟨by decide,by decide,.inl h,by decide,by decide,
    .more (t:=(7,13)) (by decide)
      (.more (t:=(20,13)) (by decide)
        (.more (t:=(20,33)) (by decide) (.last (by decide))))⟩

end Swirl.OpenDesk
