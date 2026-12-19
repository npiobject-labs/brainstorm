import numpy as np, wave, sys
SR=44100; bpm=165; b=60/bpm; t0=0.35
D=float(sys.argv[1]); N=int(SR*D); out=np.zeros(N)
def tone(f,t0,dur,amp,parts,dec):
    n=int(SR*dur); t=np.arange(n)/SR
    env=np.minimum(t/0.004,1)*np.exp(-t*dec)
    s=sum(a*np.sin(2*np.pi*f*k*t) for k,a in parts)
    i=int(SR*t0); m=max(0,min(n,N-i)); out[i:i+m]+=amp*(s*env)[:m]
F={'C5':523.25,'D5':587.33,'E5':659.25,'F5':698.46,'G5':783.99,'C6':1046.5,
   'C3':130.81,'F2':87.31,'G2':98.0,'E3':164.81,'C4':261.63,'E4':329.63,'G4':392.0,'B3':246.94,'D4':293.66,'F4':349.23,'A3':220.0}
q,h,w,e=1,2,4,.5
mel=[('E5',q),('E5',q),('E5',h),('E5',q),('E5',q),('E5',h),('E5',q),('G5',q),('C5',1.5),('D5',e),('E5',w),
     ('F5',q),('F5',q),('F5',1.5),('F5',e),('F5',q),('E5',q),('E5',q),('E5',e),('E5',e),
     ('G5',q),('G5',q),('F5',q),('D5',q),('C5',h),('C5',e),('E5',e),('G5',e),('C6',e)]
caja=[(1,1),(2,.25),(3,.12),(4.2,.05)]
t=t0
for n,d in mel:
    tone(F[n],t,2,0.30,caja,4.5); tone(F[n]*2,t,1.2,0.10,[(1,1),(2.76,.3)],6); t+=d*b
arm='CCCCCCCCFFCCGGCC'
ac={'C':('C3',('E4','G4','C4')),'F':('F2',('F4','A3','C4')),'G':('G2',('B3','D4','F4'))}
for i,a in enumerate(arm):
    th=t0+i*2*b; ba,ch=ac[a]
    tone(F[ba],th,1.2,0.20,[(1,1),(2,.3)],2.5)
    for n in ch: tone(F[n],th+b,0.9,0.055,caja,4)
tf=t0+32*b
for n in ('C3','E3','C4','E4','G4'): tone(F[n],tf,D-tf,0.08,[(1,1),(2,.2)],0.55)
rng=np.random.default_rng(5)
for k in range(128):
    i=int(SR*(t0+k*b/4)); n=int(SR*.12); tt=np.arange(n)/SR
    nz=np.diff(np.concatenate([[0],rng.standard_normal(n)]))
    s=nz*np.exp(-tt*30)*(1+0.6*np.sin(2*np.pi*40*tt))
    m=max(0,min(n,N-i)); out[i:i+m]+=(0.05 if k%4==0 else 0.035 if k%2==0 else 0.02)*s[:m]
for dly,g in ((0.031,.33),(0.047,.26),(0.073,.2),(0.11,.14),(0.17,.09)):
    k=int(SR*dly); out[k:]+=g*out[:-k]
out=out/np.max(np.abs(out))*0.25
st=np.stack([out,np.roll(out,int(SR*.012))],1)
wv=wave.open('musica5.wav','wb'); wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR)
wv.writeframes((st*32767).astype('<i2').tobytes()); wv.close()
print('melodía termina en', round(tf,2),'s')
