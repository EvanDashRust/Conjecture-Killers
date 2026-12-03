import WidthRows000
import WidthRows008
import WidthRows016
import WidthRows024
import WidthRows032
import WidthRows040
import WidthRows048
import WidthRows056
import WidthRows064
import WidthRows072
import WidthRows080
import WidthRows088
import WidthRows096
import WidthRows104
import WidthRows112
import WidthRows120
import WidthRows128
import WidthRows136
import WidthRows144
import WidthRows152
import WidthRows160
import WidthRows168
import WidthRows176
import WidthRows184
import WidthRows192
import WidthRows200
import WidthRows208
import WidthRows216
import WidthRows224
import WidthRows232
import WidthRows240
import WidthRows248
import WidthRows256
import WidthRows264
import WidthRows272
import WidthRows280
import WidthRows288
import WidthRows296
import WidthRows304
import WidthRows312
import WidthRows320
import WidthRows328
import WidthRows336
import WidthRows344
import WidthRows352
import WidthRows360
import WidthRows368
import WidthRows376
import WidthRows384
import WidthRows392
import WidthRows400
import WidthRows408
import WidthRows416
import WidthRows424
import WidthRows432
import WidthRows440
import WidthRows448
import WidthRows456
namespace WidthThree
set_option maxRecDepth 20000
set_option maxHeartbeats 8000000
private theorem a0 : layer 0 = [p0] := rfl
private theorem a1 : layer 1 = [p1] := by
  rw [show 1 = 0+1 from rfl, layer, a0, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c0, List.nil_append, List.cons_append]
private theorem a2 : layer 2 = [p2,p3] := by
  rw [show 2 = 1+1 from rfl, layer, a1, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c1, List.nil_append, List.cons_append]
private theorem a3 : layer 3 = [p4,p5,p6,p7,p8,p9,p10,p11] := by
  rw [show 3 = 2+1 from rfl, layer, a2, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c2,c3, List.nil_append, List.cons_append]
private theorem a4 : layer 4 = [p12,p13,p14,p15,p16,p17,p18,p19,p20,p21,p22,p23,p24,p25,p26,p27] := by
  rw [show 4 = 3+1 from rfl, layer, a3, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c4,c5,c6,c7,c8,c9,c10,c11, List.nil_append, List.cons_append]
private theorem a5 : layer 5 = [p28,p29,p30,p31,p32,p33,p34,p35,p36,p37,p38,p39,p40,p41,p42,p43,p44,p45,p46,p47,p48,p49,p50,p51] := by
  rw [show 5 = 4+1 from rfl, layer, a4, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c12,c13,c14,c15,c16,c17,c18,c19,c20,c21,c22,c23,c24,c25,c26,c27, List.nil_append, List.cons_append]
private theorem a6 : layer 6 = [p52,p53,p54,p55,p56,p57,p58,p59,p60,p61,p62,p63,p64,p65,p66,p67,p68,p69,p70,p71,p72,p73,p74,p75] := by
  rw [show 6 = 5+1 from rfl, layer, a5, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c28,c29,c30,c31,c32,c33,c34,c35,c36,c37,c38,c39,c40,c41,c42,c43,c44,c45,c46,c47,c48,c49,c50,c51, List.nil_append, List.cons_append]
private theorem a7 : layer 7 = [p76,p77,p78,p79,p80,p81,p82,p83,p84,p85,p86,p87,p88,p89,p90,p91,p92,p93,p94,p95,p96,p97,p98,p99] := by
  rw [show 7 = 6+1 from rfl, layer, a6, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c52,c53,c54,c55,c56,c57,c58,c59,c60,c61,c62,c63,c64,c65,c66,c67,c68,c69,c70,c71,c72,c73,c74,c75, List.nil_append, List.cons_append]
private theorem a8 : layer 8 = [p100,p101,p102,p103,p104,p105,p106,p107,p108,p109,p110,p111,p112,p113,p114,p115,p116,p117,p118,p119,p120,p121,p122,p123,p124,p125,p126,p127,p128,p129,p130,p131,p132,p133,p134,p135,p136,p137,p138,p139,p140,p141,p142,p143,p144,p145,p146,p147,p148,p149,p150,p151,p152,p153,p154,p155,p156,p157,p158,p159,p160,p161,p162,p163,p164,p165,p166,p167,p168,p169,p170,p171] := by
  rw [show 8 = 7+1 from rfl, layer, a7, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c76,c77,c78,c79,c80,c81,c82,c83,c84,c85,c86,c87,c88,c89,c90,c91,c92,c93,c94,c95,c96,c97,c98,c99, List.nil_append, List.cons_append]
private theorem a9 : layer 9 = [p172,p173,p174,p175,p176,p177,p178,p179,p180,p181,p182,p183,p184,p185,p186,p187,p188,p189,p190,p191,p192,p193,p194,p195,p196,p197,p198,p199,p200,p201,p202,p203,p204,p205,p206,p207,p208,p209,p210,p211,p212,p213,p214,p215,p216,p217,p218,p219,p220,p221,p222,p223,p224,p225,p226,p227,p228,p229,p230,p231,p232,p233,p234,p235,p236,p237,p238,p239,p240,p241,p242,p243,p244,p245,p246,p247,p248,p249,p250,p251,p252,p253,p254,p255,p256,p257,p258,p259,p260,p261,p262,p263,p264,p265,p266,p267,p268,p269,p270,p271,p272,p273,p274,p275,p276,p277,p278,p279,p280,p281,p282,p283,p284,p285,p286,p287,p288,p289,p290,p291,p292,p293,p294,p295,p296,p297,p298,p299,p300,p301,p302,p303,p304,p305,p306,p307,p308,p309,p310,p311,p312,p313,p314,p315] := by
  rw [show 9 = 8+1 from rfl, layer, a8, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c100,c101,c102,c103,c104,c105,c106,c107,c108,c109,c110,c111,c112,c113,c114,c115,c116,c117,c118,c119,c120,c121,c122,c123,c124,c125,c126,c127,c128,c129,c130,c131,c132,c133,c134,c135,c136,c137,c138,c139,c140,c141,c142,c143,c144,c145,c146,c147,c148,c149,c150,c151,c152,c153,c154,c155,c156,c157,c158,c159,c160,c161,c162,c163,c164,c165,c166,c167,c168,c169,c170,c171, List.nil_append, List.cons_append]
private theorem a10 : layer 10 = [p316,p317,p318,p319,p320,p321,p322,p323,p324,p325,p326,p327,p328,p329,p330,p331,p332,p333,p334,p335,p336,p337,p338,p339,p340,p341,p342,p343,p344,p345,p346,p347,p348,p349,p350,p351,p352,p353,p354,p355,p356,p357,p358,p359,p360,p361,p362,p363,p364,p365,p366,p367,p368,p369,p370,p371,p372,p373,p374,p375,p376,p377,p378,p379,p380,p381,p382,p383,p384,p385,p386,p387,p388,p389,p390,p391,p392,p393,p394,p395,p396,p397,p398,p399,p400,p401,p402,p403,p404,p405,p406,p407,p408,p409,p410,p411,p412,p413,p414,p415,p416,p417,p418,p419,p420,p421,p422,p423,p424,p425,p426,p427,p428,p429,p430,p431,p432,p433,p434,p435,p436,p437,p438,p439,p440,p441,p442,p443,p444,p445,p446,p447,p448,p449,p450,p451,p452,p453,p454,p455,p456,p457,p458,p459] := by
  rw [show 10 = 9+1 from rfl, layer, a9, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c172,c173,c174,c175,c176,c177,c178,c179,c180,c181,c182,c183,c184,c185,c186,c187,c188,c189,c190,c191,c192,c193,c194,c195,c196,c197,c198,c199,c200,c201,c202,c203,c204,c205,c206,c207,c208,c209,c210,c211,c212,c213,c214,c215,c216,c217,c218,c219,c220,c221,c222,c223,c224,c225,c226,c227,c228,c229,c230,c231,c232,c233,c234,c235,c236,c237,c238,c239,c240,c241,c242,c243,c244,c245,c246,c247,c248,c249,c250,c251,c252,c253,c254,c255,c256,c257,c258,c259,c260,c261,c262,c263,c264,c265,c266,c267,c268,c269,c270,c271,c272,c273,c274,c275,c276,c277,c278,c279,c280,c281,c282,c283,c284,c285,c286,c287,c288,c289,c290,c291,c292,c293,c294,c295,c296,c297,c298,c299,c300,c301,c302,c303,c304,c305,c306,c307,c308,c309,c310,c311,c312,c313,c314,c315, List.nil_append, List.cons_append]
private theorem a11 : layer 11 = [] := by
  rw [show 11 = 10+1 from rfl, layer, a10, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c316,c317,c318,c319,c320,c321,c322,c323,c324,c325,c326,c327,c328,c329,c330,c331,c332,c333,c334,c335,c336,c337,c338,c339,c340,c341,c342,c343,c344,c345,c346,c347,c348,c349,c350,c351,c352,c353,c354,c355,c356,c357,c358,c359,c360,c361,c362,c363,c364,c365,c366,c367,c368,c369,c370,c371,c372,c373,c374,c375,c376,c377,c378,c379,c380,c381,c382,c383,c384,c385,c386,c387,c388,c389,c390,c391,c392,c393,c394,c395,c396,c397,c398,c399,c400,c401,c402,c403,c404,c405,c406,c407,c408,c409,c410,c411,c412,c413,c414,c415,c416,c417,c418,c419,c420,c421,c422,c423,c424,c425,c426,c427,c428,c429,c430,c431,c432,c433,c434,c435,c436,c437,c438,c439,c440,c441,c442,c443,c444,c445,c446,c447,c448,c449,c450,c451,c452,c453,c454,c455,c456,c457,c458,c459, List.nil_append, List.cons_append]
private theorem stops : layer 11 = [] := a11
private theorem open1 : (layer 1).all (fun p => !p.boundary.isEmpty) = true := by rw [a1]; decide +kernel
private theorem open2 : (layer 2).all (fun p => !p.boundary.isEmpty) = true := by rw [a2]; decide +kernel
private theorem open3 : (layer 3).all (fun p => !p.boundary.isEmpty) = true := by rw [a3]; decide +kernel
private theorem open4 : (layer 4).all (fun p => !p.boundary.isEmpty) = true := by rw [a4]; decide +kernel
private theorem open5 : (layer 5).all (fun p => !p.boundary.isEmpty) = true := by rw [a5]; decide +kernel
private theorem open6 : (layer 6).all (fun p => !p.boundary.isEmpty) = true := by rw [a6]; decide +kernel
private theorem open7 : (layer 7).all (fun p => !p.boundary.isEmpty) = true := by rw [a7]; decide +kernel
private theorem open8 : (layer 8).all (fun p => !p.boundary.isEmpty) = true := by rw [a8]; decide +kernel
private theorem open9 : (layer 9).all (fun p => !p.boundary.isEmpty) = true := by rw [a9]; decide +kernel
private theorem open10 : (layer 10).all (fun p => !p.boundary.isEmpty) = true := by rw [a10]; decide +kernel
private theorem unfinished : ∀ i : Fin 11, 0 < i.val →
    (layer i.val).all (fun p => !p.boundary.isEmpty) = true := by
  intro i hi
  have h := i.isLt
  have cases : i.val = 1 ∨ i.val = 2 ∨ i.val = 3 ∨ i.val = 4 ∨ i.val = 5 ∨ i.val = 6 ∨ i.val = 7 ∨ i.val = 8 ∨ i.val = 9 ∨ i.val = 10 := by omega
  rcases cases with h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8 | h9 | h10
  · rw [h1]; exact open1
  · rw [h2]; exact open2
  · rw [h3]; exact open3
  · rw [h4]; exact open4
  · rw [h5]; exact open5
  · rw [h6]; exact open6
  · rw [h7]; exact open7
  · rw [h8]; exact open8
  · rw [h9]; exact open9
  · rw [h10]; exact open10
private theorem stopsAfter (r : Nat) : layer (11+r) = [] := by
  induction r with
  | zero => exact stops
  | succ r ih => simp [layer,ih]

/-- A nonempty finished width-three construction, or even its first eleven
vertices, already witnesses a cycle of length four or eight in the host. -/
theorem four_or_eight {host : Nat → Nat → Bool} {n : Nat} {p : Prefix}
    (history : BuildsIn host n p) (nonempty : 0 < n)
    (doneOrLong : p.boundary = [] ∨ 11 ≤ n) :
    ∃ xs : List Nat, smallCycle host xs = true := by
  apply Classical.byContradiction
  intro hn
  have hmem := inLayer (fun xs h => hn ⟨xs,h⟩) history
  by_cases long : 11 ≤ n
  · have hn' : n = 11+(n-11) := by omega
    rw [hn',stopsAfter] at hmem
    exact List.not_mem_nil hmem
  · have e : p.boundary = [] := doneOrLong.resolve_right long
    have h := List.all_eq_true.mp (unfinished ⟨n,by omega⟩ nonempty) p hmem
    simp [e] at h

end WidthThree
