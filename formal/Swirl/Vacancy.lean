import Swirl.Slip

namespace Swirl.Vacancy

/- Prediction. Joining two actual papers consumes one occurrence and
   creates a physical vacancy. Moving a resident transfers, rather than
   creates, its occurrence. A new caller fills the vacancy with an actual
   successor. None of this follows from the mere receipt of a datum. -/

abbrev Places := Option Slip × Option Slip

def full (s t : Slip) : Places := (some s,some t)

def joinFull : Places → Option Places
  | (some s,some t) => some (some (join s t),none)
  | _ => none

/-- The external paper is spent by its own actual move. The destination
    must be physically vacant; the left resident stays in place. -/
def arrive (p : Places) (s : Slip) : Option (Nat × Places) :=
  match p with
  | (some t,none) => do
    let u ← move s
    return (s.1+s.2,(some t,some u))
  | _ => none

/-- A resident's actual successor moves to the other place, which is
    empty before this operation. The source occurrence goes away. -/
def transfer : Places → Option (Nat × Places)
  | (some s,none) => do
    let t ← move s
    return (s.1+s.2,(none,some t))
  | (none,some s) => do
    let t ← move s
    return (s.1+s.2,(some t,none))
  | _ => none

def size (p : Places) : Nat :=
  (if p.1.isSome then 1 else 0) + (if p.2.isSome then 1 else 0)

theorem join_spends {p q : Places} (h : joinFull p = some q) :
    size p = size q + 1 := by
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> simp [joinFull] at h
  subst q
  rfl

theorem arrival_fills {p q : Places} {s : Slip} {w : Nat}
    (h : arrive p s = some (w,q)) : size q = size p + 1 := by
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> simp [arrive] at h
  cases m : move s <;> simp [m] at h
  obtain ⟨_,rfl⟩ := h
  rfl

theorem transfer_preserves {p q : Places} {w : Nat}
    (h : transfer p = some (w,q)) : size q = size p ∧ size p = 1 := by
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> simp [transfer] at h
  all_goals
    rename_i s
    cases m : move s <;> simp [m] at h
    obtain ⟨_,rfl⟩ := h
    exact ⟨rfl,rfl⟩

theorem full_cannot_transfer (s t : Slip) : transfer (full s t) = none := rfl

theorem full_cannot_arrive (s t u : Slip) :
    arrive (full s t) u = none := rfl

theorem full_join (s t : Slip) :
    joinFull (full s t) = some (some (join s t),none) := rfl

/-- The executable transitions are the only physical events. A silent
    join creates a vacancy. A call supplies a successor, not a bare mark. -/
inductive Step : Places → Option Nat → Places → Prop where
  | joined {p q} : joinFull p = some q → Step p none q
  | arrived {p q s w} : Positive s → arrive p s = some (w,q) → Step p (some w) q
  | transferred {p q w} : transfer p = some (w,q) → Step p (some w) q

theorem full_only_join {s t : Slip} {q : Places} {word : Option Nat}
    (h : Step (full s t) word q) :
    word = none ∧ q = (some (join s t),none) := by
  cases h with
  | joined h => simp [full,joinFull] at h; exact ⟨rfl,h.symm⟩
  | arrived _ h => simp [full,arrive] at h
  | transferred h => simp [full,transfer] at h

def paperOK : Option Slip → Prop
  | none => True
  | some s => Positive s

def valid (p : Places) : Prop := paperOK p.1 ∧ paperOK p.2

private theorem moved_positive {s t : Slip} (h : Positive s)
    (m : move s = some t) : Positive t := by
  have live := guestAt_live (positive_move_at h.1 h.2 m)
  exact ⟨live.1,live.2.1⟩

theorem step_positive {p q : Places} {w : Option Nat}
    (h : Step p w q) (hp : valid p) : valid q := by
  cases h with
  | joined h =>
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;> simp [joinFull] at h
    subst q
    simp [valid,paperOK,Positive,join] at hp ⊢
    omega
  | arrived pa h =>
    rename_i s w
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;> simp [arrive] at h
    rename_i t
    cases m : move s <;> simp [m] at h
    obtain ⟨_,rfl⟩ := h
    simp [valid,paperOK] at hp ⊢
    exact ⟨hp,moved_positive pa m⟩
  | transferred h =>
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;> simp [transfer] at h
    all_goals
      rename_i s
      cases m : move s <;> simp [m] at h
      obtain ⟨_,rfl⟩ := h
      simp [valid,paperOK] at hp ⊢
      exact moved_positive hp m

inductive Steps : Places → List Nat → Places → Prop where
  | stop (p) : Steps p [] p
  | next {p q r w words} : Step p w q → Steps q words r →
      Steps p (w.toList ++ words) r

/-- One new caller restores full occupancy after a consuming join. -/
theorem cycle {s t a b : Slip} (pa : Positive a) (m : move a = some b) :
    Steps (full s t) [a.1+a.2] (full (join s t) b) := by
  exact .next (.joined (full_join s t))
    (.next (.arrived (s:=a) pa (by simp [arrive,m,full])) (.stop _))

private theorem live_moves {s : Slip} (h : Live s) :
    ∃ t, move s = some t := by
  rcases s with ⟨a,b⟩
  simp only [Live] at h
  by_cases lt : a < b
  · exact ⟨(a+b,b),by simp [move,lt]⟩
  · exact ⟨(a,a+b),by simp [move,lt,show b<a by omega]⟩

/-- Every finite supply of actual live callers admits another cycle.
    The list and its length are proof-side, not a counter at the places. -/
theorem repeated (s t : Slip) (supplies : List Slip)
    (valid : ∀ a ∈ supplies, Live a) :
    ∃ u v, Steps (full s t) (supplies.map fun a => a.1+a.2) (full u v) := by
  induction supplies generalizing s t with
  | nil => exact ⟨s,t,.stop _⟩
  | cons a rest ih =>
    have h := valid a (by simp)
    obtain ⟨b,m⟩ := live_moves h
    have pa : Positive a := ⟨h.1,h.2.1⟩
    obtain ⟨u,v,run⟩ := ih (join s t) b (by
      intro c hc
      exact valid c (by simp [hc]))
    exact ⟨u,v,.next (.joined (full_join s t))
      (.next (.arrived (s:=a) pa (by simp [arrive,m,full])) run)⟩

/-- Check two transfers after a full start, and a quiet obstruction. -/
example : joinFull (full (21,34) (5,3)) = some (some (26,37),none) := by decide
example : transfer (some (26,37),none) = some (63,(none,some (63,37))) := by decide
example : transfer (none,some (63,37)) = some (100,(some (63,100),none)) := by decide
example : transfer (some (13,13),none) = none := by decide

end Swirl.Vacancy
