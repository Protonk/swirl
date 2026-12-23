import Swirl.Complement

namespace Swirl.Recovery
open Receipt Spend ThreeHands MoreZero

/- Prediction before replay. Use one fixed first spare and keep each
   unspent spare out of subsequent joins. The next two stops can give
   one call then three instead of two then two. A count of words alone
   will then hide the extra material spent. -/

def atSide (right : Bool) (x y : Nat) : Slip := if right then (y,x) else (x,y)

def Waiting (right : Bool) (r : Nat) (s : Slip) : Prop :=
  ∃ x y, s = atSide right x y ∧ 0 < x ∧ x + 2 < y ∧ x % 3 = 0 ∧ y % 3 = r

/-- Count actual ordinary additions all the way to a held slip. -/
inductive Calls : Slip → Nat → Slip → Prop where
  | stop {s} (h : held s) : Calls s 0 s
  | say {s t n u} (m : put s = some t) (rest : Calls t n u) : Calls s (n+1) u

/-- The first spare is compulsory. The other is available only for the
    intermediate hold. No unused spare is offered at the next stop. -/
inductive Visit (b : Bool) (s : Slip) : Nat → Nat → Slip → Prop where
  | one {k t} (p : JoinAllowed s (offer b))
      (calls : Calls (join s (offer b)) (k+1) t) : Visit b s 1 (k+1) t
  | two {k t} (p : JoinAllowed s (offer b)) (h : held (join s (offer b)))
      (q : JoinAllowed (join s (offer b)) (offer (!b)))
      (calls : Calls (join (join s (offer b)) (offer (!b))) (k+1) t) :
      Visit b s 2 (k+1) t

private theorem stop (d : Bool) {x y : Nat} (pos : 0 < x) (gap : x < y)
    (h : x % 3 = 0) : held (atSide d x y) := by
  cases d <;> simp [atSide, held, Live, Nat.min_eq_left (Nat.le_of_lt gap), Nat.min_eq_right (Nat.le_of_lt gap),
    h] <;> omega

private theorem say (d : Bool) {x y : Nat} (gap : x < y) (h : x % 3 ≠ 0) :
    put (atSide d x y) = some (atSide (!d) y (x+y)) := by
  cases d <;> simp [put, atSide, ordinary, move, gap, Nat.not_lt.mpr (Nat.le_of_lt gap),
    Nat.min_eq_left (Nat.le_of_lt gap), Nat.min_eq_right (Nat.le_of_lt gap), h, Nat.add_comm]

private theorem paid (d : Bool) (x y : Nat) :
    join (atSide d x y) (offer d) = atSide d (x+5) (y+3) := by cases d <;> rfl

private theorem missed (d : Bool) (x y : Nat) :
    join (atSide d x y) (offer (!d)) = atSide d (x+3) (y+5) := by cases d <;> rfl

private theorem allow (d : Bool) {s : Slip} (h : held s) : JoinAllowed s (offer d) :=
  Or.inl ⟨h, by cases d <;> simp [offer, held, Live]⟩

theorem direct {d : Bool} {s : Slip} (w : Waiting d 1 s) :
    ∃ t, Visit d s 1 2 t ∧ Waiting d 1 t := by
  obtain ⟨x,y,rfl,h,g,a,b⟩ := w
  refine ⟨atSide d (x+5+(y+3)) (y+3+(x+5+(y+3))), .one (allow d (stop d (y := y) h (by omega) a)) ?_, ?_⟩
  · rw [paid]
    refine .say (say d (by omega) (by omega)) (.say (say (!d) (by omega) (by omega)) ?_)
    simp only [Bool.not_not]
    exact .stop (stop _ (by omega) (by omega) (by omega))
  · exact ⟨_,_,rfl,by omega,by omega,by omega,by omega⟩

theorem second_spare {d : Bool} {s : Slip} (w : Waiting d 1 s) :
    ∃ t, Visit (!d) s 2 1 t ∧ Waiting (!d) 2 t := by
  obtain ⟨x,y,rfl,h,g,a,b⟩ := w
  have first := allow (!d) (stop d (y := y) h (by omega) a)
  have mid : held (join (atSide d x y) (offer (!d))) := by
    rw [missed]
    exact stop d (by omega) (by omega) (by omega)
  refine ⟨atSide (!d) (y+5+3) (x+3+5+(y+5+3)), .two first mid (allow _ mid) ?_, ?_⟩
  · rw [missed, Bool.not_not, paid]
    exact .say (say d (by omega) (by omega)) (.stop (stop _ (by omega) (by omega) (by omega)))
  · exact ⟨_,_,rfl,by omega,by omega,by omega,by omega⟩

theorem catch_up {d : Bool} {s : Slip} (w : Waiting d 2 s) :
    ∃ t, Visit d s 1 3 t ∧ Waiting (!d) 1 t := by
  obtain ⟨x,y,rfl,h,g,a,b⟩ := w
  let u := x+5+(y+3)
  let v := y+3+u
  refine ⟨atSide (!d) v (u+v), .one (allow d (stop d (y := y) h (by omega) a)) ?_, ?_⟩
  · rw [paid]
    refine .say (say d (by omega) (by omega)) (.say (say (!d) (by omega) (by omega)) ?_)
    simp only [Bool.not_not]
    exact .say (say d (by omega) (by omega)) (.stop (stop _ (by omega) (by omega) (by omega)))
  · exact ⟨_,_,rfl,by omega,by omega,by omega,by omega⟩

/-- The experimenter supplies separate packets. Each visit has a fresh
    pair within reach and returns only the working slip to this chain. -/
inductive Packets (b : Bool) : Slip → Nat → Nat → Nat → Slip → Prop where
  | nil {s} : Packets b s 0 0 0 s
  | cons {s t u n p q c k} (first : Visit b s p c t)
      (later : Packets b t n q k u) : Packets b s (n+1) (p+q) (c+k) u

theorem openings (d : Bool) : ∃ s, result d = some s ∧ Waiting d 1 s := by
  cases d
  · exact ⟨(1800,2710), rfl, 1800,2710,rfl,by decide,by decide,rfl,rfl⟩
  · exact ⟨(2800,1800), rfl, 1800,2800,rfl,by decide,by decide,rfl,rfl⟩

/-- Both orientations and every finite number of pairs of visits.
    Four words in either case. One extra spare per pair in the second. -/
theorem pairs (n : Nat) {d : Bool} {s : Slip} (w : Waiting d 1 s) :
    (∃ t, Packets d s (2*n) (2*n) (4*n) t ∧ Waiting d 1 t) ∧
    (∃ u, Packets (!d) s (2*n) (3*n) (4*n) u ∧ Waiting d 1 u) := by
  induction n generalizing s with
  | zero => exact ⟨⟨s,.nil,w⟩,⟨s,.nil,w⟩⟩
  | succ n ih =>
    constructor
    · obtain ⟨t,a,b⟩ := direct w
      obtain ⟨u,c,e⟩ := direct b
      obtain ⟨v,f,g⟩ := (ih e).1
      refine ⟨v,?_,g⟩
      have p := Packets.cons a (.cons c f)
      simp only [show 1+(1+2*n) = 2*(n+1) by omega,
        show 2+(2+4*n) = 4*(n+1) by omega] at p
      exact p
    · obtain ⟨t,a,b⟩ := second_spare w
      obtain ⟨u,c,e⟩ := catch_up b
      rw [Bool.not_not] at e
      obtain ⟨v,f,g⟩ := (ih e).2
      refine ⟨v,?_,g⟩
      have p := Packets.cons a (.cons c f)
      simp only [show 2+(1+3*n) = 3*(n+1) by omega, show 1+(3+4*n) = 4*(n+1) by omega] at p
      exact p

end Swirl.Recovery
