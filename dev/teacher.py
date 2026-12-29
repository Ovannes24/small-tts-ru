import numpy as np,onnx,json,onnxruntime as ort,os,time
from piper_phonemize import phonemize_espeak
P=json.load(open('ru.json'))['phoneme_id_map']
def setup():
 global sess
 if not os.path.exists('al.onnx'):
  m=onnx.load('ru.onnx'); m.graph.output.append(onnx.helper.make_tensor_value_info('/Ceil_output_0',onnx.TensorProto.FLOAT,[1,1,'phones'])); onnx.save(m,'al.onnx')
 so=ort.SessionOptions();so.intra_op_num_threads=1;so.inter_op_num_threads=1;so.log_severity_level=3
 sess=ort.InferenceSession('al.onnx',so,providers=['CPUExecutionProvider'])
def run(t):
 codes='^_'+''.join(c+'_' for c in t if c in P)+'$'
 x=np.array([[P[c][0] for c in codes]],dtype=np.int64)
 a,d=sess.run(None,{'input':x,'input_lengths':np.array([x.shape[1]]),'scales':np.array([.38,1.04,.16],np.float32)})
 return a.flatten(),d.flatten().astype(int),codes
if __name__=='__main__':
 setup();t=''.join(phonemize_espeak('Мама мыла раму.','ru')[0]);start=time.time();a,d,codes=run(t);print(time.time()-start,len(a)/22050,len(a),sum(d),codes);i=0
 for n,c in zip(d,codes):
  b=a[i*256:(i+n)*256];i+=n
  r=np.abs(np.fft.rfft(b*np.hanning(len(b)),n=8192)); print(c,n,i,round(np.std(b),4), *(int(r[int(q*8192/22050):int(w*8192/22050)].max()) for q,w in [(0,300),(300,550),(550,900),(900,1500),(1500,2500),(2500,3500),(3500,6000)]))
