import H15Walks00
import H15Walks01
import H15Walks02
import H15Walks03
import H15Walks04
import H15Walks05
import H15Walks06
import H15Walks07
import H15Walks08
import H15Walks09
import H15Walks10
import H15Walks11
import H15Matrices00
import H15Matrices01
import H15Matrices02
import H15Matrices03
import H15Matrices04
import H15Matrices05
import H15Matrices06
import H15Matrices07
import H15Matrices08
import H15Matrices09
import H15Matrices10
import H15Matrices11

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H15

theorem state5 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis5) : Coedge φ coedges := by
  exact ⟨kind8, by simp [coedges], killsMatrix φ basis5 h _ leaf5⟩

theorem state6 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis6) : Coedge φ coedges := by
  exact ⟨kind16, by simp [coedges], killsMatrix φ basis6 h _ leaf6⟩

theorem state0 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis0) : Coedge φ coedges := by
  exact ⟨kind0, by simp [coedges], killsMatrix φ basis0 h _ leaf0⟩

theorem state49 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis49) : Coedge φ coedges := by
  have hzero : φ row233 = 0 := by
    rw [eq_of_same total49]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk10 φ none hzero
  simp only [gaps10, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix49_0)

theorem state48 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis48) : Coedge φ coedges := by
  have hzero : φ row235 = 0 := by
    rw [eq_of_same total48]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk12 φ none hzero
  simp only [gaps12, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix48_0)

theorem state2 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis2) : Coedge φ coedges := by
  exact ⟨kind2, by simp [coedges], killsMatrix φ basis2 h _ leaf2⟩

theorem state7 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis7) : Coedge φ coedges := by
  exact ⟨kind16, by simp [coedges], killsMatrix φ basis7 h _ leaf7⟩

theorem state8 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis8) : Coedge φ coedges := by
  exact ⟨kind8, by simp [coedges], killsMatrix φ basis8 h _ leaf8⟩

theorem state50 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis50) : Coedge φ coedges := by
  have hzero : φ row168 = 0 := by
    rw [eq_of_same total50]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk62 φ none hzero
  simp only [gaps62, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state7 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_0)
  · exact state8 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_1)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_3)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_4)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_5)
  · exact state7 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_6)
  · exact state8 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_7)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix50_8)

theorem state47 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis47) : Coedge φ coedges := by
  have hzero : φ row115 = 0 := by
    rw [eq_of_same total47]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk61 φ none hzero
  simp only [gaps61, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_0)
  · exact state6 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_1)
  · exact state49 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_2)
  · exact state48 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_3)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_4)
  · exact state6 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_5)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_6)
  · exact state50 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_7)
  · exact state50 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_8)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix47_9)

theorem state54 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis54) : Coedge φ coedges := by
  have hzero : φ row240 = 0 := by
    rw [eq_of_same total54]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk63 φ none hzero
  simp only [gaps63, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix54_0)

theorem state52 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis52) : Coedge φ coedges := by
  have hzero : φ row241 = 0 := by
    rw [eq_of_same total52]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk1 φ none hzero
  simp only [gaps1, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix52_0)

theorem state53 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis53) : Coedge φ coedges := by
  have hzero : φ row250 = 0 := by
    rw [eq_of_same total53]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk2 φ none hzero
  simp only [gaps2, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix53_0)

theorem state34 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis34) : Coedge φ coedges := by
  have hzero : φ row263 = 0 := by
    rw [eq_of_same total34]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk0 φ none hzero
  simp only [gaps0, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix34_0)

theorem state3 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis3) : Coedge φ coedges := by
  exact ⟨kind4, by simp [coedges], killsMatrix φ basis3 h _ leaf3⟩

theorem state33 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis33) : Coedge φ coedges := by
  have hzero : φ row071 = 0 := by
    rw [eq_of_same total33]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk29 φ none hzero
  simp only [gaps29, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix33_0)

theorem state32 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis32) : Coedge φ coedges := by
  have hzero : φ row254 = 0 := by
    rw [eq_of_same total32]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk49 φ none hzero
  simp only [gaps49, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state34 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_0)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_1)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_3)
  · exact state3 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_4)
  · exact state33 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_5)
  · exact state3 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_6)
  · exact state34 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_7)
  · exact state3 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_8)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix32_9)

theorem state51 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis51) : Coedge φ coedges := by
  have hzero : φ row195 = 0 := by
    rw [eq_of_same total51]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk57 φ none hzero
  simp only [gaps57, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_0)
  · exact state52 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_1)
  · exact state53 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_2)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_3)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_4)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_5)
  · exact state53 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_6)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_7)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix51_8)

theorem state46 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis46) : Coedge φ coedges := by
  have hzero : φ row238 = 0 := by
    rw [eq_of_same total46]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk65 φ none hzero
  simp only [gaps65, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix46_0)

theorem state56 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis56) : Coedge φ coedges := by
  have hzero : φ row267 = 0 := by
    rw [eq_of_same total56]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk11 φ none hzero
  simp only [gaps11, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix56_0)

theorem state60 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis60) : Coedge φ coedges := by
  have hzero : φ row237 = 0 := by
    rw [eq_of_same total60]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk6 φ none hzero
  simp only [gaps6, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix60_0)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix60_1)

theorem state59 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis59) : Coedge φ coedges := by
  have hzero : φ row266 = 0 := by
    rw [eq_of_same total59]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk7 φ none hzero
  simp only [gaps7, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix59_0)

theorem state58 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis58) : Coedge φ coedges := by
  have hzero : φ row262 = 0 := by
    rw [eq_of_same total58]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk30 φ none hzero
  simp only [gaps30, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix58_0)

theorem state4 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis4) : Coedge φ coedges := by
  exact ⟨kind13, by simp [coedges], killsMatrix φ basis4 h _ leaf4⟩

theorem state57 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis57) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total57]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk59 φ none hzero
  simp only [gaps59, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix57_0)
  · exact state59 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix57_1)
  · exact state58 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix57_2)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix57_3)
  · exact state59 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix57_4)
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix57_5)

theorem state55 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis55) : Coedge φ coedges := by
  have hzero : φ row268 = 0 := by
    rw [eq_of_same total55]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk52 φ none hzero
  simp only [gaps52, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_0)
  · exact state56 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_1)
  · exact state60 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_2)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_3)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_4)
  · exact state57 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_5)
  · exact state56 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_6)
  · exact state57 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_7)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix55_8)

theorem state45 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis45) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total45]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk64 φ none hzero
  simp only [gaps64, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state54 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix45_0)
  · exact state51 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix45_1)
  · exact state46 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix45_2)
  · exact state55 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix45_3)

theorem state26 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis26) : Coedge φ coedges := by
  have hzero : φ row236 = 0 := by
    rw [eq_of_same total26]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk15 φ none hzero
  simp only [gaps15, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix26_0)

theorem state1 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis1) : Coedge φ coedges := by
  exact ⟨kind7, by simp [coedges], killsMatrix φ basis1 h _ leaf1⟩

theorem state27 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis27) : Coedge φ coedges := by
  have hzero : φ row230 = 0 := by
    rw [eq_of_same total27]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk16 φ none hzero
  simp only [gaps16, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix27_0)

theorem state25 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis25) : Coedge φ coedges := by
  have hzero : φ row119 = 0 := by
    rw [eq_of_same total25]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk40 φ none hzero
  simp only [gaps40, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state26 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix25_0)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix25_1)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix25_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix25_3)
  · exact state27 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix25_4)

theorem state35 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis35) : Coedge φ coedges := by
  have hzero : φ row240 = 0 := by
    rw [eq_of_same total35]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk63 φ none hzero
  simp only [gaps63, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix35_0)

theorem state30 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis30) : Coedge φ coedges := by
  have hzero : φ row257 = 0 := by
    rw [eq_of_same total30]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk3 φ none hzero
  simp only [gaps3, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix30_0)

theorem state29 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis29) : Coedge φ coedges := by
  have hzero : φ row263 = 0 := by
    rw [eq_of_same total29]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk0 φ none hzero
  simp only [gaps0, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state26 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix29_0)

theorem state31 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis31) : Coedge φ coedges := by
  have hzero : φ row226 = 0 := by
    rw [eq_of_same total31]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk25 φ none hzero
  simp only [gaps25, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state27 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix31_0)

theorem state28 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis28) : Coedge φ coedges := by
  have hzero : φ row162 = 0 := by
    rw [eq_of_same total28]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk41 φ none hzero
  simp only [gaps41, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state30 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix28_0)
  · exact state29 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix28_1)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix28_2)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix28_3)
  · exact state31 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix28_4)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix28_5)

theorem state24 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis24) : Coedge φ coedges := by
  have hzero : φ row238 = 0 := by
    rw [eq_of_same total24]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk65 φ none hzero
  simp only [gaps65, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix24_0)

theorem state37 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis37) : Coedge φ coedges := by
  have hzero : φ row236 = 0 := by
    rw [eq_of_same total37]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk15 φ none hzero
  simp only [gaps15, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix37_0)

theorem state43 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis43) : Coedge φ coedges := by
  have hzero : φ row267 = 0 := by
    rw [eq_of_same total43]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk11 φ none hzero
  simp only [gaps11, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix43_0)

theorem state44 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis44) : Coedge φ coedges := by
  have hzero : φ row262 = 0 := by
    rw [eq_of_same total44]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk30 φ none hzero
  simp only [gaps30, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix44_0)

theorem state42 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis42) : Coedge φ coedges := by
  have hzero : φ row268 = 0 := by
    rw [eq_of_same total42]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk52 φ none hzero
  simp only [gaps52, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_0)
  · exact state43 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_1)
  · exact state44 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_3)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_4)
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_5)
  · exact state43 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_6)
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_7)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix42_8)

theorem state40 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis40) : Coedge φ coedges := by
  have hzero : φ row266 = 0 := by
    rw [eq_of_same total40]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk7 φ none hzero
  simp only [gaps7, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix40_0)

theorem state39 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis39) : Coedge φ coedges := by
  have hzero : φ row267 = 0 := by
    rw [eq_of_same total39]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk11 φ none hzero
  simp only [gaps11, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix39_0)

theorem state38 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis38) : Coedge φ coedges := by
  have hzero : φ row202 = 0 := by
    rw [eq_of_same total38]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk38 φ none hzero
  simp only [gaps38, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix38_0)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix38_1)
  · exact state40 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix38_2)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix38_3)
  · exact state39 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix38_4)
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix38_5)

theorem state41 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis41) : Coedge φ coedges := by
  have hzero : φ row230 = 0 := by
    rw [eq_of_same total41]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk16 φ none hzero
  simp only [gaps16, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state4 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix41_0)

theorem state36 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis36) : Coedge φ coedges := by
  have hzero : φ row119 = 0 := by
    rw [eq_of_same total36]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk40 φ none hzero
  simp only [gaps40, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state37 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix36_0)
  · exact state42 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix36_1)
  · exact state38 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix36_2)
  · exact state42 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix36_3)
  · exact state41 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix36_4)

theorem state23 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis23) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total23]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk64 φ none hzero
  simp only [gaps64, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state35 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix23_0)
  · exact state28 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix23_1)
  · exact state24 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix23_2)
  · exact state36 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix23_3)

theorem state10 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis10) : Coedge φ coedges := by
  exact ⟨kind1, by simp [coedges], killsMatrix φ basis10 h _ leaf10⟩

theorem state9 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis9) : Coedge φ coedges := by
  exact ⟨kind6, by simp [coedges], killsMatrix φ basis9 h _ leaf9⟩

theorem state63 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis63) : Coedge φ coedges := by
  have hzero : φ row123 = 0 := by
    rw [eq_of_same total63]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk48 φ none hzero
  simp only [gaps48, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state10 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_0)
  · exact state9 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_1)
  · exact state10 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_3)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_4)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_5)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_6)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix63_7)

theorem state67 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis67) : Coedge φ coedges := by
  have hzero : φ row240 = 0 := by
    rw [eq_of_same total67]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk63 φ none hzero
  simp only [gaps63, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix67_0)

theorem state65 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis65) : Coedge φ coedges := by
  have hzero : φ row241 = 0 := by
    rw [eq_of_same total65]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk1 φ none hzero
  simp only [gaps1, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix65_0)

theorem state66 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis66) : Coedge φ coedges := by
  have hzero : φ row250 = 0 := by
    rw [eq_of_same total66]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk2 φ none hzero
  simp only [gaps2, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix66_0)

theorem state64 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis64) : Coedge φ coedges := by
  have hzero : φ row259 = 0 := by
    rw [eq_of_same total64]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk42 φ none hzero
  simp only [gaps42, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_0)
  · exact state65 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_1)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_2)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_3)
  · exact state66 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_4)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_5)
  · exact state65 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_6)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_7)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix64_8)

theorem state62 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis62) : Coedge φ coedges := by
  have hzero : φ row238 = 0 := by
    rw [eq_of_same total62]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk65 φ none hzero
  simp only [gaps65, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix62_0)

theorem state69 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis69) : Coedge φ coedges := by
  have hzero : φ row126 = 0 := by
    rw [eq_of_same total69]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk4 φ none hzero
  simp only [gaps4, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix69_0)

theorem state70 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis70) : Coedge φ coedges := by
  have hzero : φ row204 = 0 := by
    rw [eq_of_same total70]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk17 φ none hzero
  simp only [gaps17, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix70_0)

theorem state68 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis68) : Coedge φ coedges := by
  have hzero : φ row202 = 0 := by
    rw [eq_of_same total68]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk38 φ none hzero
  simp only [gaps38, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state42 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix68_0)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix68_1)
  · exact state69 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix68_2)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix68_3)
  · exact state70 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix68_4)
  · exact state42 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix68_5)

theorem state61 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis61) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total61]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk64 φ none hzero
  simp only [gaps64, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state67 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix61_0)
  · exact state64 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix61_1)
  · exact state62 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix61_2)
  · exact state68 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix61_3)

theorem state22 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis22) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total22]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state45 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix22_0)
  · exact state23 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix22_1)
  · exact state61 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix22_2)

theorem state81 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis81) : Coedge φ coedges := by
  have hzero : φ row259 = 0 := by
    rw [eq_of_same total81]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk71 φ none hzero
  simp only [gaps71, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state28 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix81_0)

theorem state74 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis74) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total74]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix74_0)

theorem state75 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis75) : Coedge φ coedges := by
  have hzero : φ row110 = 0 := by
    rw [eq_of_same total75]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk66 φ none hzero
  simp only [gaps66, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix75_0)

theorem state78 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis78) : Coedge φ coedges := by
  have hzero : φ row230 = 0 := by
    rw [eq_of_same total78]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk16 φ none hzero
  simp only [gaps16, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix78_0)

theorem state77 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis77) : Coedge φ coedges := by
  have hzero : φ row226 = 0 := by
    rw [eq_of_same total77]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk25 φ none hzero
  simp only [gaps25, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state78 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix77_0)

theorem state11 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis11) : Coedge φ coedges := by
  exact ⟨kind14, by simp [coedges], killsMatrix φ basis11 h _ leaf11⟩

theorem state79 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis79) : Coedge φ coedges := by
  have hzero : φ row263 = 0 := by
    rw [eq_of_same total79]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk0 φ none hzero
  simp only [gaps0, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix79_0)

theorem state80 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis80) : Coedge φ coedges := by
  have hzero : φ row014 = 0 := by
    rw [eq_of_same total80]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk31 φ none hzero
  simp only [gaps31, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state34 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix80_0)

theorem state76 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis76) : Coedge φ coedges := by
  have hzero : φ row199 = 0 := by
    rw [eq_of_same total76]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk46 φ none hzero
  simp only [gaps46, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix76_0)
  · exact state77 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix76_1)
  · exact state79 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix76_2)
  · exact state80 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix76_3)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix76_4)

theorem state73 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis73) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total73]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk67 φ none hzero
  simp only [gaps67, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state74 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix73_0)
  · exact state28 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix73_1)
  · exact state75 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix73_2)
  · exact state76 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix73_3)

theorem state72 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis72) : Coedge φ coedges := by
  have hzero : φ row061 = 0 := by
    rw [eq_of_same total72]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk69 φ none hzero
  simp only [gaps69, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state28 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix72_0)

theorem state71 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis71) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total71]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk70 φ none hzero
  simp only [gaps70, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state81 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix71_0)
  · exact state73 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix71_1)
  · exact state72 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix71_2)
  · exact state23 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix71_3)

theorem state86 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis86) : Coedge φ coedges := by
  have hzero : φ row240 = 0 := by
    rw [eq_of_same total86]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk63 φ none hzero
  simp only [gaps63, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix86_0)

theorem state85 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis85) : Coedge φ coedges := by
  have hzero : φ row238 = 0 := by
    rw [eq_of_same total85]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk65 φ none hzero
  simp only [gaps65, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix85_0)

theorem state84 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis84) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total84]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk64 φ none hzero
  simp only [gaps64, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state86 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix84_0)
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix84_1)
  · exact state85 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix84_2)
  · exact state42 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix84_3)

theorem state83 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis83) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total83]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state84 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix83_0)

theorem state89 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis89) : Coedge φ coedges := by
  have hzero : φ row259 = 0 := by
    rw [eq_of_same total89]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk71 φ none hzero
  simp only [gaps71, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix89_0)

theorem state12 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis12) : Coedge φ coedges := by
  exact ⟨kind12, by simp [coedges], killsMatrix φ basis12 h _ leaf12⟩

theorem state94 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis94) : Coedge φ coedges := by
  have hzero : φ row263 = 0 := by
    rw [eq_of_same total94]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk0 φ none hzero
  simp only [gaps0, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix94_0)

theorem state13 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis13) : Coedge φ coedges := by
  exact ⟨kind11, by simp [coedges], killsMatrix φ basis13 h _ leaf13⟩

theorem state95 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis95) : Coedge φ coedges := by
  have hzero : φ row166 = 0 := by
    rw [eq_of_same total95]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk44 φ none hzero
  simp only [gaps44, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix95_0)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix95_1)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix95_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix95_3)
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix95_4)
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix95_5)

theorem state93 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis93) : Coedge φ coedges := by
  have hzero : φ row257 = 0 := by
    rw [eq_of_same total93]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk3 φ none hzero
  simp only [gaps3, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix93_0)

theorem state92 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis92) : Coedge φ coedges := by
  have hzero : φ row027 = 0 := by
    rw [eq_of_same total92]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk37 φ none hzero
  simp only [gaps37, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix92_0)
  · exact state3 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix92_1)
  · exact state93 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix92_2)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix92_3)
  · exact state93 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix92_4)
  · exact state3 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix92_5)
  · exact state3 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix92_6)

theorem state91 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis91) : Coedge φ coedges := by
  have hzero : φ row071 = 0 := by
    rw [eq_of_same total91]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk29 φ none hzero
  simp only [gaps29, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix91_0)

theorem state90 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis90) : Coedge φ coedges := by
  have hzero : φ row254 = 0 := by
    rw [eq_of_same total90]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk49 φ none hzero
  simp only [gaps49, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state94 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_0)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_1)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_2)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_3)
  · exact state92 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_4)
  · exact state91 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_5)
  · exact state92 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_6)
  · exact state94 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_7)
  · exact state92 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_8)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix90_9)

theorem state88 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis88) : Coedge φ coedges := by
  have hzero : φ row061 = 0 := by
    rw [eq_of_same total88]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk69 φ none hzero
  simp only [gaps69, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state32 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix88_0)

theorem state87 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis87) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total87]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk70 φ none hzero
  simp only [gaps70, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state89 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix87_0)
  · exact state90 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix87_1)
  · exact state88 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix87_2)
  · exact state84 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix87_3)

theorem state82 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis82) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total82]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state83 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix82_0)
  · exact state23 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix82_1)
  · exact state87 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix82_2)

theorem state21 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis21) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total21]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk34 φ none hzero
  simp only [gaps34, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state22 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix21_0)
  · exact state71 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix21_1)
  · exact state82 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix21_2)

theorem state147 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis147) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total147]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state55 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix147_0)
  · exact state36 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix147_1)
  · exact state68 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix147_2)

theorem state150 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis150) : Coedge φ coedges := by
  have hzero : φ row259 = 0 := by
    rw [eq_of_same total150]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk71 φ none hzero
  simp only [gaps71, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix150_0)

theorem state101 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis101) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total101]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix101_0)

theorem state102 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis102) : Coedge φ coedges := by
  have hzero : φ row110 = 0 := by
    rw [eq_of_same total102]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk66 φ none hzero
  simp only [gaps66, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix102_0)

theorem state104 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis104) : Coedge φ coedges := by
  have hzero : φ row258 = 0 := by
    rw [eq_of_same total104]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk8 φ none hzero
  simp only [gaps8, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix104_0)

theorem state103 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis103) : Coedge φ coedges := by
  have hzero : φ row199 = 0 := by
    rw [eq_of_same total103]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk46 φ none hzero
  simp only [gaps46, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix103_0)
  · exact state78 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix103_1)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix103_2)
  · exact state104 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix103_3)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix103_4)

theorem state100 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis100) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total100]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk67 φ none hzero
  simp only [gaps67, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state101 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix100_0)
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix100_1)
  · exact state102 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix100_2)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix100_3)

theorem state149 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis149) : Coedge φ coedges := by
  have hzero : φ row061 = 0 := by
    rw [eq_of_same total149]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk69 φ none hzero
  simp only [gaps69, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix149_0)

theorem state148 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis148) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total148]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk70 φ none hzero
  simp only [gaps70, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state150 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix148_0)
  · exact state100 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix148_1)
  · exact state149 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix148_2)
  · exact state36 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix148_3)

theorem state152 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis152) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total152]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state42 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix152_0)

theorem state155 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis155) : Coedge φ coedges := by
  have hzero : φ row259 = 0 := by
    rw [eq_of_same total155]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk71 φ none hzero
  simp only [gaps71, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix155_0)

theorem state154 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis154) : Coedge φ coedges := by
  have hzero : φ row061 = 0 := by
    rw [eq_of_same total154]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk69 φ none hzero
  simp only [gaps69, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix154_0)

theorem state153 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis153) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total153]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk70 φ none hzero
  simp only [gaps70, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state155 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix153_0)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix153_1)
  · exact state154 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix153_2)
  · exact state42 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix153_3)

theorem state151 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis151) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total151]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state152 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix151_0)
  · exact state36 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix151_1)
  · exact state153 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix151_2)

theorem state146 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis146) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total146]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk34 φ none hzero
  simp only [gaps34, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state147 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix146_0)
  · exact state148 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix146_1)
  · exact state151 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix146_2)

theorem state122 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis122) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total122]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix122_0)

theorem state123 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis123) : Coedge φ coedges := by
  have hzero : φ row233 = 0 := by
    rw [eq_of_same total123]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk10 φ none hzero
  simp only [gaps10, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix123_0)

theorem state121 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis121) : Coedge φ coedges := by
  have hzero : φ row248 = 0 := by
    rw [eq_of_same total121]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk19 φ none hzero
  simp only [gaps19, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix121_0)

theorem state14 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis14) : Coedge φ coedges := by
  exact ⟨kind5, by simp [coedges], killsMatrix φ basis14 h _ leaf14⟩

theorem state124 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis124) : Coedge φ coedges := by
  have hzero : φ row048 = 0 := by
    rw [eq_of_same total124]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk33 φ none hzero
  simp only [gaps33, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix124_0)

theorem state120 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis120) : Coedge φ coedges := by
  have hzero : φ row115 = 0 := by
    rw [eq_of_same total120]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk61 φ none hzero
  simp only [gaps61, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_0)
  · exact state122 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_1)
  · exact state123 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_2)
  · exact state121 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_3)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_4)
  · exact state122 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_5)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_6)
  · exact state124 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_7)
  · exact state124 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_8)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix120_9)

theorem state119 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis119) : Coedge φ coedges := by
  have hzero : φ row264 = 0 := by
    rw [eq_of_same total119]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk20 φ none hzero
  simp only [gaps20, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix119_0)

theorem state15 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis15) : Coedge φ coedges := by
  exact ⟨kind15, by simp [coedges], killsMatrix φ basis15 h _ leaf15⟩

theorem state118 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis118) : Coedge φ coedges := by
  have hzero : φ row248 = 0 := by
    rw [eq_of_same total118]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk19 φ none hzero
  simp only [gaps19, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix118_0)

theorem state117 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis117) : Coedge φ coedges := by
  have hzero : φ row231 = 0 := by
    rw [eq_of_same total117]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk60 φ none hzero
  simp only [gaps60, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_0)
  · exact state119 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_1)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_2)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_3)
  · exact state118 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_4)
  · exact state119 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_5)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_6)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_7)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix117_8)

theorem state116 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis116) : Coedge φ coedges := by
  have hzero : φ row252 = 0 := by
    rw [eq_of_same total116]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk51 φ none hzero
  simp only [gaps51, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_0)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_1)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_2)
  · exact state120 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_3)
  · exact state120 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_4)
  · exact state117 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_5)
  · exact state117 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_6)
  · exact state120 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_7)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix116_8)

theorem state113 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis113) : Coedge φ coedges := by
  have hzero : φ row251 = 0 := by
    rw [eq_of_same total113]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk22 φ none hzero
  simp only [gaps22, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix113_0)

theorem state112 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis112) : Coedge φ coedges := by
  have hzero : φ row248 = 0 := by
    rw [eq_of_same total112]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk19 φ none hzero
  simp only [gaps19, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix112_0)

theorem state111 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis111) : Coedge φ coedges := by
  have hzero : φ row245 = 0 := by
    rw [eq_of_same total111]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk43 φ none hzero
  simp only [gaps43, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix111_0)
  · exact state113 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix111_1)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix111_2)
  · exact state112 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix111_3)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix111_4)
  · exact state113 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix111_5)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix111_6)

theorem state110 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis110) : Coedge φ coedges := by
  have hzero : φ row236 = 0 := by
    rw [eq_of_same total110]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk15 φ none hzero
  simp only [gaps15, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix110_0)

theorem state115 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis115) : Coedge φ coedges := by
  have hzero : φ row252 = 0 := by
    rw [eq_of_same total115]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk51 φ none hzero
  simp only [gaps51, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_0)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_1)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_2)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_3)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_4)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_5)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_6)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_7)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix115_8)

theorem state114 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis114) : Coedge φ coedges := by
  have hzero : φ row230 = 0 := by
    rw [eq_of_same total114]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk16 φ none hzero
  simp only [gaps16, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix114_0)

theorem state109 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis109) : Coedge φ coedges := by
  have hzero : φ row162 = 0 := by
    rw [eq_of_same total109]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk41 φ none hzero
  simp only [gaps41, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state111 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix109_0)
  · exact state110 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix109_1)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix109_2)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix109_3)
  · exact state114 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix109_4)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix109_5)

theorem state126 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis126) : Coedge φ coedges := by
  have hzero : φ row251 = 0 := by
    rw [eq_of_same total126]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk22 φ none hzero
  simp only [gaps22, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix126_0)

theorem state127 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis127) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total127]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix127_0)

theorem state125 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis125) : Coedge φ coedges := by
  have hzero : φ row245 = 0 := by
    rw [eq_of_same total125]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk43 φ none hzero
  simp only [gaps43, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix125_0)
  · exact state126 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix125_1)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix125_2)
  · exact state127 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix125_3)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix125_4)
  · exact state126 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix125_5)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix125_6)

theorem state108 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis108) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total108]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state116 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix108_0)
  · exact state109 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix108_1)
  · exact state125 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix108_2)

theorem state129 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis129) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total129]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix129_0)

theorem state130 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis130) : Coedge φ coedges := by
  have hzero : φ row110 = 0 := by
    rw [eq_of_same total130]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk66 φ none hzero
  simp only [gaps66, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix130_0)

theorem state136 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis136) : Coedge φ coedges := by
  have hzero : φ row251 = 0 := by
    rw [eq_of_same total136]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk22 φ none hzero
  simp only [gaps22, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix136_0)

theorem state137 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis137) : Coedge φ coedges := by
  have hzero : φ row258 = 0 := by
    rw [eq_of_same total137]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk8 φ none hzero
  simp only [gaps8, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix137_0)

theorem state135 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis135) : Coedge φ coedges := by
  have hzero : φ row224 = 0 := by
    rw [eq_of_same total135]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk47 φ none hzero
  simp only [gaps47, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_0)
  · exact state136 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_1)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_2)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_3)
  · exact state137 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_4)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_5)
  · exact state14 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_6)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix135_7)

theorem state134 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis134) : Coedge φ coedges := by
  have hzero : φ row243 = 0 := by
    rw [eq_of_same total134]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk18 φ none hzero
  simp only [gaps18, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix134_0)

theorem state133 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis133) : Coedge φ coedges := by
  have hzero : φ row014 = 0 := by
    rw [eq_of_same total133]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk31 φ none hzero
  simp only [gaps31, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix133_0)

theorem state132 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis132) : Coedge φ coedges := by
  have hzero : φ row199 = 0 := by
    rw [eq_of_same total132]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk46 φ none hzero
  simp only [gaps46, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix132_0)
  · exact state134 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix132_1)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix132_2)
  · exact state133 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix132_3)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix132_4)

theorem state131 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis131) : Coedge φ coedges := by
  have hzero : φ row261 = 0 := by
    rw [eq_of_same total131]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk50 φ none hzero
  simp only [gaps50, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_0)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_1)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_2)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_3)
  · exact state135 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_4)
  · exact state135 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_5)
  · exact state132 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_6)
  · exact state132 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_7)
  · exact state135 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_8)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix131_9)

theorem state128 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis128) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total128]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk67 φ none hzero
  simp only [gaps67, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state129 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix128_0)
  · exact state109 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix128_1)
  · exact state130 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix128_2)
  · exact state131 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix128_3)

theorem state139 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis139) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total139]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix139_0)

theorem state142 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis142) : Coedge φ coedges := by
  have hzero : φ row234 = 0 := by
    rw [eq_of_same total142]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk14 φ none hzero
  simp only [gaps14, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix142_0)

theorem state143 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis143) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total143]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix143_0)

theorem state141 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis141) : Coedge φ coedges := by
  have hzero : φ row245 = 0 := by
    rw [eq_of_same total141]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk43 φ none hzero
  simp only [gaps43, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix141_0)
  · exact state142 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix141_1)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix141_2)
  · exact state143 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix141_3)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix141_4)
  · exact state142 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix141_5)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix141_6)

theorem state145 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis145) : Coedge φ coedges := by
  have hzero : φ row228 = 0 := by
    rw [eq_of_same total145]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk23 φ none hzero
  simp only [gaps23, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix145_0)

theorem state144 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis144) : Coedge φ coedges := by
  have hzero : φ row252 = 0 := by
    rw [eq_of_same total144]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk51 φ none hzero
  simp only [gaps51, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_0)
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_1)
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_2)
  · exact state145 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_3)
  · exact state145 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_4)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_5)
  · exact state15 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_6)
  · exact state145 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_7)
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix144_8)

theorem state140 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis140) : Coedge φ coedges := by
  have hzero : φ row166 = 0 := by
    rw [eq_of_same total140]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk44 φ none hzero
  simp only [gaps44, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state141 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix140_0)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix140_1)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix140_2)
  · exact state115 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix140_3)
  · exact state144 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix140_4)
  · exact state144 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix140_5)

theorem state138 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis138) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total138]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state139 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix138_0)
  · exact state109 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix138_1)
  · exact state140 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix138_2)

theorem state107 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis107) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total107]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk34 φ none hzero
  simp only [gaps34, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state108 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix107_0)
  · exact state128 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix107_1)
  · exact state138 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix107_2)

theorem state99 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis99) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total99]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix99_0)
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix99_1)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix99_2)

theorem state106 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis106) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total106]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix106_0)

theorem state105 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis105) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total105]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state106 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix105_0)
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix105_1)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix105_2)

theorem state98 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis98) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total98]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk34 φ none hzero
  simp only [gaps34, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state99 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix98_0)
  · exact state100 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix98_1)
  · exact state105 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix98_2)

theorem state97 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis97) : Coedge φ coedges := by
  have hzero : φ row238 = 0 := by
    rw [eq_of_same total97]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk65 φ none hzero
  simp only [gaps65, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state98 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix97_0)

theorem state96 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis96) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total96]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk24 φ none hzero
  simp only [gaps24, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state146 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix96_0)
  · exact state107 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix96_1)
  · exact state97 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix96_2)

theorem state169 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis169) : Coedge φ coedges := by
  have hzero : φ row264 = 0 := by
    rw [eq_of_same total169]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk20 φ none hzero
  simp only [gaps20, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix169_0)

theorem state168 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis168) : Coedge φ coedges := by
  have hzero : φ row250 = 0 := by
    rw [eq_of_same total168]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk2 φ none hzero
  simp only [gaps2, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix168_0)

theorem state16 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis16) : Coedge φ coedges := by
  exact ⟨kind0, by simp [coedges], killsMatrix φ basis16 h _ leaf16⟩

theorem state167 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis167) : Coedge φ coedges := by
  have hzero : φ row214 = 0 := by
    rw [eq_of_same total167]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk56 φ none hzero
  simp only [gaps56, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix167_0)
  · exact state169 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix167_1)
  · exact state168 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix167_2)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix167_3)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix167_4)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix167_5)

theorem state171 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis171) : Coedge φ coedges := by
  have hzero : φ row250 = 0 := by
    rw [eq_of_same total171]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk2 φ none hzero
  simp only [gaps2, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix171_0)

theorem state172 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis172) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total172]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix172_0)

theorem state17 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis17) : Coedge φ coedges := by
  exact ⟨kind3, by simp [coedges], killsMatrix φ basis17 h _ leaf17⟩

theorem state170 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis170) : Coedge φ coedges := by
  have hzero : φ row149 = 0 := by
    rw [eq_of_same total170]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk58 φ none hzero
  simp only [gaps58, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state171 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix170_0)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix170_1)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix170_2)
  · exact state172 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix170_3)
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix170_4)
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix170_5)

theorem state166 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis166) : Coedge φ coedges := by
  have hzero : φ row035 = 0 := by
    rw [eq_of_same total166]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk55 φ none hzero
  simp only [gaps55, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state167 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_0)
  · exact state167 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_1)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_2)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_3)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_4)
  · exact state170 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_5)
  · exact state167 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_6)
  · exact state167 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_7)
  · exact state170 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix166_8)

theorem state160 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis160) : Coedge φ coedges := by
  have hzero : φ row229 = 0 := by
    rw [eq_of_same total160]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk28 φ none hzero
  simp only [gaps28, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix160_0)

theorem state165 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis165) : Coedge φ coedges := by
  have hzero : φ row035 = 0 := by
    rw [eq_of_same total165]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk55 φ none hzero
  simp only [gaps55, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_0)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_1)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_2)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_3)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_4)
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_5)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_6)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_7)
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix165_8)

theorem state163 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis163) : Coedge φ coedges := by
  have hzero : φ row251 = 0 := by
    rw [eq_of_same total163]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk22 φ none hzero
  simp only [gaps22, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix163_0)

theorem state162 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis162) : Coedge φ coedges := by
  have hzero : φ row263 = 0 := by
    rw [eq_of_same total162]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk0 φ none hzero
  simp only [gaps0, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix162_0)

theorem state161 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis161) : Coedge φ coedges := by
  have hzero : φ row202 = 0 := by
    rw [eq_of_same total161]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk38 φ none hzero
  simp only [gaps38, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix161_0)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix161_1)
  · exact state163 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix161_2)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix161_3)
  · exact state162 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix161_4)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix161_5)

theorem state164 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis164) : Coedge φ coedges := by
  have hzero : φ row050 = 0 := by
    rw [eq_of_same total164]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk27 φ none hzero
  simp only [gaps27, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix164_0)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix164_1)

theorem state159 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis159) : Coedge φ coedges := by
  have hzero : φ row119 = 0 := by
    rw [eq_of_same total159]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk40 φ none hzero
  simp only [gaps40, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state160 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix159_0)
  · exact state165 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix159_1)
  · exact state161 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix159_2)
  · exact state165 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix159_3)
  · exact state164 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix159_4)

theorem state174 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis174) : Coedge φ coedges := by
  have hzero : φ row251 = 0 := by
    rw [eq_of_same total174]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk22 φ none hzero
  simp only [gaps22, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix174_0)

theorem state175 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis175) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total175]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix175_0)

theorem state173 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis173) : Coedge φ coedges := by
  have hzero : φ row202 = 0 := by
    rw [eq_of_same total173]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk38 φ none hzero
  simp only [gaps38, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state165 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix173_0)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix173_1)
  · exact state174 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix173_2)
  · exact state63 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix173_3)
  · exact state175 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix173_4)
  · exact state165 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix173_5)

theorem state158 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis158) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total158]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state166 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix158_0)
  · exact state159 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix158_1)
  · exact state173 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix158_2)

theorem state177 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis177) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total177]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state165 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix177_0)

theorem state178 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis178) : Coedge φ coedges := by
  have hzero : φ row110 = 0 := by
    rw [eq_of_same total178]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk66 φ none hzero
  simp only [gaps66, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state165 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix178_0)

theorem state181 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis181) : Coedge φ coedges := by
  have hzero : φ row258 = 0 := by
    rw [eq_of_same total181]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk8 φ none hzero
  simp only [gaps8, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix181_0)

theorem state182 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis182) : Coedge φ coedges := by
  have hzero : φ row255 = 0 := by
    rw [eq_of_same total182]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk5 φ none hzero
  simp only [gaps5, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix182_0)

theorem state180 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis180) : Coedge φ coedges := by
  have hzero : φ row076 = 0 := by
    rw [eq_of_same total180]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk45 φ none hzero
  simp only [gaps45, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_0)
  · exact state181 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_1)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_2)
  · exact state182 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_3)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_4)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_5)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_6)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_7)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix180_8)

theorem state184 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis184) : Coedge φ coedges := by
  have hzero : φ row251 = 0 := by
    rw [eq_of_same total184]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk22 φ none hzero
  simp only [gaps22, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix184_0)

theorem state185 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis185) : Coedge φ coedges := by
  have hzero : φ row014 = 0 := by
    rw [eq_of_same total185]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk31 φ none hzero
  simp only [gaps31, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix185_0)

theorem state183 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis183) : Coedge φ coedges := by
  have hzero : φ row199 = 0 := by
    rw [eq_of_same total183]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk46 φ none hzero
  simp only [gaps46, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix183_0)
  · exact state184 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix183_1)
  · exact state11 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix183_2)
  · exact state185 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix183_3)
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix183_4)

theorem state179 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis179) : Coedge φ coedges := by
  have hzero : φ row060 = 0 := by
    rw [eq_of_same total179]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk54 φ none hzero
  simp only [gaps54, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state180 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_0)
  · exact state180 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_1)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_2)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_3)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_4)
  · exact state103 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_5)
  · exact state183 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_6)
  · exact state180 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_7)
  · exact state180 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_8)
  · exact state183 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix179_9)

theorem state176 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis176) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total176]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk67 φ none hzero
  simp only [gaps67, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state177 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix176_0)
  · exact state159 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix176_1)
  · exact state178 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix176_2)
  · exact state179 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix176_3)

theorem state187 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis187) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total187]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state165 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix187_0)

theorem state191 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis191) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total191]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix191_0)

theorem state190 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis190) : Coedge φ coedges := by
  have hzero : φ row257 = 0 := by
    rw [eq_of_same total190]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk3 φ none hzero
  simp only [gaps3, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix190_0)

theorem state189 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis189) : Coedge φ coedges := by
  have hzero : φ row159 = 0 := by
    rw [eq_of_same total189]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk39 φ none hzero
  simp only [gaps39, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state191 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix189_0)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix189_1)
  · exact state16 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix189_2)
  · exact state190 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix189_3)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix189_4)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix189_5)

theorem state194 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis194) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total194]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix194_0)

theorem state193 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis193) : Coedge φ coedges := by
  have hzero : φ row228 = 0 := by
    rw [eq_of_same total193]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk23 φ none hzero
  simp only [gaps23, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix193_0)

theorem state192 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis192) : Coedge φ coedges := by
  have hzero : φ row159 = 0 := by
    rw [eq_of_same total192]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk39 φ none hzero
  simp only [gaps39, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state194 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix192_0)
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix192_1)
  · exact state17 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix192_2)
  · exact state193 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix192_3)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix192_4)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix192_5)

theorem state188 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis188) : Coedge φ coedges := by
  have hzero : φ row035 = 0 := by
    rw [eq_of_same total188]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk55 φ none hzero
  simp only [gaps55, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state189 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_0)
  · exact state189 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_1)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_2)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_3)
  · exact state95 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_4)
  · exact state192 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_5)
  · exact state189 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_6)
  · exact state189 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_7)
  · exact state192 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix188_8)

theorem state186 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis186) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total186]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state187 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix186_0)
  · exact state159 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix186_1)
  · exact state188 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix186_2)

theorem state157 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis157) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total157]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk34 φ none hzero
  simp only [gaps34, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state158 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix157_0)
  · exact state176 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix157_1)
  · exact state186 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix157_2)

theorem state206 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis206) : Coedge φ coedges := by
  have hzero : φ row266 = 0 := by
    rw [eq_of_same total206]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk7 φ none hzero
  simp only [gaps7, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix206_0)

theorem state207 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis207) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total207]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix207_0)

theorem state19 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis19) : Coedge φ coedges := by
  exact ⟨kind9, by simp [coedges], killsMatrix φ basis19 h _ leaf19⟩

theorem state205 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis205) : Coedge φ coedges := by
  have hzero : φ row149 = 0 := by
    rw [eq_of_same total205]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk58 φ none hzero
  simp only [gaps58, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state206 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix205_0)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix205_1)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix205_2)
  · exact state207 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix205_3)
  · exact state19 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix205_4)
  · exact state19 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix205_5)

theorem state210 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis210) : Coedge φ coedges := by
  have hzero : φ row264 = 0 := by
    rw [eq_of_same total210]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk20 φ none hzero
  simp only [gaps20, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix210_0)

theorem state209 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis209) : Coedge φ coedges := by
  have hzero : φ row250 = 0 := by
    rw [eq_of_same total209]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk2 φ none hzero
  simp only [gaps2, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix209_0)

theorem state18 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (_none : ¬HasDyadic φ) (h : Kills φ basis18) : Coedge φ coedges := by
  exact ⟨kind10, by simp [coedges], killsMatrix φ basis18 h _ leaf18⟩

theorem state208 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis208) : Coedge φ coedges := by
  have hzero : φ row214 = 0 := by
    rw [eq_of_same total208]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk56 φ none hzero
  simp only [gaps56, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix208_0)
  · exact state210 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix208_1)
  · exact state209 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix208_2)
  · exact state5 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix208_3)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix208_4)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix208_5)

theorem state204 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis204) : Coedge φ coedges := by
  have hzero : φ row177 = 0 := by
    rw [eq_of_same total204]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk53 φ none hzero
  simp only [gaps53, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_0)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_1)
  · exact state47 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_2)
  · exact state205 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_3)
  · exact state205 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_4)
  · exact state205 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_5)
  · exact state205 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_6)
  · exact state208 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_7)
  · exact state208 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_8)
  · exact state208 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix204_9)

theorem state198 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis198) : Coedge φ coedges := by
  have hzero : φ row080 = 0 := by
    rw [eq_of_same total198]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk26 φ none hzero
  simp only [gaps26, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix198_0)

theorem state203 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis203) : Coedge φ coedges := by
  have hzero : φ row177 = 0 := by
    rw [eq_of_same total203]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk53 φ none hzero
  simp only [gaps53, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_0)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_1)
  · exact state2 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_2)
  · exact state19 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_3)
  · exact state19 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_4)
  · exact state19 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_5)
  · exact state19 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_6)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_7)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_8)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix203_9)

theorem state200 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis200) : Coedge φ coedges := by
  have hzero : φ row263 = 0 := by
    rw [eq_of_same total200]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk0 φ none hzero
  simp only [gaps0, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix200_0)

theorem state201 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis201) : Coedge φ coedges := by
  have hzero : φ row262 = 0 := by
    rw [eq_of_same total201]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk30 φ none hzero
  simp only [gaps30, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix201_0)

theorem state199 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis199) : Coedge φ coedges := by
  have hzero : φ row223 = 0 := by
    rw [eq_of_same total199]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk35 φ none hzero
  simp only [gaps35, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_0)
  · exact state200 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_1)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_2)
  · exact state201 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_3)
  · exact state1 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_4)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_5)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_6)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix199_7)

theorem state202 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis202) : Coedge φ coedges := by
  have hzero : φ row140 = 0 := by
    rw [eq_of_same total202]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk9 φ none hzero
  simp only [gaps9, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix202_0)

theorem state197 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis197) : Coedge φ coedges := by
  have hzero : φ row119 = 0 := by
    rw [eq_of_same total197]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk40 φ none hzero
  simp only [gaps40, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl
  · exact state198 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix197_0)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix197_1)
  · exact state199 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix197_2)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix197_3)
  · exact state202 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix197_4)

theorem state216 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis216) : Coedge φ coedges := by
  have hzero : φ row262 = 0 := by
    rw [eq_of_same total216]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk30 φ none hzero
  simp only [gaps30, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix216_0)

theorem state217 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis217) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total217]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix217_0)

theorem state215 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis215) : Coedge φ coedges := by
  have hzero : φ row225 = 0 := by
    rw [eq_of_same total215]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk36 φ none hzero
  simp only [gaps36, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state10 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_0)
  · exact state216 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_1)
  · exact state10 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_2)
  · exact state10 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_3)
  · exact state217 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_4)
  · exact state10 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_5)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_6)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_7)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix215_8)

theorem state213 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis213) : Coedge φ coedges := by
  have hzero : φ row251 = 0 := by
    rw [eq_of_same total213]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk22 φ none hzero
  simp only [gaps22, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix213_0)

theorem state214 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis214) : Coedge φ coedges := by
  have hzero : φ row264 = 0 := by
    rw [eq_of_same total214]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk20 φ none hzero
  simp only [gaps20, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix214_0)

theorem state212 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis212) : Coedge φ coedges := by
  have hzero : φ row225 = 0 := by
    rw [eq_of_same total212]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk36 φ none hzero
  simp only [gaps36, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state9 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_0)
  · exact state213 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_1)
  · exact state9 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_2)
  · exact state9 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_3)
  · exact state214 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_4)
  · exact state9 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_5)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_6)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_7)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix212_8)

theorem state211 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis211) : Coedge φ coedges := by
  have hzero : φ row123 = 0 := by
    rw [eq_of_same total211]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk48 φ none hzero
  simp only [gaps48, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state215 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_0)
  · exact state212 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_1)
  · exact state215 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_2)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_3)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_4)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_5)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_6)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix211_7)

theorem state196 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis196) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total196]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state204 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix196_0)
  · exact state197 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix196_1)
  · exact state211 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix196_2)

theorem state219 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis219) : Coedge φ coedges := by
  have hzero : φ row259 = 0 := by
    rw [eq_of_same total219]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk71 φ none hzero
  simp only [gaps71, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix219_0)

theorem state220 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis220) : Coedge φ coedges := by
  have hzero : φ row241 = 0 := by
    rw [eq_of_same total220]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk1 φ none hzero
  simp only [gaps1, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state25 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix220_0)

theorem state218 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis218) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total218]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk70 φ none hzero
  simp only [gaps70, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state219 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix218_0)
  · exact state100 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix218_1)
  · exact state220 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix218_2)
  · exact state197 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix218_3)

theorem state222 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis222) : Coedge φ coedges := by
  have hzero : φ row108 = 0 := by
    rw [eq_of_same total222]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk68 φ none hzero
  simp only [gaps68, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix222_0)

theorem state226 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis226) : Coedge φ coedges := by
  have hzero : φ row260 = 0 := by
    rw [eq_of_same total226]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk21 φ none hzero
  simp only [gaps21, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix226_0)

theorem state225 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis225) : Coedge φ coedges := by
  have hzero : φ row257 = 0 := by
    rw [eq_of_same total225]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk3 φ none hzero
  simp only [gaps3, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix225_0)

theorem state224 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis224) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total224]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk70 φ none hzero
  simp only [gaps70, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl
  · exact state226 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix224_0)
  · exact state12 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix224_1)
  · exact state225 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix224_2)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix224_3)

theorem state228 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis228) : Coedge φ coedges := by
  have hzero : φ row228 = 0 := by
    rw [eq_of_same total228]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk23 φ none hzero
  simp only [gaps23, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl
  · exact state0 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix228_0)

theorem state227 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis227) : Coedge φ coedges := by
  have hzero : φ row177 = 0 := by
    rw [eq_of_same total227]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk53 φ none hzero
  simp only [gaps53, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_0)
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_1)
  · exact state13 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_2)
  · exact state228 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_3)
  · exact state228 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_4)
  · exact state228 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_5)
  · exact state228 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_6)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_7)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_8)
  · exact state18 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix227_9)

theorem state223 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis223) : Coedge φ coedges := by
  have hzero : φ row166 = 0 := by
    rw [eq_of_same total223]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk44 φ none hzero
  simp only [gaps44, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl
  · exact state224 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix223_0)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix223_1)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix223_2)
  · exact state203 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix223_3)
  · exact state227 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix223_4)
  · exact state227 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix223_5)

theorem state221 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis221) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total221]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk32 φ none hzero
  simp only [gaps32, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state222 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix221_0)
  · exact state197 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix221_1)
  · exact state223 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix221_2)

theorem state195 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis195) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total195]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk34 φ none hzero
  simp only [gaps34, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state196 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix195_0)
  · exact state218 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix195_1)
  · exact state221 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix195_2)

theorem state156 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis156) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total156]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk24 φ none hzero
  simp only [gaps24, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state146 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix156_0)
  · exact state157 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix156_1)
  · exact state195 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix156_2)

theorem state20 {A : Type*} [AddCommGroup A] (φ : Row →+ A) (none : ¬HasDyadic φ) (h : Kills φ basis20) : Coedge φ coedges := by
  have hzero : φ row153 = 0 := by
    rw [eq_of_same total20]
    exact killsCombination φ _ h
  obtain ⟨g,hg,hz⟩ := walk13 φ none hzero
  simp only [gaps13, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl
  · exact state21 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix20_0)
  · exact state96 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix20_1)
  · exact state156 φ none (killsMatrix φ _ (killsSnoc h hz) _ matrix20_2)

/-- A dyadic simple cycle or a single integral coedge kernel in an arbitrary
abelian voltage cover of the grounded H15 block. -/
theorem rigidity {A : Type*} [AddCommGroup A] (φ : Row →+ A) :
    HasDyadic φ ∨ Coedge φ coedges := by
  by_cases found : HasDyadic φ
  · exact Or.inl found
  · exact Or.inr (state20 φ found (by simp [Kills, basis20]))

/-- In the second alternative all seven chord voltages are integral multiples
of one group element, with signs prescribed by one of the named coedges. -/
theorem rigidity_on_chords {A : Type*} [AddCommGroup A] (φ : Row →+ A) :
    HasDyadic φ ∨ ∃ p ∈ coedges, ∃ a : A, ∀ i, φ (unitRow i) = p.weights i • a := by
  rcases rigidity φ with yes|⟨p,hm,h⟩
  · exact Or.inl yes
  · exact Or.inr ⟨p, hm, factors_chords φ p h (of_decide_eq_true (List.all_eq_true.mp all_pivots p hm))⟩

#print axioms rigidity_on_chords

end AbelianVoltage.H15
