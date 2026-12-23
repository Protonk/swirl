import Swirl.MoreZero

namespace Swirl.Complement
open Receipt Spend ThreeHands MoreZero

/- Prediction before testing. Either first payment buys the third zero
   when the other spare is separately available. A mistaken first join
   needs one additional join and consumes the other spare. I expect its
   third-zero successor to hold, while the direct successor has one
   unassisted move left. A small held visitor may exploit that hold.
   The number of elapsed operations is a different question from the
   number of actual spoken words. -/

/-- The local outcome of obtaining one new word. The reader gets only
    that word's parity. The rest is material available to the player. -/
structure Finish where
  word : Nat
  slip : Slip
  spare : Option Slip
  deriving DecidableEq, Repr

def Finish.stock (f : Finish) : List Slip := f.slip :: f.spare.toList

/-- One join is tried first. A second join is used only when the first
    leaves the slip held, and consumes the other actual spare. -/
def complete (o b : Bool) : Option Finish := do
  let s ← result o
  let t := join s (offer b)
  if min t.1 t.2 % 3 = 0 then
    let u := join t (offer (!b))
    let (_, v) ← ordinary u
    return ⟨mass u, v, none⟩
  else
    let (_, v) ← ordinary t
    return ⟨mass t, v, some (offer (!b))⟩

/-- Ask for another ordinary move on the actual successor, spending no
    further material. No observation is made from a failed attempt. -/
def Finish.next (f : Finish) : Option (Nat × Slip) :=
  (ordinary f.slip).map fun (_, t) => (mass f.slip, t)

theorem rows :
    complete true true = some ⟨4608, (2803,4608), some (5,3)⟩ ∧
    complete true false = some ⟨4616, (2808,4616), none⟩ ∧
    complete false true = some ⟨4526, (4526,2718), none⟩ ∧
    complete false false = some ⟨4518, (4518,2713), some (3,5)⟩ := by decide

theorem next_rows :
    (complete true true).bind Finish.next = some (7411,(7411,4608)) ∧
    (complete true false).bind Finish.next = none ∧
    (complete false true).bind Finish.next = none ∧
    (complete false false).bind Finish.next = some (7231,(4518,7231)) := by decide

/-- After this extra word the direct successor holds as well. -/
theorem next_stops : held (7411,4608) ∧ held (4518,7231) ∧
    ordinary (7411,4608) = none ∧ ordinary (4518,7231) = none := by
  simp [held, Live, ordinary]

private theorem direct {s p q t : Slip}
    (h : JoinAllowed s p) (free : ¬ held (join s p))
    (m : move (join s p) = some t) :
    LegalRun 500 [s,p,q] [t,q] (use 500 s p) [mass (join s p)] :=
  .meet (List.Perm.refl _) h (.walk (List.Perm.refl _) free m (.stop _))

private theorem repair {s p q t : Slip}
    (h : JoinAllowed s p) (h' : JoinAllowed (join s p) q)
    (free : ¬ held (join (join s p) q)) (m : move (join (join s p) q) = some t) :
    LegalRun 500 [s,p,q] [t] (use 500 s p + use 500 (join s p) q)
      [mass (join (join s p) q)] :=
  -- Each join consumes its inputs. Neither join uses the table at 500.
  .meet (List.Perm.refl _) h
    (.meet (List.Perm.refl _) h' (.walk (List.Perm.refl _) free m (.stop _)))

/-- The completed outcomes spend real occurrences under the existing
    game rules. A single new ordinary move is made in every row.
    The decrease in stock size counts the joins in these runs. -/
theorem legal (o b : Bool) :
    ∃ s f, result o = some s ∧ complete o b = some f ∧
      LegalRun 500 [s, offer b, offer (!b)] f.stock 0 [f.word] ∧
      f.word % 2 = 0 ∧
      f.stock.length = (if o = b then 2 else 1) := by
  cases o <;> cases b
  · refine ⟨(1800,2710), ⟨4518,(4518,2713),some (3,5)⟩, rfl, rfl, ?_, rfl, rfl⟩
    exact direct (by simp [JoinAllowed, held, Live, offer])
      (by simp [held, Live, join, offer]) (by decide)
  · refine ⟨(1800,2710), ⟨4526,(4526,2718),none⟩, rfl, rfl, ?_, rfl, rfl⟩
    exact repair (by simp [JoinAllowed, held, Live, offer])
      (by simp [JoinAllowed, held, Live, join, offer])
      (by simp [held, Live, join, offer]) (by decide)
  · refine ⟨(2800,1800), ⟨4616,(2808,4616),none⟩, rfl, rfl, ?_, rfl, rfl⟩
    exact repair (by simp [JoinAllowed, held, Live, offer])
      (by simp [JoinAllowed, held, Live, join, offer])
      (by simp [held, Live, join, offer]) (by decide)
  · refine ⟨(2800,1800), ⟨4608,(2803,4608),some (5,3)⟩, rfl, rfl, ?_, rfl, rfl⟩
    exact direct (by simp [JoinAllowed, held, Live, offer])
      (by simp [held, Live, join, offer]) (by decide)

/-- All four rows project to the same three bits, irrespective of first
    payment. No elapsed time or retained material enters this projection. -/
def observed (o b : Bool) : Option (Bool × Bool × Bool) := do
  let (x,y) ← readMarks o
  let f ← complete o b
  return (x,y,f.word % 2 == 1)

theorem observed_zero (o b : Bool) : observed o b = some (false,false,false) := by
  cases o <;> cases b <;> decide

/-- Given a completed row, the extra payment and loss of an immediate
    unassisted move are consequences of the mistaken first join. Neither
    means the original third zero was a different ordinary move count. -/
theorem opportunity (o b : Bool) {f : Finish} (h : complete o b = some f) :
    (f.spare = some (offer (!b)) ↔ o = b) ∧
    (f.next.isSome = true ↔ o = b) ∧
    (held f.slip ↔ o ≠ b) := by
  cases o <;> cases b <;>
    simp only [rows.1, rows.2.1, rows.2.2.1, rows.2.2.2, Option.some.injEq] at h <;>
    subst f <;> simp [Finish.next, ordinary, held, Live, move, mark, offer]

/-- Even knowing which spare was sent first, the three-bit record cannot
    resolve whether a successor can make another unassisted move. -/
theorem no_next_reader :
    ¬ ∃ guess : Bool → Bool × Bool × Bool → Bool,
      ∀ o b f bits, complete o b = some f → observed o b = some bits →
        guess b bits = f.next.isSome := by
  rintro ⟨guess, works⟩
  have a := works true true ⟨4608,(2803,4608),some (5,3)⟩
    (false,false,false) rows.1 (observed_zero true true)
  have c := works false true ⟨4526,(4526,2718),none⟩
    (false,false,false) rows.2.2.1 (observed_zero false true)
  have at' : guess true (false,false,false) = true := a
  have cf : guess true (false,false,false) = false := c
  exact Bool.noConfusion (at'.symm.trans cf)

theorem held_mass {s : Slip} (h : held s) : 7 ≤ mass s := by
  rcases h with ⟨⟨ha,hb,neq⟩,hmod⟩
  unfold mass
  by_cases hlt : s.1 ≤ s.2
  · rw [Nat.min_eq_left hlt] at hmod
    omega
  · rw [Nat.min_eq_right (by omega)] at hmod
    omega

/-- Fix the outsider using only the already chosen first payment. Its
    orientation stays the same across the two hidden preparations. -/
def visitor (b : Bool) : Slip := if b then (3,4) else (4,3)

/-- The smallest positive held outsider weighs seven. It can use the
    repaired row's stopped successor to make a word. It cannot join the
    direct successor. No new side mark determines this outsider. -/
theorem outsider :
    held (3,4) ∧ held (4,3) ∧
    ¬ JoinAllowed (2803,4608) (3,4) ∧
    ¬ JoinAllowed (4518,2713) (4,3) ∧
    JoinAllowed (2808,4616) (4,3) ∧
    ordinary (join (2808,4616) (4,3)) = some (true,(7431,4619)) ∧
    JoinAllowed (4526,2718) (3,4) ∧
    ordinary (join (4526,2718) (3,4)) = some (true,(4529,7251)) := by
  simp [JoinAllowed, Fits, held, Live, ordinary, move, mark, join]

theorem visitor_opportunity (o b : Bool) {f : Finish} (h : complete o b = some f) :
    held (visitor b) ∧ mass (visitor b) = 7 ∧
    (JoinAllowed f.slip (visitor b) ↔ o ≠ b) ∧
    (o ≠ b → ∃ t, ordinary (join f.slip (visitor b)) = some (true,t)) := by
  cases o <;> cases b <;>
    simp only [rows.1, rows.2.1, rows.2.2.1, rows.2.2.2, Option.some.injEq] at h <;>
    subst f <;> simp [visitor, mass, JoinAllowed, Fits, held, Live, ordinary, join, move, mark]

/-- Before the second spare is spent, an outsider can instead use the
    wrong first join itself. The smaller visitor buys an odd word, not
    the even one promised in the original commission. -/
theorem earlier_outsider :
    JoinAllowed (2805,1803) (3,4) ∧
    ordinary (join (2805,1803) (3,4)) = some (true,(2808,4615)) ∧
    JoinAllowed (1803,2715) (4,3) ∧
    ordinary (join (1803,2715) (4,3)) = some (true,(4525,2718)) := by
  simp [JoinAllowed, held, Live, ordinary, move, mark, join]

end Swirl.Complement
