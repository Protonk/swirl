import Swirl.Slip

namespace Swirl.Agnesi

/- Prediction: stronger call's twice-moved gap exceeds the once-moved
   gap even if the two first calls tie. Therefore opposite placements
   cannot produce equal columns, and the next two calls reveal whether
   the maxima were aligned. -/

def word (s : Slip) : Nat := s.1+s.2
def gap (s : Slip) : Nat := max s.1 s.2 - min s.1 s.2
def aligned (s t : Slip) : Prop :=
  (s.1 > s.2 ∧ t.1 > t.2) ∨ (s.1 < s.2 ∧ t.1 < t.2)

theorem moved {s t : Slip} (hp : Positive s) (h : move s = some t) :
    Positive t ∧ max t.1 t.2 = word s ∧
    gap t = min s.1 s.2 ∧ min t.1 t.2 = max s.1 s.2 := by
  rcases s with ⟨a,b⟩
  by_cases hab : a < b
  · simp [move, hab] at h
    subst t
    simp [Positive, word, gap, Nat.max_eq_right (Nat.le_of_lt hab),
      Nat.min_eq_left (Nat.le_of_lt hab)] at hp ⊢
    omega
  · by_cases hba : b < a
    · simp [move, hab, hba] at h
      subst t
      simp [Positive, word, gap, Nat.max_eq_left (Nat.le_of_lt hba),
        Nat.min_eq_right (Nat.le_of_lt hba)] at hp ⊢
      omega
    · simp [move, hab, hba] at h

theorem unequal_of_move {s t : Slip} (h : move s = some t) :
    s.1 ≠ s.2 := by
  intro he
  simp [move, he] at h

theorem gap_order {a b a₁ a₂ b₁ : Slip}
    (ha : Positive a) (hb : Positive b)
    (ha₁ : move a = some a₁) (ha₂ : move a₁ = some a₂)
    (hb₁ : move b = some b₁) (order : word b ≤ word a) :
    gap b₁ < gap a₂ := by
  obtain ⟨hpa, _, _, hmin⟩ := moved ha ha₁
  obtain ⟨_, _, hg, _⟩ := moved hpa ha₂
  obtain ⟨_, _, hl, _⟩ := moved hb hb₁
  have hea := unequal_of_move ha₁
  have heb := unequal_of_move hb₁
  unfold word at order
  rw [hl, hg, hmin]
  omega

theorem joining {s t : Slip} (hp : Positive s) (hq : Positive t)
    (hs : s.1 ≠ s.2) (ht : t.1 ≠ t.2) (hg : gap t < gap s) :
    Positive (join s t) ∧ (join s t).1 ≠ (join s t).2 ∧
    (max (join s t).1 (join s t).2 =
      max s.1 s.2 + max t.1 t.2 ↔ aligned s t) := by
  rcases s with ⟨a,b⟩
  rcases t with ⟨c,d⟩
  by_cases hab : a < b <;> by_cases hcd : c < d
  all_goals simp [Positive, join, aligned, gap] at *
  all_goals omega

theorem two_moves {s : Slip} (hp : Positive s) (hn : s.1 ≠ s.2) :
    ∃ m n, move s = some m ∧ move m = some n := by
  have hl : Live s := ⟨hp.1, hp.2, hn⟩
  obtain ⟨_, m, hm⟩ := (live_iff_positive_movable s).mp hl
  obtain ⟨hp₁, _, hg, _⟩ := moved hp hm
  have hn₁ : m.1 ≠ m.2 := by
    intro he
    simp [gap, he] at hg
    unfold Positive at hp
    omega
  obtain ⟨_, n, h₂⟩ := (live_iff_positive_movable m).mp ⟨hp₁.1, hp₁.2, hn₁⟩
  exact ⟨m,n,hm,h₂⟩

theorem contact {a b a₁ a₂ b₁ m n : Slip}
    (ha : Positive a) (hb : Positive b)
    (ha₁ : move a = some a₁) (ha₂ : move a₁ = some a₂)
    (hb₁ : move b = some b₁) (order : word b ≤ word a)
    (hm : move (join a₂ b₁) = some m)
    (_hn : move m = some n) :
    word m - word (join a₂ b₁) = word a₁ + word b ↔ aligned a₂ b₁ := by
  obtain ⟨hpa, _, _, _⟩ := moved ha ha₁
  obtain ⟨hp₂, hmax₂, hgap₂, _⟩ := moved hpa ha₂
  obtain ⟨hp₁, hmax₁, hgap₁, _⟩ := moved hb hb₁
  have haNe : a₂.1 ≠ a₂.2 := by
    intro he
    simp [gap, he] at hgap₂
    unfold Positive at hpa
    omega
  have hbNe : b₁.1 ≠ b₁.2 := by
    intro he
    simp [gap, he] at hgap₁
    unfold Positive at hb
    omega
  obtain ⟨hj, _, criterion⟩ := joining hp₂ hp₁ haNe hbNe (gap_order ha hb ha₁ ha₂ hb₁ order)
  obtain ⟨_, hword, _, hsmall⟩ := moved hj hm
  have hw : word m - word (join a₂ b₁) = max (join a₂ b₁).1 (join a₂ b₁).2 := by
    unfold word at *
    omega
  rw [hw, ← hmax₂, ← hmax₁]
  exact criterion

/-- The first input is the one selected by the larger-or-tied first
    call. Exchanging the names covers the other selection. -/
theorem protocol {a b : Slip}
    (ha : Positive a) (hb : Positive b)
    (hna : a.1 ≠ a.2) (hnb : b.1 ≠ b.2)
    (order : word b ≤ word a) :
    ∃ a₁ a₂ b₁ m n,
      move a = some a₁ ∧ move a₁ = some a₂ ∧ move b = some b₁ ∧
      move (join a₂ b₁) = some m ∧ move m = some n ∧
      (word m - word (join a₂ b₁) = word a₁ + word b ↔ aligned a₂ b₁) := by
  obtain ⟨a₁,a₂,h₁,h₂⟩ := two_moves ha hna
  obtain ⟨b₁,_,h₃,_⟩ := two_moves hb hnb
  obtain ⟨hpa, _, _, _⟩ := moved ha h₁
  obtain ⟨hp₂, _, hg₂, _⟩ := moved hpa h₂
  obtain ⟨hp₁, _, hg₁, _⟩ := moved hb h₃
  have hn₂ : a₂.1 ≠ a₂.2 := by
    intro he
    simp [gap, he] at hg₂
    unfold Positive at hpa
    omega
  have hn₁ : b₁.1 ≠ b₁.2 := by
    intro he
    simp [gap, he] at hg₁
    unfold Positive at hb
    omega
  obtain ⟨hj, hnj, _⟩ := joining hp₂ hp₁ hn₂ hn₁ (gap_order ha hb h₁ h₂ h₃ order)
  obtain ⟨m,n,hm,hn⟩ := two_moves hj hnj
  exact ⟨a₁,a₂,b₁,m,n,h₁,h₂,h₃,hm,hn,contact ha hb h₁ h₂ h₃ order hm hn⟩

end Swirl.Agnesi
