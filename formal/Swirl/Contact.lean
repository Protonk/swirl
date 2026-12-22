import Std

/- The apparatus supplies a meeting, a ruler interval and the local clock
   at the end of a call. The player keeps just the occurrence of a contact. -/
namespace Swirl.Contact

def admits (word tick lower upper index : Nat) : Bool :=
  decide (lower < word ∧ word < upper ∧ word + word = lower + upper ∧
          index % 6 = tick % 6)

theorem midpoint (word tick lower upper index : Nat) :
    admits word tick lower upper index = true ↔
    lower < word ∧ word < upper ∧ word - lower = upper - word ∧
    index % 6 = tick % 6 := by
  simp [admits]
  omega

structure Visit where
  word : Nat
  lower : Nat
  upper : Nat
  index : Nat

def heard (tick : Nat) : Option Visit → Bool
  | none => false
  | some v => admits v.word tick v.lower v.upper v.index

def receiver (record : List (Nat × Option Visit)) : Bool :=
  record.foldl (fun saved p => saved || heard p.1 p.2) false

theorem append (r : List (Nat × Option Visit)) (k : Nat) (v : Option Visit) :
    receiver (r ++ [(k,v)]) = (receiver r || heard k v) := by
  simp [receiver, List.foldl_append]

theorem silence (r : List (Nat × Option Visit)) (k : Nat) :
    receiver (r ++ [(k,none)]) = receiver r := by
  simp [append, heard]

theorem retained {r : List (Nat × Option Visit)} (h : receiver r = true)
    (k : Nat) (v : Option Visit) : receiver (r ++ [(k,v)]) = true := by
  simp [append, h]

end Swirl.Contact
