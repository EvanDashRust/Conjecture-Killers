from pathlib import Path
p=Path(__file__).with_name('VoltageBarbell.lean')
with p.open('a',encoding='utf-8') as f:
 def put(x=''):f.write(x+'\n')
 def mk(name,long,ori):
  labels=['(false,false)','(true,false)','(false,true)','(true,true)'] if long else ['false','true']
  # (zone, sheet, reverse): start singleton followed by interiors.
  if long:
   bl=[('left',0,0),('onA',0,0),('left',1,0),('onP',1,0),('right',1,0),('onB',1,0),('right',3,0),('onP',3,1),('left',3,0),('onA',2,1),('left',2,0),('onP',2,0),('right',2,0),('onB',0,1),('right',0,0),('onP',0,1)]
   moves=[('aCircuit','0',0),('connector','t',0),('bCircuit','t',0),('connector','(t+u)',1),('aCircuit','u',1),('connector','u',0),('bCircuit','0',1),('connector','0',1)]
  else:
   bl=[('left',0,0),('onA',0,0),('left',1,0),('onP',1,0),('right',1,0),('onB',0 if ori else 1,ori),('right',0,0),('onP',0,1)]
   moves=[('aCircuit','0',0),('connector','t',0),('bCircuit','0' if ori else 't',ori),('connector','0',1)]
  key='(Bool × Bool)' if long else 'Bool'
  val='(four t u)' if long else '(two t)'
  iv='(four_distinct ht hu hs ho)' if long else '(two_distinct ht)'
  put(f'private def {name}Plan : List (Block {key}) :=')
  for i in range(0,len(bl),2):
   vals=[f'⟨.{z},{labels[s]},{"true" if r else "false"}⟩' for z,s,r in bl[i:i+2]]
   put(('  ['if i==0 else '   ')+','.join(vals)+(']'if i+2==len(bl)else ','))
  put()
  args=('(ht : t ≠ 0) (hu : u ≠ 0) (hs : u ≠ t) (ho : u ≠ -t)'if long else '(ht : t ≠ 0) (agree : u = '+('t' if ori else '-t')+')')
  target=('2*L a b p'if long else'L a b p')
  put(f'private theorem {name} [AddCommGroup A] {{G : SimpleGraph V}} {{t u : A}}')
  put(f'    (cfg : Configuration G a b p t u) {args} :')
  put(f'    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = {target} := by')
  put(f'  let xs := render cfg.point {val} {name}Plan')
  put(f'  have hd : xs.Nodup := unique_render cfg.point cfg.injective {val} {iv} {name}Plan (by decide)')
  put(f'  have size : xs.length = {target} := by')
  put(f'    dsimp only [xs]')
  put(f'    rw [render_length]')
  put(f'    simp [{name}Plan, width, L] <;> omega')
  put('  have hn : xs ≠ [] := by')
  put('    intro eq; rw [eq] at size; simp [L] at size')
  put('  have head : xs.head hn = left cfg.point 0 := by')
  put(f'    simp [xs, render, {name}Plan, chunk, '+('four'if long else'two')+']')
  put('  have walk :=')
  for i,(key,g,back) in enumerate(moves):
   put('    '+'  '*i+f'((cfg.{key} {g})'+('.flip'if back else '')+'.prepend')
  put('    '+'  '*len(moves)+'(List.IsChain.singleton (R:=G.Adj) (left cfg.point 0))'+')'*len(moves))
  put('  have chain : (xs ++ [xs.head hn]).IsChain G.Adj := by')
  put('    rw [head]')
  eqs=', add_comm u t' if long else ', agree'
  put('    simpa [xs, render, '+name+'Plan, chunk, '+('four'if long else'two')+', List.append_assoc'+eqs+'] using walk')
  put('  obtain ⟨v,c,hc,hl⟩ := actual_cycle xs hn (by rw [size]; unfold L; omega) hd chain')
  put('  exact ⟨v,c,hc,hl.trans size⟩')
  put()
 mk('long',True,False);mk('same',False,True);mk('opposite',False,False)
