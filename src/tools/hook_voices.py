# Makes hook_voices.mp3: kid-like voices calling out the mood words (espeak-ng via pip install espeakng-loader). Run from src/tools/.
import numpy as np, random, subprocess, wave
from voices_tts import say, SR
random.seed(7); np.random.seed(7)
OUT=44100; L=int(3.8*OUT)
mix=np.zeros((L,2),np.float32)
def kid(word):
    v=random.choice(['en-us+f1','en-us+f2','en-us+f3','en-us+f4','en-us+f5','en+f3','en+f4','en-us+m3'])
    a=say(word+'!',v,rate=random.randint(200,260),pitch=random.randint(80,99),rng=random.randint(70,99))
    k=random.uniform(1.15,1.32)          # shift up: smaller, higher, kid-like
    n=int(len(a)*OUT/SR/k)
    a=np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a).astype(np.float32)
    f=np.ones_like(a); m=min(200,len(a)//4); f[:m]=np.linspace(0,1,m); f[-m:]=np.linspace(1,0,m)
    return a*f
def place(a,t,g,pan):
    i=int(t*OUT); j=min(L,i+len(a))
    if i>=L: return
    mix[i:j,0]+=a[:j-i]*g*(1-pan); mix[i:j,1]+=a[:j-i]*g*pan
W=[('GOOD',1692),('ROUGH',1785),('WILD',1877),('UGH',1969),('BAD',2018),('PEACHY',2046),('SO-SO',2074),('ICONIC',2102),('LONG',2129),('CHAOTIC',2157),('BLESSED',2185),('GLORIOUS',2212),('HORRIBLE',2240),('SWIMMINGLY',2268),('FANTASTIC',2295),('ADORED',2323),('MEH',2351),('EXHAUSTING',2378),('UNREAL',2406),('A LOT',2434)]
words=[w.lower().replace('so-so','so so') for w,_ in W]
# each mood said as it lands
for w,t in W:
    place(kid(w.lower().replace('so-so','so so')),t/1000-0.04,random.uniform(.55,.85),random.uniform(.2,.8))
# a few kids repeat favourites a beat later
for w,t in random.sample(W,8):
    place(kid(w.lower().replace('so-so','so so')),t/1000+random.uniform(.12,.35),random.uniform(.3,.45),random.uniform(.1,.9))
# murmur bed: many quiet overlapping voices
bed=np.zeros_like(mix)
for _ in range(40):
    w=random.choice(words+['my day','so good','ugh','it was','okay','sooo long','the best'])
    a=kid(w); t=random.uniform(1.25,3.1); i=int(t*OUT); j=min(L,i+len(a)); p=random.random()
    bed[i:j,0]+=a[:j-i]*(1-p); bed[i:j,1]+=a[:j-i]*p
# soften the bed (one-pole lowpass) and fade it
for c in range(2):
    y=0.0; x=bed[:,c]
    for n in range(len(x)): y+=0.35*(x[n]-y); x[n]=y
env=np.clip(np.minimum((np.arange(L)/OUT-1.2)/0.4,(3.5-np.arange(L)/OUT)/0.6),0,1)
mix+=bed*0.22*env[:,None]
# small-room reverb
ir=(np.random.randn(int(.35*OUT))*np.exp(-np.linspace(0,7,int(.35*OUT)))).astype(np.float32)*0.05
for c in range(2):
    mix[:,c]+=np.convolve(mix[:,c],ir)[:L]*0.6
mix*=0.7/np.abs(mix).max()
mix[-int(.3*OUT):]*=np.linspace(1,0,int(.3*OUT))[:,None]
pcm=(mix*32767).astype(np.int16)
with wave.open('/tmp/hook_voices.wav','wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(OUT); f.writeframes(pcm.tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/hook_voices.wav','-b:a','128k','hook_voices.mp3'],check=True)
print('ok')
