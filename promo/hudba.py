import numpy as np,wave
sr=44100;D=42.0;N=int(sr*D);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(4)
def add(x,t,g=1,p=0):
    i=int(t*sr);n=min(len(x),N-i)
    if n>0:L[i:i+n]+=x[:n]*g*np.sqrt((1-p)/2)*1.41;R[i:i+n]+=x[:n]*g*np.sqrt((1+p)/2)*1.41
T=lambda d:np.arange(int(d*sr))/sr
f=lambda m:440*2**((m-69)/12)
def lp(x,a):
    F=np.fft.rfft(x,len(x)*1);q=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(F/(1+(q/a)**4)**.5,len(x))
def saw(fr,t):return 2*((fr*t)%1)-1
def pluck(m,d=.5,c=3200):t=T(d);return lp((saw(f(m),t)+saw(f(m)*1.004,t)*.8+np.sin(2*np.pi*f(m)*2*t)*.4),c)*np.exp(-t*7)*(1-np.exp(-t*900))
def bell(m,d=1.6):t=T(d);return (np.sin(2*np.pi*f(m)*t+1.6*np.exp(-t*5)*np.sin(2*np.pi*f(m)*3.01*t)))*np.exp(-t*3.2)
def pad(ms,d,c=1400):
    t=T(d);x=sum(saw(f(m)*k,t+rng.random()) for m in ms for k in(1,1.006,.994));return lp(x,c)*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.35)/len(ms)
def bas(m,d=.24):t=T(d);return (np.sin(2*np.pi*f(m)*t)+.35*lp(saw(f(m),t),600))*np.exp(-t*4)*np.minimum(1,(d-t)/.02)
def kick():t=T(.32);return np.sin(2*np.pi*(46*t+ (140/28)*(1-np.exp(-t*28))))*np.exp(-t*9)
def clap():t=T(.22);n=rng.normal(size=len(t));n-=lp(n,900);return n*(np.exp(-t*26)+.5*np.exp(-np.abs(t-.012)*220))
def hat(o=0):t=T(.2 if o else .05);n=rng.normal(size=len(t));n-=lp(n,7000);return n*np.exp(-t*(18 if o else 80))
def rise(d):t=T(d);n=rng.normal(size=len(t));return (n-lp(n,1200))*(t/d)**2.6+.5*np.sin(2*np.pi*(180*t+260*t*t/d))*(t/d)**3
def boom():t=T(2.2);n=lp(rng.normal(size=len(t)),500);return np.sin(2*np.pi*(38*t+3.2*(1-np.exp(-t*16))))*np.exp(-t*2)+n*np.exp(-t*3.4)*1.6
def svist(d=.28):t=T(d);n=rng.normal(size=len(t));return (n-lp(n,2200))*np.sin(np.pi*t/d)**2
A=[[57,60,64,67],[53,57,60,64],[48,55,60,64],[55,59,62,67]];B=[33,29,36,31]   # Am7 F C G
# úvod
add(pad([45,52,57,64],4.2,700),0,.10);add(svist(.8),.2,.25);add(boom(),1.0,.8);
for k,m in enumerate([76,72,69,76,79,81]):add(bell(m),1.5+k*.375,.10,(-1)**k*.5)
add(rise(1.5),2.5,.22)
# hlavní část: 4 až 37 s, 120 dob za minutu, takt 2 s
for b in range(33//2+1):
    t0=4+b*2
    if t0>=37:break
    ch=A[b%4];r=B[b%4];sil=1 if t0>=10 else .8
    add(pad([m+0 for m in ch],2.05,1500 if t0>=10 else 1000),t0,.085)
    for i in range(16):
        t=t0+i*.125
        if t>=37:break
        m=ch[[0,2,1,3,2,1,3,0,1,2,3,1,0,3,2,1][i]]+12+(12 if i in(3,11,14) else 0);add(pluck(m),t,.062*sil,.6*np.sin(i*1.3+b));add(pluck(m,.4,2000),t+.1875,.022,-.6*np.sin(i*1.3+b))
        if t0>=10 or i%2==0:add(hat(i%4==2),t,.05 if i%4==2 else .03,.3)
        if i%4!=0:add(bas(r+(12 if i%8==7 else 0)),t,.16*sil)
    for i in range(4):
        if t0+i*.5<37:add(kick(),t0+i*.5,.62)
        if i%2 and t0+i*.5<37:add(clap(),t0+i*.5,.17)
    if t0>=10:
        mel=[[76,None,79,81],[81,79,76,None],[79,None,76,72],[74,76,79,83]][b%4]
        for i,m in enumerate(mel):
            if m:add(bell(m,1.2),t0+i*.5,.085,.25)
for t in range(10,36,4):add(svist(.4),t-.3,.22);add(boom(),t,.28)
for i in range(8):add(svist(.2),4+i*.5-.1,.12)
add(rise(1.0),9,.18);add(rise(1.9),35.1,.25)
for i in range(6):add(boom()[:int(.5*sr)],34+i*.5,.3)
# závěr
add(boom(),37,.9);add(pad([45,52,57,60,64],5,1500),37,.15)
for k,m in enumerate([81,76,72,69,76,81,88]):add(bell(m,2.4),37+k*.25,.10,(-1)**k*.4)
# dozvuk
def dz(x,s):
    r=np.random.default_rng(s);n=int(1.8*sr);h=r.normal(size=n)*np.exp(-np.arange(n)/sr*3.6);h=lp(h,5000);h/=np.sqrt((h**2).sum());M=1<<int(np.ceil(np.log2(N+n)));return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(h,M),M)[:N]
wl,wr=dz(L,1),dz(R,2);L=L+wl*.2;R=R+wr*.2
X=np.stack([L,R],1);X=np.tanh(X/np.percentile(np.abs(X),99.7)*.95)*.89;e=np.ones(N);k=int(.9*sr);e[-k:]=np.linspace(1,0,k)**1.5;X*=e[:,None]
w=wave.open('hudba.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((X*32767).astype('<i2').tobytes());w.close();print('ok',X.max(),[round(float(np.sqrt((X[int(a*sr):int((a+2)*sr)]**2).mean())),3) for a in range(0,42,2)])
