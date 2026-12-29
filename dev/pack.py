import numpy as np,base64,zlib
m=np.load('model.npz');a=[]
for i in range(5):
 w=m['arr_'+str(i)];
 if i in (1,2,4):w=w.T
 scale=[.047,.048,.024,.021,.036][i];a.append(np.rint(w/scale).astype('b').tobytes())
s=base64.b85encode(zlib.compress(b''.join(a),9));print(len(s));words={}
for w in open('words').read().split():
 if not all('а'<=c<='я' for c in w.lower()):continue
 if sum(c.isupper() for c in w)!=1 or not any(c in 'АОУЫЭЯЮИЕ' for c in w):continue
 words[w.lower()]=w
words={k:v for k,v in words.items() if [c for c in v if c.lower() in 'аоуыэяюие'][-2:-1] and [c for c in v if c.lower() in 'аоуыэяюие'][-2].islower()}
print(len(words))
front=open('front').read().replace('LIST',repr(base64.b85encode(zlib.compress(' '.join(sorted(words.values())).encode('cp1251'),9))))
with open('small_ru.py','w') as f:
 f.write(front);print('mean =',m['mean'].tolist(),file=f);print('raw=iter(array.array("b",zlib.decompress(base64.b85decode('+repr(s)+'))))',file=f);print('''def matrix(n,m,s):return [[next(raw)*s for _ in range(m)] for _ in range(n)]
A=matrix(189,56,.047);B=matrix(48,56,.048);C=matrix(40,48,.024)
D=matrix(142,15,.021);Z=matrix(2,15,.036)''',file=f);f.write(open('back').read())
