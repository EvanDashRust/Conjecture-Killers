import Std

namespace Erdos64.HexPetal

-- Letters 0, 1, 2 mean face sizes 5, 6, 7. Letter 3 is an unavailable petal.
def letter (word i : Nat) := (word >>> (2 * i)) % 4
def slots : List Nat := [0, 1, 2, 3, 4, 5]
def nextSlot (i : Nat) := (i+1) % 6
def countLetter (word color : Nat) := (slots.filter (fun i => letter word i == color)).length
def touch (word : Nat) : Bool :=
  slots.any (fun i => letter word i == 0 && letter word (nextSlot i) == 0)
def charged (word : Nat) : Bool :=
  decide (34 * countLetter word 0 + 17 * countLetter word 2 + 6 ≤ 54 * countLetter word 3)
def picked (mask i : Nat) := ((mask >>> i) % 2 == 1)
def perimeter16 (word mask : Nat) : Bool :=
  let ss := slots.filter (picked mask)
  ss.all (fun i => letter word i != 3) &&
    (6 + (ss.map (fun i => 3 + letter word i)).sum ==
      16 + 2 * (ss.filter (fun i => picked mask (nextSlot i))).length)

-- Sixty-four 6-bit proposed witnesses per packed row. Their construction is untrusted.
def rows : Array Nat := #[
  0,
  0,
  0,
  0,
  14432915504673466638595390079127031124623370724674238207761721656412972394813891915505601536995451851505664,
  23732336176686643561278825135227748176747093687594108129861947912134004971561917770408181063044918922969088,
  5249961993392863346222025113326487545265574903563442332430174675881575373907834389089907542722042954514432,
  36976577656537644683738756837939528660344673851993174293929897431880695808000,
  9845918275904861318097817309979337820568881243861025421096518123892944287311952315068545326373860022419456,
  9908631326257066958917609974216473021479633489732867027707632482335480293065657284713801617536585532702720,
  5249962005140792043787015389398386415689741684573055192950065720556295067960851540225219417346875106263040,
  36976577663277630145322883592335030798804832473237805155934612867389159636992,
  87592546982382938686120780775017537964186182039114157555717601522413247705257206170257457152,
  36976577602617748537295899795336835177221867167639977412113243247342367277056,
  36976577622837706930720835382342539058487773173242933849131105400142184841216,
  0,
  0,
  14506127424419069377387180437874040940494981634823592933388258813447087110226618536506348396540962870919168,
  5251361837152485720684710648817203202895887022119028740550309354155854184432782855855946339014390711320576,
  37041951020471281748756753834755927330766255051306233243912096086085848793088,
  14435575191634144243165888732494148752038655743630725594592097475015588907362859055253810166857120614449152,
  1539824510269647790498306307908753053815075740232122648776999678472953830706673951772736266102137421824,
  5161771726533321405145625293589403951549009562979717712666857435385317818936682583467406049122369851621376,
  36218597984788792557067415519221036232161071814947155889491846204763431501824,
  9848437988890780158112796458226027765008057107307350424743009537550163279291367660076066067685524910374912,
  9748908942626604464704404721333268167263167456801980814043241520289736955704815253754456640558201068060672,
  5251361823802566746179012644233194857593358268490532995606551015189643001924938609891518112386244663050240,
  37008380777644841269204770521248481281141100245525270038822290831735672274944,
  37003080325965951624082562933507330843954232158130895438702633991980548358144,
  36204463205743067670243799205231899615231109129950552681187955465242246381568,
  36994246000284112647343558129678464221648707527809239192091001030403917086720,
  0,
  0,
  14506127430293033726169673678772400311518517560036824127031715036792074023537871318942676986029959202996224,
  5251361837152485720684710619174428358142940993684856578326204943718737777721799515525836607036864453410816,
  37036650479276945792298981812758560808491255691027482511085960856412956393472,
  14435575201780082663790211594227727011591082259559400895317049596702851434848634595123193128930112488603648,
  19496278060642814475535978692790697128093428930789160537188163057890047883950322780427608747171756940197888,
  5251361823802566746179027969547789594866458259966655507880615521116253031237057950573410128863516721938432,
  37010147626499929817103359186856559627500081294704363388783701763784521547776,
  9848437988890780158112796458226027765008057107307350421749854184296474102810221122673118443430175062360064,
  9910171145051880138352120919731902069316725243524002355729131340823475833272421339250929628661377834942464,
  5251361845162437105388113468183411919288879414517578889639877853243010636281107870375345823615020001394688,
  37008380912444574604957969494609247267264764694065303361013137371149566476288,
  37003080325860639332414005746809301316031134110710729400250325164020864122880,
  36996012847559517221948300059565341038273727335198368991150977091880263614464,
  36994246094643925982370797411027289552145135320964966269403443135805002874880,
  0,
  0,
  36996012921699370556612559494918186851007461062187008109639814597981033725952,
  36994246094643925982370797411027289554271900114220831802998162435473265393664,
  6473924464345088,
  37003080324912828707396991066527704552192289523840531107236052939374705246208,
  36204463205743067670243799205231899615231109129950552681187955465241843728384,
  36994246000284112647343558129678464221648707527809239192091001030403917086720,
  0,
  37003080324070330374048533572944338032100504603369920250037426428351919161344,
  36996012847559517221948300059565341038249801231274240505438708564794898644992,
  36994246094643925982370797411027289552145135320964966269403443135805002874880,
  0,
  0,
  0,
  0,
  0]
def witness (word : Nat) := (rows[word / 64]! >>> (6 * (word % 64))) % 64
def good (word : Nat) := touch word || charged word || perimeter16 word (witness word)

set_option maxRecDepth 24000
set_option maxHeartbeats 0
def rowOK (r : Nat) := (List.range 64).all fun j => good (64*r+j)
private theorem r0 : rowOK 0 = true := by decide +kernel
private theorem r1 : rowOK 1 = true := by decide +kernel
private theorem r2 : rowOK 2 = true := by decide +kernel
private theorem r3 : rowOK 3 = true := by decide +kernel
private theorem r4 : rowOK 4 = true := by decide +kernel
private theorem r5 : rowOK 5 = true := by decide +kernel
private theorem r6 : rowOK 6 = true := by decide +kernel
private theorem r7 : rowOK 7 = true := by decide +kernel
private theorem r8 : rowOK 8 = true := by decide +kernel
private theorem r9 : rowOK 9 = true := by decide +kernel
private theorem r10 : rowOK 10 = true := by decide +kernel
private theorem r11 : rowOK 11 = true := by decide +kernel
private theorem r12 : rowOK 12 = true := by decide +kernel
private theorem r13 : rowOK 13 = true := by decide +kernel
private theorem r14 : rowOK 14 = true := by decide +kernel
private theorem r15 : rowOK 15 = true := by decide +kernel
private theorem r16 : rowOK 16 = true := by decide +kernel
private theorem r17 : rowOK 17 = true := by decide +kernel
private theorem r18 : rowOK 18 = true := by decide +kernel
private theorem r19 : rowOK 19 = true := by decide +kernel
private theorem r20 : rowOK 20 = true := by decide +kernel
private theorem r21 : rowOK 21 = true := by decide +kernel
private theorem r22 : rowOK 22 = true := by decide +kernel
private theorem r23 : rowOK 23 = true := by decide +kernel
private theorem r24 : rowOK 24 = true := by decide +kernel
private theorem r25 : rowOK 25 = true := by decide +kernel
private theorem r26 : rowOK 26 = true := by decide +kernel
private theorem r27 : rowOK 27 = true := by decide +kernel
private theorem r28 : rowOK 28 = true := by decide +kernel
private theorem r29 : rowOK 29 = true := by decide +kernel
private theorem r30 : rowOK 30 = true := by decide +kernel
private theorem r31 : rowOK 31 = true := by decide +kernel
private theorem r32 : rowOK 32 = true := by decide +kernel
private theorem r33 : rowOK 33 = true := by decide +kernel
private theorem r34 : rowOK 34 = true := by decide +kernel
private theorem r35 : rowOK 35 = true := by decide +kernel
private theorem r36 : rowOK 36 = true := by decide +kernel
private theorem r37 : rowOK 37 = true := by decide +kernel
private theorem r38 : rowOK 38 = true := by decide +kernel
private theorem r39 : rowOK 39 = true := by decide +kernel
private theorem r40 : rowOK 40 = true := by decide +kernel
private theorem r41 : rowOK 41 = true := by decide +kernel
private theorem r42 : rowOK 42 = true := by decide +kernel
private theorem r43 : rowOK 43 = true := by decide +kernel
private theorem r44 : rowOK 44 = true := by decide +kernel
private theorem r45 : rowOK 45 = true := by decide +kernel
private theorem r46 : rowOK 46 = true := by decide +kernel
private theorem r47 : rowOK 47 = true := by decide +kernel
private theorem r48 : rowOK 48 = true := by decide +kernel
private theorem r49 : rowOK 49 = true := by decide +kernel
private theorem r50 : rowOK 50 = true := by decide +kernel
private theorem r51 : rowOK 51 = true := by decide +kernel
private theorem r52 : rowOK 52 = true := by decide +kernel
private theorem r53 : rowOK 53 = true := by decide +kernel
private theorem r54 : rowOK 54 = true := by decide +kernel
private theorem r55 : rowOK 55 = true := by decide +kernel
private theorem r56 : rowOK 56 = true := by decide +kernel
private theorem r57 : rowOK 57 = true := by decide +kernel
private theorem r58 : rowOK 58 = true := by decide +kernel
private theorem r59 : rowOK 59 = true := by decide +kernel
private theorem r60 : rowOK 60 = true := by decide +kernel
private theorem r61 : rowOK 61 = true := by decide +kernel
private theorem r62 : rowOK 62 = true := by decide +kernel
private theorem r63 : rowOK 63 = true := by decide +kernel
theorem all_rows : (List.range 64).all rowOK = true := by
  change [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63].all rowOK = true
  simp only [List.all_cons, List.all_nil, r0, r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15, r16, r17, r18, r19, r20, r21, r22, r23, r24, r25, r26, r27, r28, r29, r30, r31, r32, r33, r34, r35, r36, r37, r38, r39, r40, r41, r42, r43, r44, r45, r46, r47, r48, r49, r50, r51, r52, r53, r54, r55, r56, r57, r58, r59, r60, r61, r62, r63, Bool.and_self]

theorem hex_word (w : Nat) (hw : w < 4096) :
    touch w = true ∨ charged w = true ∨ ∃ mask < 64, perimeter16 w mask = true := by
  have hr : w / 64 < 64 := by omega
  have hj : w % 64 < 64 := Nat.mod_lt _ (by decide)
  have h := List.all_eq_true.mp all_rows _ (List.mem_range.mpr hr)
  unfold rowOK at h
  have hh := List.all_eq_true.mp h _ (List.mem_range.mpr hj)
  have he : 64 * (w / 64) + w % 64 = w := by omega
  rw [he] at hh
  simp only [good, Bool.or_eq_true] at hh
  rcases hh with (ht | hc) | hp
  · exact Or.inl ht
  · exact Or.inr (Or.inl hc)
  · exact Or.inr (Or.inr ⟨witness w, Nat.mod_lt _ (by decide), hp⟩)

#print axioms hex_word
end Erdos64.HexPetal

