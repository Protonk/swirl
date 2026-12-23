import Swirl.Slip

namespace Swirl.ThreeHands

/- Prediction: the mirror first holds take three moves, the visitor two.
The mirror pair alone makes a quiet table. Unrestricted joining of
held operands gives the same eventual columns without that table. -/

def held (s : Slip) : Prop := Live s ∧ min s.1 s.2 % 3 = 0

def quiet (s : Slip) : Prop := s.1 = s.2

theorem prefixes :
    ¬ held (8,5) ∧ move (8,5) = some (8,13) ∧
    ¬ held (8,13) ∧ move (8,13) = some (21,13) ∧
    ¬ held (21,13) ∧ move (21,13) = some (21,34) ∧ held (21,34) ∧
    ¬ held (5,8) ∧ move (5,8) = some (13,8) ∧
    ¬ held (13,8) ∧ move (13,8) = some (13,21) ∧
    ¬ held (13,21) ∧ move (13,21) = some (34,21) ∧ held (34,21) ∧
    ¬ held (5,25) ∧ move (5,25) = some (30,25) ∧
    ¬ held (30,25) ∧ move (30,25) = some (30,55) ∧ held (30,55) := by
  simp [held, Live, move]

theorem only_balanced :
    quiet (join (21,34) (34,21)) ∧
    ¬ quiet (join (21,34) (30,55)) ∧
    ¬ quiet (join (34,21) (30,55)) := by
  simp [quiet, join]

theorem table_route :
    join (21,34) (34,21) = (55,55) ∧
    GuestAt 55 (30,55) ∧
    join (join (21,34) (34,21)) (30,55) = (85,110) := by
  simp [join, GuestAt]

theorem turned_control :
    ¬ quiet (join (34,21) (34,21)) ∧
    ¬ quiet (join (34,21) (30,55)) := by
  simp [quiet, join]

theorem join_assoc (a b c : Slip) :
    join (join a b) c = join a (join b c) := by
  simp [join, Nat.add_assoc]

theorem free_route :
    join (21,34) (30,55) = (51,89) ∧
    held (51,89) ∧
    join (join (21,34) (30,55)) (34,21) =
      join (join (21,34) (34,21)) (30,55) := by
  simp [join, held, Live]

end Swirl.ThreeHands
