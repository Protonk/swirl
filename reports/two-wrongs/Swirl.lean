-- Count on the lifted walk, on an arbitrary card stream, and on the six C,B slips.
namespace Swirl

def pegs (start held finish distance : Nat) : Prop :=
  start + distance ≤ held ∧ held + distance ≤ finish

def strictPegs (start held finish distance : Nat) : Prop :=
  start + distance < held ∧ held + distance < finish

theorem paid (s x y : Nat) (total : x + y = 28) :
    pegs s (s+x) (s+x+y) 14 ↔ x = 14 := by
  unfold pegs
  omega

theorem integerMask (s h f : Nat) : pegs s h f 14 ↔ strictPegs s h f 13 := by
  unfold pegs strictPegs
  omega

abbrev Tape := Nat → Bool

def lamp (x : Tape) (i : Nat) := x i ^^ x (i+1)

def penny (f : Tape) : Nat → Bool
  | 0 => false
  | n+1 => penny f n ^^ f n

def deal (k : Nat) (x : Tape) (i : Nat) := penny (lamp x) (k+i)

theorem face (x : Tape) (n : Nat) : penny (lamp x) n = (x 0 ^^ x n) := by
  induction n with
  | zero => simp [penny]
  | succ n ih =>
    rw [penny, ih, lamp]
    cases x 0 <;> cases x n <;> cases x (n+1) <;> rfl

theorem shift (k : Nat) (x : Tape) (i : Nat) : lamp (deal k x) i = lamp x (k+i) := by
  unfold lamp deal
  rw [face, face, ← Nat.add_assoc]
  cases x 0 <;> cases x (k+i) <;> cases x (k+i+1) <;> rfl

theorem twoDeals (x : Tape) (i : Nat) :
    lamp (deal 3 (deal 1 x)) i = lamp (deal 2 (deal 2 x)) i := by
  rw [shift, shift, shift, shift]
  simp only [← Nat.add_assoc]

-- Symbols used off A. The two senders are read in slip order CB0 through CC2.
abbrev Wire := Fin 5
abbrev Clock := Wire → Bool × Bool

def h : List Wire := [3,3,4,2,2,2]
def t : List Wire := [4,4,4,2,2,3]
def readH : Clock := fun i => (i == 2, i == 3)
def readT : Clock := fun i => (i == 2 || i == 3, i == 2)
def swap (i : Wire) : Wire := if i == 2 then 3 else if i == 3 then 2 else i

theorem sameDecoder : ∀ i : Wire, readT (swap (swap i)) = readT i := by decide

-- Both, One alone, Two alone, neither. Natural weights count copies of a book.
abbrev Row := Nat × Nat × Nat × Nat

def row (send : List Wire) (read : Clock) : Row :=
  let slips := send.map read
  (slips.count (true,true), slips.count (true,false),
   slips.count (false,true), slips.count (false,false))

def inProportion (r s u v : Row) (a b c d : Nat) : Prop :=
  let n := a+b+c+d
  a*r.1 + b*s.1 + c*u.1 + d*v.1 = n ∧
  a*r.2.1 + b*s.2.1 + c*u.2.1 + d*v.2.1 = n*2 ∧
  a*r.2.2.1 + b*s.2.2.1 + c*u.2.2.1 + d*v.2.2.1 = n ∧
  a*r.2.2.2 + b*s.2.2.2 + c*u.2.2.2 + d*v.2.2.2 = n*2

def book (p inv : Wire → Wire) :=
  inProportion (row h readH) (row (t.map p) (readT ∘ inv))
          (row h (readT ∘ inv)) (row (t.map p) readH)

theorem original (a b c d : Nat) :
    book id id a b c d ↔ a = b ∧ c = 0 ∧ d = 0 := by
  change inProportion (0,3,2,1) (2,1,0,3) (3,2,0,1) (0,2,1,3) a b c d ↔ _
  simp only [inProportion]
  omega

theorem renamed (a b c d : Nat) :
    book swap swap a b c d ↔ a = b ∧ c = d := by
  change inProportion (0,3,2,1) (2,1,0,3) (2,3,0,1) (0,1,2,3) a b c d ↔ _
  simp only [inProportion]
  omega

end Swirl
