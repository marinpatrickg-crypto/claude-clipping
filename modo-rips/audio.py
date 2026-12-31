import numpy as np,wave,sys
R=44100;D=19;n=R*D;m=np.zeros(n);mus=np.zeros(n);r=np.random.default_rng(4)
def add(b,t,x,g=1):
    i=int(t*R);x=x[:max(0,n-i)];b[i:i+len(x)]+=x*g
T=lambda d:np.arange(int(d*R))/R
def bp(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F*np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**4),len(x))
def ns(d,lo,hi): 
    x=bp(r.normal(size=int(d*R)),lo,hi);return x/abs(x).max()
def kick():t=T(.3);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))/1))*np.exp(-t*11)
def saw(f,t):return 2*((f*t)%1)-1
clap=ns(.18,900,5000)*np.exp(-T(.18)*22);hat=ns(.05,7000,15000)*np.exp(-T(.05)*70)
notes=[55,55,65.4,49]
for i in range(38):
    t=i*.5
    if 10<=t<13:continue
    add(mus,t,kick(),.8)
    if i%2:add(mus,t,clap,.4)
    add(mus,t+.25,hat,.25);add(mus,t+.125,hat,.1);add(mus,t+.375,hat,.12)
    f=notes[(i//4)%4]
    for k,o in((.125,1),(.25,2),(.375,1)):
        x=T(.12);add(mus,t+k,np.tanh(2*np.sin(2*np.pi*f*o*x))*np.exp(-x*9),.33)
    for k in range(4):
        x=T(.14);add(mus,t+k*.125,np.sign(np.sin(2*np.pi*f*[8,9.514,11.986,16][(k+i)%4]*x))*np.exp(-x*22),.07 if t<13 else .11)
def whoosh(c):
    x=ns(.5,500,4500);add(m,c-.28,x*np.exp(-((T(.5)-.28)/.09)**2),.6)
for c in(2.5,5,7.5,10,16.5):whoosh(c)
for w in(.4,.75,1.15,1.5,2.6,2.85,3.3,5.1,6.4,7.6,8.75,9.1,9.45,10.1,10.9,11.7,14.55,16.6):
    x=T(.07);add(m,w,np.sin(2*np.pi*(500*x+2500*x*x))*np.exp(-x*45),.28)
def boom(d=1.2):t=T(d);return np.sin(2*np.pi*(38*t+6*(1-np.exp(-t*14))))*np.exp(-t*3.2)
for h,g in((4,.6),(6,.6),(8,.5),(13,1.2),(14.5,.7),(17,.6)):add(m,h,boom(),g);add(m,h,ns(.3,300,6000)*np.exp(-T(.3)*14),.4*g)
for k,h in enumerate((10,10.6,11.2,11.7,12.1,12.4)):add(m,h,boom(.35),.8);add(m,h+.14,boom(.3),.4)
x=T(2.55);add(m,10,np.sin(2*np.pi*(180*x+130*x**2))*(x/2.55)**2,.18);add(m,10,ns(2.55,800,7000)*(x/2.55)**3,.4)
add(m,12.86,ns(.3,1500,9000)*np.exp(-T(.3)*6)*(np.sin(T(.3)*400)>-.2),.6)
# crowd: many detuned voice-like bands
d=3.6;x=T(d);cr=np.zeros(len(x))
for i in range(45):
    f=r.uniform(220,720)*(1+.12*np.sin(2*np.pi*r.uniform(.6,2)*x+r.uniform(0,6)));cr+=saw(1,np.cumsum(f)/R)*(.5+.5*np.sin(2*np.pi*r.uniform(1,4)*x+r.uniform(0,6)))
cr=bp(cr,600,3200);cr=cr/abs(cr).max()+.6*ns(d,700,4000);add(m,13.05,cr*np.minimum(1,x*8)*np.exp(-x*.75),.38)
for t0,d in((15,.14),(15.2,.14),(15.4,.7)):
    x=T(d);h=sum(saw(f*(1-.04*np.exp(-x*30)),x) for f in(466,470,587,698));add(m,t0,np.tanh(h)*np.minimum(1,(d-x)*25),.17)
for i in range(14):x=T(.4);add(m,13.1+i*.06,np.sin(2*np.pi*880*2**([0,4,7,12,16,19,24][i%7]/12)*x)*np.exp(-x*10),.13)
o=np.tanh((m+mus*.62)*.95);a=int(12.56*R);b=int(12.86*R);o[a:b]*=np.exp(-np.arange(b-a)/R*120);o[-600:]*=np.linspace(1,0,600);o=o/abs(o).max()*.89
with wave.open(sys.argv[1],'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
