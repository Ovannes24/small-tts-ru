from teacher import *
import random,re,multiprocessing as mp
random.seed(432)
words=[s.split()[0] for s in open('freq') if re.fullmatch('[а-яё]+',s.split()[0])][:13000]
def sentence():
 w=[random.choice(words[:random.choice([250,2500,10000])]) for i in range(7)]
 return ' '.join(w)+random.choice('.......?!')
texts=[sentence() for _ in range(380)]
def make(i):
 text=texts[i]; t=''.join(phonemize_espeak(text,'ru')[0]);a,d,s=run(t);np.savez('data/%04d'%i,a=a,d=d,s=s,text=text)
if __name__=='__main__':
 with mp.Pool(3,initializer=setup) as pool:
  for i,_ in enumerate(pool.imap(make,range(len(texts)))):
   if i%50==0:print(i,flush=True)
