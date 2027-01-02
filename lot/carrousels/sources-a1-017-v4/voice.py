import sys,numpy as np,soundfile as sf
exec(open('/tmp/nc/content.py').read())
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/kokoro/kokoro-v1.0.onnx','/tmp/kokoro/voices-v1.0.bin')
for n in map(int,sys.argv[1:]):
    out=[]
    for l in V[n]:
        if ', blank,' in l:
            a,_=k.create("I'm",voice='af_heart',speed=.9,lang='en-us'); b,_=k.create("the bus. I'm arriving at six.",voice='af_heart',speed=.9,lang='en-us')
            x=np.concatenate([a,np.zeros(24000),b])
        else: x,_=k.create(l,voice='af_heart',speed=.9,lang='en-us')
        out+=[x,np.zeros(int(.45*24000))]
    sf.write(f'/tmp/nc/{n}.wav',np.concatenate(out[:-1]).astype('float32'),24000)
