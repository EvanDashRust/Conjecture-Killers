import H7AMethods

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7A

def row000 : Row := row (-1) 0 (-1)

def row001 : Row := row (-1) 0 0

def row002 : Row := row (-1) 0 1

def row003 : Row := row (-1) 1 0

def row004 : Row := row 0 (-1) (-1)

def row005 : Row := row 0 (-1) 0

def row006 : Row := row 0 (-1) 1

def row007 : Row := row 0 0 (-1)

def row008 : Row := row 0 0 0

def row009 : Row := row 0 0 1

def row010 : Row := row 0 1 (-1)

def row011 : Row := row 0 1 0

def row012 : Row := row 0 1 1

def row013 : Row := row 1 (-1) 0

def row014 : Row := row 1 0 0

def row015 : Row := row 1 0 1

def row016 : Row := row 1 1 0

def basis0 : List Row := [row014, row011, row009]

def basis1 : List Row := [row015, row011]

def basis2 : List Row := [row014, row009]

def basis3 : List Row := [row014, row011]

def basis4 : List Row := [row013, row009]

def basis5 : List Row := [row011, row009]

def basis6 : List Row := []

def basis7 : List Row := [row015]

def basis8 : List Row := [row015, row012]

def basis9 : List Row := [row014]

def basis10 : List Row := [row014, row012]

def basis11 : List Row := [row014, row010]

def basis12 : List Row := [row009]

def gaps0 : List Row := [row000, row001, row007]

def gaps1 : List Row := [row001, row003, row005]

def gaps2 : List Row := [row004, row005, row006, row007]

def gaps3 : List Row := [row007]

def gaps4 : List Row := [row007]

def kind0 : Pattern := ⟨(0, 5), row014, 0⟩

def kind1 : Pattern := ⟨(1, 3), row016, 0⟩

def kind2 : Pattern := ⟨(2, 4), row002, 0⟩

def kind3 : Pattern := ⟨(3, 5), row011, 1⟩

def kind4 : Pattern := ⟨(4, 6), row009, 2⟩

def coedges : List Pattern := [kind0, kind1, kind2, kind3, kind4]

theorem all_pivots : coedges.all (fun p => decide (p.weights p.pivot * p.weights p.pivot = 1)) = true := by decide +kernel

end AbelianVoltage.H7A
