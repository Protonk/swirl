import Swirl.Reflection
import Swirl.BetweenPins

/- Prediction. The reflected address alone suffices on a single
   unbroken line. On an open road a stranger can write the right
   number on the wrong slip. Keeping the centre should let us give
   up the line, even if both earlier readings came from strangers. -/
namespace Swirl.Grip

/-- Signed point reflection. No truncation or mark at zero. -/
def image (first centre : Int) : Int := centre + centre - first
def touches (address word : Int) : Bool := decide (address = word)
def beside (centre word : Nat) (paper : Slip) : Bool :=
  decide ((paper.1 = centre ∧ paper.2 = word) ∨
          (paper.2 = centre ∧ paper.1 = word))

inductive State where
  | empty (keep : Bool)
  | one (keep : Bool) (first : Nat)
  | set (address : Int) (pin : Option Nat)
  | spent
  deriving Repr, DecidableEq

def arm (keep : Bool) (x y : Nat) : State :=
  .set (image x y) (if keep then some y else none)

def fits (address : Int) (pin : Option Nat) (word : Nat) (after : Slip) : Bool :=
  touches address word && (pin.map (fun y => beside y word after)).getD true

inductive Holder where
  | worker
  | receiver
  deriving Repr, DecidableEq

/-- Each successful move leaves one successor with one holder.
    No detached report can make this transition. Which slip has
    access is a separate rule. -/
def step (g : State) (s : Slip) : Option (State × Holder × Slip) := do
  let t ← move s
  let w := s.1 + s.2
  match g with
  | .empty keep => return (.one keep w, .worker, t)
  | .one keep x => return (arm keep x w, .worker, t)
  | .set address pin =>
    if fits address pin w t then return (.spent, .receiver, t)
    else return (g, .worker, t)
  | .spent => return (.spent, .worker, t)

theorem once (s : Slip) :
    step .spent s = (move s).map fun t => (.spent, .worker, t) := by
  cases h : move s <;> simp [step, h]

theorem caught {address : Int} {pin : Option Nat} {s t : Slip} :
    step (.set address pin) s = some (.spent, .receiver, t) ↔
      move s = some t ∧ fits address pin (s.1+s.2) t = true := by
  cases h : move s with
  | none => simp [step, h]
  | some u =>
    by_cases hu : u = t
    · subst u
      simp [step, h]
    · simp [step, h, hu]
      split <;> simp [hu]

theorem single {x y : Nat} {s t : Slip} :
    step (arm false x y) s = some (.spent, .receiver, t) ↔
      move s = some t ∧ TwoWords.evenGaps x y (s.1+s.2) = true := by
  simp [arm, caught, fits, touches, image, TwoWords.evenGaps]
  omega

/-- The matching paper carries the next addition. -/
theorem work {y z : Nat} {t : Slip} (hlt : y < z)
    (hp : t = (y,z) ∨ t = (z,y)) :
    ∃ u, move t = some u ∧ t.1+t.2 = y+z := by
  rcases hp with rfl|rfl <;> simp [move,hlt,show ¬z < y by omega,Nat.add_comm]

/-- This witness is for the experimenter. The fitting cannot make it. -/
theorem possible {x y : Nat} (hx : 0 < x) (hlt : x < y) :
    step (arm true x y) (y-x,y) = some (.spent,.receiver,(y+y-x,y)) := by
  simp [arm, caught, move, show y-x < y by omega, fits, touches, image, beside]
  omega

/-- No hypothesis on a stranger's past, on the origins of x,y, or
    on how many callers have passed while the grip was set. -/
theorem any_arrival {x y : Nat} {s t : Slip}
    (hs : Positive s) (h : step (arm true x y) s = some (.spent,.receiver,t)) :
    x < y ∧ (t = (y,y+y-x) ∨ t = (y+y-x,y)) ∧
    ∃ u, move t = some u ∧ t.1+t.2 = y+(y+y-x) := by
  simp [arm,caught,fits,image,touches,beside] at h
  have e := positive_move_at hs.1 hs.2 h.1
  have hlt : x < y := by
    rcases e with ⟨r,hr,_,eq|eq⟩ <;> rw [eq] at h <;> simp at * <;> omega
  have out : t = (y,y+y-x) ∨ t = (y+y-x,y) := by
    rcases t with ⟨a,b⟩
    simp at *
    omega
  exact ⟨hlt,out,work (by omega) out⟩

example : step (arm false 13 34) (22,33) = some (.spent,.receiver,(55,33)) := by decide
example : step (arm true 13 34) (22,33) = some (arm true 13 34,.worker,(55,33)) := by decide
example : step (arm true 13 34) (34,21) = some (.spent,.receiver,(34,55)) := by decide
example : step (arm true 13 13) (5,8) = some (arm true 13 13,.worker,(13,8)) := by decide


open BetweenPins

/-- A later ordinary move, even with additional joins, cannot hit
    the single mark. A positive join alone can spoil the inference. -/
theorem no_late_hit {x y : Nat} {s t u j : Slip} {n : Nat}
    (hy : max s.1 s.2 = y) (r : Run s t n j)
    (h : step (arm false x y) t = some (.spent,.receiver,u)) (hx : 0 < x) :
    n = 0 := by
  obtain ⟨_,eq⟩ := single.mp h
  simp [TwoWords.evenGaps] at eq
  by_cases hn : 0 < n
  · have := move_controls_min r hn
    omega
  · omega

private theorem move_bounds {s t : Slip} (hs : Positive s) (h : move s = some t) :
    Positive t ∧ max t.1 t.2 = s.1+s.2 ∧ min t.1 t.2 = max s.1 s.2 := by
  rcases s with ⟨a,b⟩
  simp only [move] at h
  split at h
  · simp at h
    subst t
    simp [Positive] at *
    omega
  · split at h
    · simp at h
      subst t
      simp [Positive] at *
      omega
    · contradiction

/-- On a dedicated line of ordinary moves we can throw away the pin. -/
theorem one_mark {x y : Nat} {s t u : Slip} {n : Nat}
    (hs : Positive s) (hy : max s.1 s.2 = y) (hx : 0 < x)
    (r : Run s t n (0,0))
    (h : step (arm false x y) t = some (.spent,.receiver,u)) :
    ∃ v, move u = some v ∧ u.1+u.2 = y+(y+y-x) := by
  have eq := joins_only r (no_late_hit hy r h hx)
  simp [join] at eq
  subst t
  have ⟨m,g⟩ := single.mp h
  have ⟨_,hi,lo⟩ := move_bounds hs m
  simp [TwoWords.evenGaps] at g
  simp [Positive] at hs
  apply work (by omega)
  rcases u with ⟨a,b⟩
  simp at *
  omega

/-- Follow one actual line. The second pin itself excludes every
    operation in the later interval. In the earlier interval the receipt
    can stand for a whole supply of joins OR a single missed move.
    Name the replaced column first at the initial call. -/
theorem on_one_line {a b : Nat} {s t u v j k : Slip} {n m : Nat}
    (ha : 0 < a) (hab : a < b)
    (before : Run (a+b,b) s n j) (second : move s = some t)
    (later : Run t u m k)
    (h : step (arm true (a+b) (s.1+s.2)) u = some (.spent,.receiver,v)) :
    (m = 0 ∧ k = (0,0) ∧ u = t) ∧
      ((n = 0 ∧ ∃ p : Nat, 0 < p ∧ j = (p,a) ∧ s = (a+b+p,a+b)) ∨
       (n = 1 ∧ j = (0,0) ∧ s = (a+b,a+b+b))) := by
  have earlier := coordinates before
  simp at earlier
  have ps : Positive s := by unfold Positive; omega
  have ⟨pt,hi,lo⟩ := move_bounds ps second
  have le := coordinates later
  have pu : Positive u := by unfold Positive at *; omega
  obtain ⟨lt,ends,_⟩ := any_arrival pu h
  have equal : min v.1 v.2 = max t.1 t.2 := by
    rcases ends with rfl|rfl <;> simp <;> omega
  simp [arm,caught,fits,image,touches] at h
  have clear := caught_after later pt h.1 equal
  refine ⟨clear,classify ha hab before ?_⟩
  rw [clear.2.2] at h
  omega


/-- The entrance test viewed from the offering traveller. The fitting
    need not subtract the entries, sort them or see the earlier slip. -/
theorem invitation {x y : Nat} {s : Slip} (ps : Positive s) :
    (∃ t, step (arm true x y) s = some (.spent,.receiver,t)) ↔
      max s.1 s.2 = y ∧ min s.1 s.2 + x = y ∧ 0 < x := by
  rcases s with ⟨a,b⟩
  simp only [Positive] at ps
  by_cases lt : a < b
  · simp [arm,caught,move,lt,fits,touches,image,beside]
    omega
  · by_cases gt : b < a
    · simp [arm,caught,move,lt,gt,fits,touches,image,beside]
      omega
    · simp [arm,caught,move,lt,gt]
      omega

/-- Can two other positive slips set the grip for this visitor?
    All three inputs are working slips. No address is installed by hand. -/
def Reachable (s : Slip) : Prop :=
  ∃ a b u v t x y, Positive a ∧ Positive b ∧
    step (.empty true) a = some (.one true x,.worker,u) ∧
    step (.one true x) b = some (arm true x y,.worker,v) ∧
    step (arm true x y) s = some (.spent,.receiver,t)

theorem reachable {s : Slip} (ps : Positive s) :
    Reachable s ↔ min s.1 s.2 + 3 ≤ max s.1 s.2 := by
  constructor
  · rintro ⟨a,b,u,v,t,x,y,pa,_,first,_,last⟩
    obtain ⟨_,_,_⟩ := (invitation ps).mp ⟨t,last⟩
    rcases a with ⟨c,d⟩
    simp only [Positive] at pa
    by_cases lt : c < d
    · simp [step,move,lt] at first
      omega
    · by_cases gt : d < c
      · simp [step,move,lt,gt] at first
        omega
      · simp [step,move,lt,gt] at first
  · intro gap
    let y := max s.1 s.2
    let x := y - min s.1 s.2
    have size : 3 ≤ x := by unfold x y; omega
    have centre : 3 ≤ y := by unfold y; omega
    obtain ⟨t,last⟩ := (invitation (x:=x) (y:=y) ps).mpr (by unfold x y; omega)
    refine ⟨(1,x-1),(1,y-1),(x,x-1),(y,y-1),t,x,y,?_,?_,?_,?_,last⟩
    · simp [Positive]; omega
    · simp [Positive]; omega
    · simp [step,move,show 1 < x-1 by omega,show 1+(x-1) = x by omega]
    · simp [step,move,show 1 < y-1 by omega,show 1+(y-1) = y by omega]

end Swirl.Grip
