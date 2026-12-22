import Swirl.Meeting

namespace Swirl.Meeting

/-- For a legal opposite arrival, a moving first Thirteen release will
    call the old table on its second move precisely if the gate is open.
    Otherwise its second word has already passed the table. This is an
    arithmetic statement about a single slip, independent of scheduling. -/
theorem thirteen_first_second_word {e y : Nat} {after : Slip}
    (hy : y < e) (he : e < y+y)
    (hm : move (e-y, y+y-e) = some after) :
    (thirteenGate e y = true ↔ after.1 + after.2 = e) ∧
    (thirteenGate e y = false → e < after.1 + after.2) := by
  have hpos : 0 < y+y-e := by omega
  have hsum : e-y+(y+y-e) = y := by omega
  by_cases hlt : e-y < y+y-e
  · have hngt : ¬ y+y-e < e-y := by omega
    simp [move, hlt, hsum] at hm
    subst after
    simp [thirteenGate, hpos, hngt] <;> omega
  · by_cases hgt : y+y-e < e-y
    · simp [move, hlt, hgt, hsum] at hm
      subst after
      simp [thirteenGate, hpos, hgt] <;> omega
    · simp [move, hlt, hgt] at hm

end Swirl.Meeting
