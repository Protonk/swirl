import Swirl.Together

/- The two travellers may each take one extra step. The builder
   fixes lengths before either arrives. No signal accompanies a step. -/
namespace Swirl.Detour
open Room OnRoad Together

/-- Coefficients of the initial gap and the lower entry. -/
def weights : Nat → Nat × Nat
  | 0 => (1,0)
  | n+1 =>
    let w := weights n
    (w.2,w.1+w.2)

theorem linear (n a b : Nat) :
    nextGap n a b = (weights n).1 * a + (weights n).2 * b := by
  induction n generalizing a b with
  | zero => simp [weights,nextGap]
  | succ n ih =>
    rw [nextGap,ih]
    simp only [weights,Nat.add_mul,Nat.mul_add]
    omega

def height (n : Nat) := (weights n).1 + (weights n).2
def offset (n x : Nat) := (weights n).1 * x

theorem multiple {n x m : Nat} {s : Slip} (h : gap s + x = low s)
    (div : height n % m = 0) :
    (nextGap n (gap s) (low s) + offset n x) % m = 0 := by
  have eq : nextGap n (gap s) (low s) + offset n x = height n * low s := by
    simp only [height,offset,linear,← h,Nat.add_mul,Nat.mul_add]
    omega
  rw [eq,Nat.mul_mod,div]
  simp

/-- Test four pairs of small marks. The modulus belongs to the proof. -/
def separates (i j m : Nat) : Bool :=
  let diff := fun x y => offset i x % m != offset j y % m
  height i % m == 0 && height j % m == 0 &&
    diff 3 3 && diff 3 5 && diff 5 3 && diff 5 5

theorem apart {a b : Slip} (ha : Traveller a) (hb : Traveller b) (i j m : Nat)
    (ok : separates i j m = true) : Works a b i j := by
  apply different ha.1 hb.1
  intro eq
  simp only [separates,Bool.and_eq_true,beq_iff_eq,bne_iff_ne] at ok
  obtain ⟨⟨⟨⟨⟨di,dj⟩,d33⟩,d35⟩,d53⟩,d55⟩ := ok
  have impossible (x y : Nat) (hx : gap a + x = low a) (hy : gap b + y = low b)
      (h : offset i x % m ≠ offset j y % m) : False := by
    have left := multiple hx di
    have right := multiple hy dj
    rw [← eq] at right
    let g := nextGap i (gap a) (low a)
    apply h
    calc
      _ = (offset i x + (g + offset j y)) % m := by
        rw [Nat.add_mod (offset i x),right]; simp
      _ = (offset j y + (g + offset i x)) % m := by
        rw [Nat.add_comm g, Nat.add_left_comm, Nat.add_comm (offset i x)]
      _ = _ := by rw [Nat.add_mod (offset j y),left]; simp
  rcases ha.2 with h|h <;> rcases hb.2 with k|k
  · exact impossible 3 3 h k d33
  · exact impossible 3 5 h k d35
  · exact impossible 5 3 h k d53
  · exact impossible 5 5 h k d55

theorem first {a b : Slip} (ha : Traveller a) (hb : Traveller b) :
    Works a b 34 41 ∧ Works a b 35 41 :=
  ⟨apart ha hb 34 41 13 (by decide), apart ha hb 35 41 8 (by decide)⟩

theorem either {a b : Slip} (ha : Traveller a) (hb : Traveller b) :
    Works a b 83 118 ∧ Works a b 84 118 ∧ Works a b 83 119 :=
  ⟨apart ha hb 83 118 13 (by decide), apart ha hb 84 118 1597 (by decide),
   apart ha hb 83 119 144 (by decide)⟩

theorem independent {a b : Slip} (ha : Traveller a) (hb : Traveller b) :
    Works a b 174 999 ∧ Works a b 175 999 ∧
    Works a b 174 1000 ∧ Works a b 175 1000 :=
  ⟨apart ha hb 174 999 75025 (by decide +kernel), apart ha hb 175 999 21 (by decide +kernel),
   apart ha hb 174 1000 13 (by decide +kernel), apart ha hb 175 1000 89 (by decide +kernel)⟩

end Swirl.Detour
