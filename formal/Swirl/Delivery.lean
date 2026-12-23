import Swirl.Inherited

namespace Swirl.Delivery
open Reach Receipt

/-- The work bit identifies Y only for the investigator. -/
def originals : Stock :=
  [⟨(6,7),false,false⟩, ⟨(4,3),true,false⟩, ⟨(6,10),false,false⟩]

def arms : Stock := [⟨(21,35),false,true⟩, ⟨(35,21),false,true⟩]

def prejoined : Stock := originals ++ [⟨(56,56),false,true⟩]

def openArms : Stock := originals ++ arms

def hasTable (s : Stock) : Bool := s.any fun p => p.slip == (56,56)

def view (s : Stock) : List (Slip × Bool) := s.map fun p => (p.slip,p.work)

structure Row where
  words : List Nat
  stock : List (Slip × Bool)
  table : Bool
  deriving DecidableEq, Repr

/-- A child with fuel exhausted but an enabled move fails the whole
    census. A target word is a deliberate earliest cut. -/
def census (s : Stock) (words : List Nat) (seen : Bool)
    (target : Option Nat) : Nat → Option (List Row)
  | 0 =>
    if (target.isSome && words.getLast? == target) || (actions s).isEmpty then
      some [⟨words,view s,seen || hasTable s⟩]
    else none
  | k+1 =>
    let seen := seen || hasTable s
    let done := target.isSome && words.getLast? == target
    if done || (actions s).isEmpty then some [⟨words,view s,seen⟩]
    else do
      let rows ← (actions s).mapM fun (w,t) => census t (words ++ w.toList) seen target k
      return rows.flatten

theorem bare :
    census originals [] false none 10 = some [
      ⟨[36,56],[((36,56),true)],false⟩,
      ⟨[36,56],[((36,56),true)],false⟩,
      ⟨[23,36,59,108,173],[((173,108),true)],false⟩] := by decide

theorem bare_first_36 :
    census originals [] false (some 36) 10 = some [
      ⟨[36],[((36,20),true)],false⟩,
      ⟨[36],[((36,20),true)],false⟩,
      ⟨[23,36],[((6,7),false),((23,36),true)],false⟩] := by decide

theorem arms_make_table :
    actions arms = [(none,[⟨(56,56),false,true⟩])] := by rfl

theorem assembled :
    census prejoined [] false (some 204) 10 = some [
      ⟨[36,56,204],[((204,112),true)],true⟩,
      ⟨[36,56,204],[((204,112),true)],true⟩,
      ⟨[23,36,59,108,173],[((56,56),false),((173,108),true)],true⟩] := by decide

/-- Follow selected legal edges. The table flag records every visited cut.
    Choice indices belong to the investigator's reconstruction. -/
def follow (s : Stock) (words : List Nat) (seen : Bool) :
    List Nat → Option Row
  | [] => some ⟨words,view s,seen || hasTable s⟩
  | i::rest => do
    let (w,t) ← (actions s)[i]?
    follow t (words ++ w.toList) (seen || hasTable s) rest

theorem bypass :
    follow openArms [] false [0,2,1,1,1,0,0] =
      some ⟨[36,56,204],[((204,112),true)],false⟩ := by decide

theorem table_route :
    follow openArms [] false [9,0,0,0,0,0,0] =
      some ⟨[36,56,204],[((204,112),true)],true⟩ := by decide

theorem missing_y :
    follow openArms [] false [2,5,1,2,0] =
      some ⟨[125,204],[((4,3),true),((131,204),false)],false⟩ := by decide

theorem bypass_next :
    follow openArms [] false [0,2,1,1,1,0,0,0] =
      some ⟨[36,56,204,316],[((204,316),true)],false⟩ := by decide

theorem table_next :
    follow openArms [] false [9,0,0,0,0,0,0,0] =
      some ⟨[36,56,204,316],[((204,316),true)],true⟩ := by decide

theorem missing_y_next :
    follow openArms [] false [2,5,1,2,0,0] =
      some ⟨[125,204,335],[((4,3),true),((335,204),false)],false⟩ := by decide

theorem next_distinguishes :
    ordinary (204,112) = some (false,(204,316)) ∧
    ordinary (131,204) = some (true,(335,204)) ∧
    ordinary (204,316) = none ∧ ordinary (335,204) = none := by decide

theorem missing_y_final :
    follow openArms [] false [2,5,1,2,0,0,0] =
      some ⟨[125,204,335],[((339,207),true)],false⟩ := by decide

/-- Even the full words through the next call together with the returned
    slip fail to distinguish whether the table existed. -/
theorem no_table_reader :
    ¬ ∃ reader : List Nat → List (Slip × Bool) → Bool,
      ∀ choices r, follow openArms [] false choices = some r →
        reader r.words r.stock = r.table := by
  rintro ⟨reader, correct⟩
  have a := correct _ _ bypass_next
  have b := correct _ _ table_next
  rw [a] at b
  contradiction

/-- An index picks the first legal join for the proof. Its result
    identifies the row. Only the marked original Y is tracked to find
    the working slip. The recipient needs no labels to add on it. -/
def printed (i : Nat) : Option (Slip × Slip × Nat × Bool) := do
  let (none,after) ← (actions originals)[i]? | none
  let result ← after.getLast?
  let [row] ← census after [] false (some 36) 10 | none
  let (s,_) ← row.stock.find? (fun p => p.2)
  let n ← MoreZero.say s
  return (result.slip, s, n, !row.stock.any (fun p => p.1 == (6,7)))

theorem printed_rows :
    printed 0 = some ((10,10),(36,20),56,true) ∧
    printed 1 = some ((12,17),(36,20),56,true) ∧
    printed 2 = some ((10,13),(23,36),59,false) := by decide

end Swirl.Delivery
