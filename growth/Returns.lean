import Toromi.PhasePair
import Toromi.Sparse
import Toromi.Records

/- A downstream client of Toromi. Each join uses one fresh initial polynomial.
   The outputs are two readings of its full instantaneous derivative. -/
namespace Swirl.Returns
open Toromi Toromi.PhasePair

structure Action where
  value : ℚ
  span : ℚ

def plug (l r : Action) : Action :=
  ⟨l.value + l.span * r.value, l.span * r.span⟩

def field (l r : Action) : Poly :=
  pair ex (cosY (4*r.value)) ++ pair ⟨3,0,0⟩ (cosY (4*r.span)) ++
  pair ey (sinZ l.span) ++ pair sumKey (cosZ l.value)

def read (a : Poly) : Action :=
  ⟨-(coeff a sumKey).z.re, -(coeff a ⟨3,1,0⟩).z.re⟩

def join (l r : Action) : Action := read (rhs 1 (field l r))

private theorem empty_coeff (k : Wave) : coeff [] k = .zero := rfl

set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

/-- Reduce the keys first, keeping every ordered product at each receiver. -/
theorem join_eq (l r : Action) : join l r = plug l r := by
  simp only [join, read, rhs, coeff_compact, plug, Action.mk.injEq]
  simp [rhsRaw, add, convolution, project, nonlinear, laplacian, field, pair, ex, ey,
    sumKey, Wave.plus, Wave.neg, Sparse.at_cons, empty_coeff, Wave.mk.injEq,
    List.flatMap_cons]
  simp [advect, leray, Wave.origin, Wave.sq, cosY, sinZ, cosZ, Vec.mul, Vec.plus,
    Vec.zero, Vec.scale, dotK, longitudinal, Gaussian.zero, Gaussian.plus,
    Gaussian.scale, Gaussian.times, Wave.mk.injEq]
  constructor <;> ring

theorem associative (l r s : Action) : join (join l r) s = join l (join r s) := by
  simp only [join_eq, plug, Action.mk.injEq]
  constructor <;> ring

def digit (a : ℕ) : Action := ⟨2/2^a, -1/2^a⟩

def partner (split : Bool) : Action :=
  if split then join (digit 1) (digit 1) else digit 2

def returned (b : Bool) := join (digit 2) (partner b)

abbrev Record := ℚ × List (Wave × ℚ × ℚ × ℚ)

/-- At every signed key in either polynomial, give the energy, its time
    derivative, and half the squared norm of the acceleration coefficient. -/
def receipt (b : Bool) : Record :=
  let u := field (digit 2) (partner b)
  let a := rhs 1 u
  ((returned b).value, (keys (add u a)).map fun k =>
    (k, energyAt u k, (dot (coeff u k).conj (coeff a k)).re, energyAt a k))

theorem same_receipt : receipt false = receipt true := by
  simp only [receipt, returned, partner, join_eq]
  decide +kernel

theorem one_more :
    (join (returned false) (digit 2)).value = 13/32 ∧
    (join (returned true) (digit 2)).value = 11/32 := by
  simp only [returned, partner, join_eq]
  decide +kernel

/-- The enlarged record still admits two different next values. -/
theorem no_reader :
    ¬ ∃ f : Record → Unit → Records.Verdict ℚ,
      ∀ b ∈ [false, true], ∀ q, f (receipt b) q =
        .value (join (returned b) (digit 2)).value := by
  intro h
  have agree := (Records.decoder_iff_same_answers [false, true] receipt
    (fun b (_ : Unit) => (join (returned b) (digit 2)).value)).mp h
  have e := agree false (by simp) true (by simp) same_receipt ()
  rw [one_more.1, one_more.2] at e
  exact (by decide +kernel : (13 : ℚ)/32 ≠ 11/32) e

/-- In order of composition, f,g are the old faces and a,b indicate Eve.
    One place of the old register is the unit of length. -/
def offset (f g a : Bool) : ℤ :=
  (if f == g then 1 else -1) * (if a then 6 else 10)

theorem increment (v unit : ℚ) (f g a b : Bool) :
    let parent : Action := ⟨v, if f == g then unit else -unit⟩
    let next := join parent (join (partner (!a)) (partner (!b)))
    next.value = v + unit * (offset f g a : ℚ) / 16 ∧
    next.span = if (f ^^ a) == (g ^^ b) then unit / 16 else -unit / 16 := by
  simp only [partner, join_eq, plug, digit]
  cases f <;> cases g <;> cases a <;> cases b <;>
    norm_num [offset] <;> constructor <;> ring

/-- The reply selects the next order and locates two different ends of the trip.
    Each keeper uses only the reply and the visitor at that keeper's own door. -/
theorem two_ends (p : ℤ) (f g a b : Bool) :
    let reply := (f ^^ a) == g
    (16*p + offset f g a) % 16 = (if reply then 10 else 6) ∧
    (a == reply) = (f ^^ g) ∧
    (b == reply) = ((f ^^ a) ^^ (g ^^ b)) := by
  cases f <;> cases g <;> cases a <;> cases b <;> simp [offset]

#print axioms join_eq
#print axioms no_reader
#print axioms increment
#print axioms two_ends
end Swirl.Returns
