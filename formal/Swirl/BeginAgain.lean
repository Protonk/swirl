import Swirl.Delivery

namespace Swirl.BeginAgain
open Receipt Spend ThreeHands Reach Delivery

/- We expect no legal predecessor for (8,5). Keeping the slips separate
   should allow a call on either route. We expect the reader and Eve to
   supply (36,56) in silence. The first recipient should matter. -/

theorem no_ordinary_predecessor (s : Slip) (bit : Bool) :
    ordinary s ≠ some (bit,(8,5)) := by
  rcases s with ⟨a,b⟩
  simp only [ordinary]
  split
  · simp
  · rename_i h
    simp only [move]
    split
    · rename_i hab
      intro e
      simp at e
      rw [Nat.min_eq_left (Nat.le_of_lt hab)] at h
      omega
    · split
      · intro e
        simp at e
        omega
      · simp

private theorem held_lower {s : Slip} (h : held s) :
    3 ≤ s.1 ∧ 3 ≤ s.2 := by
  obtain ⟨⟨ha,hb,_⟩, hm⟩ := h
  by_cases hle : s.1 ≤ s.2
  · rw [Nat.min_eq_left hle] at hm
    omega
  · rw [Nat.min_eq_right (by omega : s.2 ≤ s.1)] at hm
    omega

private theorem table_lower {s t : Slip} (h : Fits s t) :
    (3 ≤ s.1 ∧ 3 ≤ s.2) ∧ (3 ≤ t.1 ∧ 3 ≤ t.2) := by
  obtain ⟨same,hheld,guest⟩ := h
  have lower := held_lower hheld
  have mx := guestAt_max guest
  have le := Nat.le_max_left t.1 t.2
  omega

theorem no_join_predecessor {s t : Slip} (h : JoinAllowed s t) :
    join s t ≠ (8,5) := by
  have lower : 3 ≤ s.2 ∧ 3 ≤ t.2 := by
    rcases h with h | h | h
    · exact ⟨(held_lower h.1).2,(held_lower h.2).2⟩
    · exact ⟨(table_lower h).1.2,(table_lower h).2.2⟩
    · exact ⟨(table_lower h).2.2,(table_lower h).1.2⟩
  intro eq
  have e := congrArg Prod.snd eq
  simp [join] at e
  omega

/-- Alice hands over the slip she holds at the first stop after 36.
    The other papers stay with her. -/
def loose (s : Slip) : Stock := ⟨s,true,false⟩ :: arms

theorem loose_first :
    follow (loose (36,56)) [] false [0,0,0] =
      some ⟨[204],[((204,112),true)],false⟩ := by decide

theorem loose_second :
    follow (loose (59,36)) [] false [0,0] =
      some ⟨[151],[((35,21),false),((80,151),true)],false⟩ := by decide

theorem table_fail :
    ¬ JoinAllowed (56,56) (6,7) ∧
    ¬ JoinAllowed (56,56) (59,36) ∧
    ¬ JoinAllowed (56,56) (173,108) := by
  simp [JoinAllowed, fits_iff, held, Live]

def travellers : Stock :=
  [⟨(8,5),false,false⟩,⟨(15,7),false,false⟩,⟨(56,56),false,true⟩]

theorem travellers_stop :
    follow travellers [] false [0,0,0,0,0] =
      some ⟨[13,21,34,22],[((56,56),false),((36,56),false)],true⟩ := by decide

theorem travellers_pay :
    follow travellers [] false [0,0,0,0,0,0,0,0] =
      some ⟨[13,21,34,22,204,316],[((204,316),false)],true⟩ := by decide

theorem travellers_end :
    ordinary (204,316) = none := by decide

/-- The failed prejoined delivery ends with exactly the old two slips. -/
theorem old_desk :
    follow prejoined [] false [2,0,0,0,0,0,0] =
      some ⟨[23,36,59,108,173],[((56,56),false),((173,108),true)],true⟩ := by decide

def recipients : Stock :=
  [⟨(56,56),false,true⟩,⟨(173,108),true,false⟩,⟨(36,56),false,false⟩]

/-- The recipient is chosen by the first legal contact. In this order
    Alice's call leaves the old table still on the desk. -/
theorem alice_receives :
    follow recipients [] false [1,0] =
      some ⟨[373],[((56,56),false),((209,373),true)],true⟩ := by decide

/-- The table receives the new slip first, does two additions, and then
    passes the stopped result to Alice. -/
theorem table_then_alice :
    follow recipients [] false [0,0,0,0,0] =
      some ⟨[204,316,801],[((801,424),true)],true⟩ := by decide

end Swirl.BeginAgain
