import Swirl.OpenDesk

namespace Swirl.TurnDesk
open Vacancy Room Carry

/- Prediction. Reversing every paper together preserves the two
   physical places and their observations. Reversing just one paper
   need not preserve the side comparison. -/

def papers (p : Places) : Places := (p.1.map mirror,p.2.map mirror)
def result (r : Result) : Result := (papers r.1,r.2.map mirror)
def crossed (r : Nat × Places) : Nat × Places := (r.1,papers r.2)

theorem high_mirror (s : Slip) : high (mirror s) = high s := by
  simp [high,mirror,Nat.max_comm]

theorem join_mirror (a b : Slip) :
    join (mirror a) (mirror b) = mirror (join a b) := rfl

theorem side_mirror {s : Slip} (ne : s.1 ≠ s.2) :
    Side.writtenLeft (mirror s) = !Side.writtenLeft s := by
  rcases s with ⟨a,b⟩
  simp at ne
  by_cases h : a < b
  · simp [Side.writtenLeft,mirror,h,show ¬b<a by omega]
  · simp [Side.writtenLeft,mirror,h,show b<a by omega]

theorem accepts_mirror {a b : Slip} (ha : a.1 ≠ a.2) (hb : b.1 ≠ b.2) :
    Side.accepts (mirror a) (mirror b) = Side.accepts a b := by
  simp only [Side.accepts, high_mirror, side_mirror ha, side_mirror hb]
  cases Side.writtenLeft a <;> cases Side.writtenLeft b <;> rfl

theorem knocks_mirror (x y : Nat) (s : Slip) :
    Knock.knocks x y (mirror s) = Knock.knocks x y s := by
  simp only [Knock.knocks,high_mirror]
  simp [mirror,Nat.add_comm]

/-- Only the left-alone case needs a genuine unequal resident.
    Positive visitor papers either fail to move or return a live
    successor. These are invariants of the actual desk. -/
theorem offer (p : Places) (s : Slip) (ps : Positive s)
    (left : ∀ a, p = (some a,none) → a.1 ≠ a.2) :
    OpenDesk.offer (papers p) (mirror s) = (OpenDesk.offer p s).map result := by
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> simp [papers,OpenDesk.offer]
  · rename_i a
    have ha := left a rfl
    rw [mirror_move]
    cases m : move s with
    | none => simp
    | some t =>
      have ht := (guestAt_live (positive_move_at ps.1 ps.2 m)).2.2
      cases k : Side.accepts a t <;>
        simp [accepts_mirror ha ht,k,result,papers,full]
  · rename_i a b
    rw [mirror_move]
    cases m : move s with
    | none => simp
    | some t =>
      cases k : Knock.knocks (high a) (high b) s <;>
        simp [high_mirror,knocks_mirror,k,result,papers,join_mirror]

theorem across (p : Places) :
    Room.across (papers p) = (Room.across p).map crossed := by
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> simp [papers,Room.across,transfer]
  rename_i s
  rw [mirror_move]
  cases m : move s <;> simp [crossed,papers,mirror,Nat.add_comm]

/-- A single visitor reversal changes admission at a real vacancy,
    even though its word is unchanged. -/
theorem solo :
    OpenDesk.offer (some (47,76),none) (55,34) =
      some (full (47,76) (55,89),none) ∧
    OpenDesk.offer (some (47,76),none) (34,55) =
      some ((some (47,76),none),some (89,55)) := by constructor <;> rfl

end Swirl.TurnDesk
