V='aoeuiyAE'
P=' '+V+'pbtdkgfvszxmnrljSZXCh'+'PBTDKGFVWYHMNRL'
soft=dict(zip('pbtdkgfvszxmnrl','PBTDKGFVWYHMNRL'))
def phones(s,d):
 c=[];mid=[];stress=[];ls=0
 for j,x in enumerate(s):
  if x in '_':continue
  if x in 'ˈˌ':ls=1;continue
  if x=='ʲ':
   if c: c[-1]=soft.get(c[-1],c[-1]);mid[-1]=(mid[-1]+(d[:j].sum()+d[j]/2))*.5
   continue
  if x in '"':continue
  u={'ɑ':'a','ʌ':'A','ə':'A','ɪ':'i','ɛ':'E','ɵ':'o','ɡ':'g','ɭ':'l','ʃ':'S','ʒ':'Z','ʑ':'Z','ɕ':'X'}.get(x,x)
  if u not in P:u=' '
  m=(d[:j].sum()+d[j]/2)
  if c and ((u==c[-1] and u not in V) or (c[-1]=='t' and u in 'sS')):
   if u!=c[-1]: c[-1]='C' if u=='S' else 'h'
   mid[-1]=(mid[-1]+m)*.5;continue
  if ls and u in V:m-=2.2
  c.append(u);mid.append(m);stress.append(ls);ls=0
 return ''.join(c),mid,stress
