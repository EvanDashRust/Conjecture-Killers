from mixed_clean_probe import *
for B in path_list(g,V,1,2):
 for q in [pp for z in B if 0 not in B or 0==z for pp in path_list(g,(V-set(B))|{z},0,z)]:
  if len(B)==4:
   for rest in range(8,15):
    b=len(B)+rest;stem=len(q)-1;I=28-b-stem
    if 6<=I<=14:
     print(B,q,b,rest,stem,I);quit()
