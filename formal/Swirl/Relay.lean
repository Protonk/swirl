import Swirl.Reach

namespace Swirl.Relay
open ThreeHands MoreZero Spend

/- Prediction. A word made by spending a table can be made before
   one source has joined. Test the difference with the actual slip
   and then let the next traveller spend what the test leaves. -/

private theorem leftStop {x y : Nat} (h : 0 < x) (l : x < y) (r : x % 3 = 0) :
    held (x,y) := by
  simp only [held, Live, Nat.min_eq_left (Nat.le_of_lt l)]
  exact ⟨⟨h, by omega, by omega⟩,r⟩

private theorem rightStop {x y : Nat} (h : 0 < x) (l : x < y) (r : x % 3 = 0) :
    held (y,x) := by
  simp only [held, Live, Nat.min_eq_right (Nat.le_of_lt l)]
  exact ⟨⟨by omega,h,by omega⟩,r⟩

private theorem left {x y z : Nat} (l : x < y) (r : x % 3 ≠ 0) (s : x+y = z) :
    put (x,y) = some (z,y) := by
  simp [put, Receipt.ordinary, move, Nat.min_eq_left (Nat.le_of_lt l), l, r, s]

private theorem right {x y z : Nat} (l : y < x) (r : y % 3 ≠ 0) (s : x+y = z) :
    put (x,y) = some (x,z) := by
  simp [put, Receipt.ordinary, move, Nat.min_eq_right (Nat.le_of_lt l),
    Nat.not_lt.mpr (Nat.le_of_lt l), l, r, s]

def X (d e : Nat) : Slip := (2*d,e-d)
def Y (d e : Nat) : Slip := (e-2*d,d)
def Z (d e : Nat) : Slip := (2*d,e)

def Setup (d e : Nat) : Prop :=
  d % 3 = 0 ∧ 3*d < e ∧ e < 4*d ∧ e % 3 ≠ 0

/-- Each pair is initially eligible. Two legal routes leave exactly
    the same live slip. Only the first produces a table. -/
theorem meeting {d e : Nat} (s : Setup d e) :
    held (X d e) ∧ held (Y d e) ∧ held (Z d e) ∧
    join (X d e) (Y d e) = (e,e) ∧
    Fits (e,e) (Z d e) ∧ join (e,e) (Z d e) = (e+2*d,2*e) ∧
    held (join (X d e) (Z d e)) ∧
    join (join (X d e) (Z d e)) (Y d e) = (e+2*d,2*e) := by
  obtain ⟨a,b,c,h⟩ := s
  have z : held (Z d e) := leftStop (by omega) (by omega) (by omega)
  refine ⟨leftStop (by omega) (by omega) (by omega),
    rightStop (by omega) (by omega) (by omega),z,?_,
    ⟨rfl,z,2*d,by omega,by omega,Or.inr rfl⟩,?_,?_,?_⟩
  · simp only [join, X, Y, Prod.mk.injEq]; omega
  · simp [join, Z, Nat.two_mul]
  · simp only [join, X, Z]
    exact leftStop (by omega) (by omega) (by omega)
  · simp only [join, X, Y, Z, Prod.mk.injEq]; omega

def common (d e : Nat) := 3*e + 2*d
def nextWord (d e : Nat) := common d e + 2*e

/-- The first sum here occurs on a slip containing all three originals. -/
theorem together {d e : Nat} (s : Setup d e) :
    put (e+2*d,2*e) = some (common d e,2*e) ∧
    put (common d e,2*e) = some (common d e,nextWord d e) ∧
    held (common d e,nextWord d e) := by
  obtain ⟨a,b,c,h⟩ := s
  unfold nextWord common
  exact ⟨left (by omega) (by omega) (by omega),
    right (by omega) (by omega) rfl, leftStop (by omega) (by omega) (by omega)⟩

/-- The same number is the second word here. X has yet to join.
    The next addition differs by d. -/
theorem apart {d e : Nat} (s : Setup d e) :
    join (Y d e) (Z d e) = (e,e+d) ∧
    put (e,e+d) = some (2*e+d,e+d) ∧
    put (2*e+d,e+d) = some (2*e+d,common d e) ∧
    put (2*e+d,common d e) = some (nextWord d e+d,common d e) ∧
    held (nextWord d e+d,common d e) := by
  obtain ⟨a,b,c,h⟩ := s
  unfold nextWord common
  refine ⟨?_,left (by omega) h (by omega),right (by omega) (by omega) (by omega),
    left (by omega) (by omega) (by omega),rightStop (by omega) (by omega) (by omega)⟩
  simp only [join, Y, Z, Prod.mk.injEq]; omega

/-- A held guest can fit a table at its larger number. Require enough
    room to build that table from two unequal stopped arms. -/
def Ready (a b : Nat) : Prop :=
  0 < a ∧ 6 < b ∧ a < b ∧ b < 2*a ∧ a % 3 = 0 ∧ b % 3 ≠ 0

theorem seed {d e : Nat} (s : Setup d e) : Ready (common d e) (nextWord d e) := by
  obtain ⟨a,b,c,h⟩ := s
  unfold Ready nextWord common
  omega

/-- The two fresh pieces are supplied. Neither is a table.
    No independent reading of an address is provided by this lemma. -/
theorem arms {a b : Nat} (r : Ready a b) :
    held (3,b-3) ∧ held (b-3,3) ∧
    join (3,b-3) (b-3,3) = (b,b) ∧ Fits (b,b) (a,b) := by
  obtain ⟨p,l,g,t,m,n⟩ := r
  refine ⟨leftStop (by omega) (by omega) rfl, rightStop (by omega) (by omega) rfl,
    ?_,rfl,leftStop p g m,a,g,by omega,Or.inr rfl⟩
  simp only [join, Prod.mk.injEq]; omega

/-- Spending the table and making two actual additions leaves another
    guest of the same kind. -/
theorem again {a b : Nat} (r : Ready a b) :
    JoinAllowed (a,b) (b,b) ∧
    join (a,b) (b,b) = (a+b,2*b) ∧
    put (a+b,2*b) = some (a+3*b,2*b) ∧
    put (a+3*b,2*b) = some (a+3*b,a+5*b) ∧
    Ready (a+3*b) (a+5*b) := by
  have f := (arms r).2.2.2
  obtain ⟨p,l,g,t,m,n⟩ := r
  refine ⟨Or.inr (Or.inr f),?_,left (by omega) (by omega) (by omega),
    right (by omega) (by omega) (by omega),?_⟩
  · simp [join, Nat.two_mul]
  · unfold Ready; omega

/-- An exact next word distinguishes each pair. Its parity need not. -/
theorem next_parity {d e : Nat} (s : Setup d e) :
    nextWord d e < nextWord d e + d ∧
    ((nextWord d e + d) % 2 = nextWord d e % 2 ↔ d % 2 = 0) := by
  obtain ⟨a,b,c,h⟩ := s
  omega

/-- A supply requirement for k more turns. Each entry is the pair of
    physical pieces to be joined before either is offered to the guest.
    This list is an experimenter's order, never a traveller's clock. -/
inductive Supply : Nat → Nat → List (Slip × Slip) → Prop where
  | stop {a b} : Ready a b → Supply a b []
  | more {a b x y rest} (first : Ready a b)
      (make : JoinAllowed x y) (table : join x y = (b,b))
      (serve : JoinAllowed (a,b) (b,b))
      (start : put (join (a,b) (b,b)) = some (a+3*b,2*b))
      (finish : put (a+3*b,2*b) = some (a+3*b,a+5*b))
      (later : Supply (a+3*b) (a+5*b) rest) : Supply a b ((x,y)::rest)

theorem any_length (k : Nat) {a b : Nat} (r : Ready a b) :
    ∃ stock, stock.length = k ∧ Supply a b stock := by
  induction k generalizing a b with
  | zero => exact ⟨[],rfl,.stop r⟩
  | succ k ih =>
    obtain ⟨x,y,t,_⟩ := arms r
    obtain ⟨fit,j,p,q,n⟩ := again r
    obtain ⟨xs,len,h⟩ := ih n
    rw [← j] at p
    exact ⟨((3,b-3),(b-3,3))::xs,by simp [len],.more r (Or.inl ⟨x,y⟩) t fit p q h⟩

/-- Prebuilt tables can all wait on the desk. The current guest
    determines the only usable address. -/
theorem address {a b : Nat} (r : Ready a b) (k : Nat) :
    JoinAllowed (a,b) (k,k) ↔ k = b := by
  constructor
  · rintro (⟨_,h⟩ | h | h)
    · exact (h.1.2.2 rfl).elim
    · exact ((Nat.ne_of_lt r.2.2.1) h.1).elim
    · have e := ((fits_iff _ _).mp h).2.2.1
      simpa [Nat.max_eq_right (Nat.le_of_lt r.2.2.1)] using e.symm
  · rintro rfl
    exact (again r).1

theorem tables_wait (a b : Nat) : ¬ JoinAllowed (a,a) (b,b) := by
  simp [JoinAllowed, Fits, held, Live]

theorem walking {s t : Slip} (m : put s = some t) (k : Nat) :
    ¬ JoinAllowed s (k,k) := by
  have free : ¬ held s := by
    intro h
    simp [put, Receipt.ordinary, h.2] at m
  simp [JoinAllowed, Fits, free, show ¬ held (k,k) by simp [held, Live]]

end Swirl.Relay
