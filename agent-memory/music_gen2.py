"""High-quality royalty-free background track (v2) for the OKF Short.
Layered electronic: filtered intro -> drop. Sub-bass + warm pad + pluck arp + lead
melody + full drum kit (kick/clap/hats/open-hat/shaker/crash) + sidechain pump.
Pure numpy synthesis — no copyright, no keys, deterministic.
"""
import numpy as np
import soundfile as sf
import sys

SR = 44100
BPM = 122
beat = 60.0 / BPM
bar = beat * 4
TOTAL = (float(sys.argv[1]) + 2.0) if len(sys.argv) > 1 else 48.0
n_total = int(TOTAL * SR)

music_bus = np.zeros(n_total)   # sidechained
lead_bus = np.zeros(n_total)    # lead + pad (lightly ducked)
drum_bus = np.zeros(n_total)

NOTE = {
    'A1':55.00,'C2':65.41,'D2':73.42,'E2':82.41,'F2':87.31,'G2':98.00,'A2':110.00,'B2':123.47,
    'C3':130.81,'D3':146.83,'E3':164.81,'F3':174.61,'G3':196.00,'A3':220.00,'B3':246.94,
    'C4':261.63,'D4':293.66,'E4':329.63,'F4':349.23,'G4':392.00,'A4':440.00,'B4':493.88,
    'C5':523.25,'D5':587.33,'E5':659.25,'G5':783.99,'A5':880.00,
}
# A-minor progression: Am - F - C - G
PROG = [
    ('A1', ['A2','C3','E3'], ['A4','C5','E5','C5']),
    ('F2', ['F2','A2','C3'], ['F4','A4','C5','A4']),
    ('C2', ['C3','E3','G3'], ['C4','E4','G4','E4']),
    ('G2', ['G2','B2','D3'], ['G4','B4','D4','B4']),
]
# Lead motif (per 2-bar block), scale degrees over the chord
LEAD = [
    ['E4','A4','C5','B4','A4','G4'],
    ['F4','A4','C5','A4','G4','F4'],
    ['E4','G4','C5','G4','E4','D4'],
    ['D4','G4','B4','D5','B4','G4'],
]

def adsr(n, a, d, s, r, sus=0.7):
    env = np.zeros(n)
    a_n=int(a*SR); d_n=int(d*SR); r_n=int(r*SR)
    a_n=min(a_n,n); d_n=min(d_n,n-a_n); r_n=min(r_n,n-a_n-d_n)
    s_n=max(0,n-a_n-d_n-r_n); i=0
    if a_n: env[i:i+a_n]=np.linspace(0,1,a_n); i+=a_n
    if d_n: env[i:i+d_n]=np.linspace(1,sus,d_n); i+=d_n
    if s_n: env[i:i+s_n]=sus; i+=s_n
    if r_n: env[i:i+r_n]=np.linspace(sus,0,r_n)
    return env

def osc(freq, n, kind='sine', detune=0.0, vib=0.0, vibhz=5.0):
    t=np.arange(n)/SR; f=freq*(1+detune)
    ph=2*np.pi*f*t
    if vib: ph=ph+vib*np.sin(2*np.pi*vibhz*t)
    if kind=='tri': return 2/np.pi*np.arcsin(np.sin(ph))
    if kind=='saw': return 2*((f*t+ (vib*np.sin(2*np.pi*vibhz*t))/(2*np.pi)) % 1.0)-1
    if kind=='sqr': return np.sign(np.sin(ph))
    return np.sin(ph)

def one_pole_lp(x, cutoff):
    # cutoff normalized 0..1 (fraction of SR/2); simple stable one-pole
    c=np.clip(cutoff,0.001,0.999)
    a=np.exp(-2*np.pi*c*0.5)
    y=np.zeros_like(x); prev=0.0
    for i in range(len(x)):
        prev=(1-a)*x[i]+a*prev; y[i]=prev
    return y

def add(buf, start_s, sig, gain):
    s=int(start_s*SR)
    if s>=len(buf): return
    e=min(len(buf), s+len(sig))
    if e<=s: return
    buf[s:e]+=sig[:e-s]*gain

# --- Melodic layers ---
block_len=bar*2; blocks=int(np.ceil(TOTAL/block_len))+1
t_cursor=0.0
for bi in range(blocks):
    bass_name, chord, arp = PROG[bi % len(PROG)]
    lead_notes = LEAD[bi % len(LEAD)]
    n=int(block_len*SR)

    # warm pad (detuned saws + sine), soft attack
    pad=np.zeros(n)
    for nm in chord:
        f=NOTE[nm]
        pad += 0.42*osc(f,n,'saw',detune=0.004)+0.42*osc(f,n,'saw',detune=-0.004)+0.3*osc(f,n,'sine')+0.18*osc(f*2,n,'sine')
    pad=one_pole_lp(pad, 0.16)
    pad*=adsr(n,0.6,0.6,0.0,1.0,sus=0.82)
    add(lead_bus, t_cursor, pad, 0.05)

    # sub bass (pure sine) + mid bass (tri)
    f=NOTE[bass_name]
    sub=osc(f,n,'sine')*adsr(n,0.02,0.3,0.0,0.6,sus=0.6)
    add(music_bus, t_cursor, sub, 0.22)
    mid=(0.5*osc(f*2,n,'tri')+0.16*osc(f*2,n,'sqr'))*adsr(n,0.02,0.25,0.0,0.5,sus=0.4)
    add(music_bus, t_cursor, one_pole_lp(mid,0.28), 0.10)

    # bright pluck arp (16ths)
    step=beat/2; steps=int(block_len/step)
    for k in range(steps):
        nm=arp[k%len(arp)]; f=NOTE[nm]; ln=int(step*SR*0.9)
        a=0.55*osc(f,ln,'tri')+0.3*osc(f*2,ln,'sine')+0.12*osc(f*4,ln,'sine')
        a*=adsr(ln,0.003,0.07,0.0,step*0.55,sus=0.28)
        add(music_bus, t_cursor+k*step, a, 0.055)

    # lead melody (starts after intro), soft square+tri with vibrato
    if t_cursor >= bar:   # skip the very first bar (intro)
        lstep=beat; ln=int(lstep*SR*0.95)
        for k, nm in enumerate(lead_notes):
            if k*lstep >= block_len: break
            f=NOTE[nm]
            L=0.5*osc(f,ln,'tri',vib=0.02,vibhz=5.5)+0.28*osc(f,ln,'sqr')+0.14*osc(f*2,ln,'sine')
            L=one_pole_lp(L,0.5)
            L*=adsr(ln,0.02,0.12,0.0,lstep*0.5,sus=0.45)
            add(lead_bus, t_cursor+k*lstep, L, 0.075)
    t_cursor+=block_len

# --- Drums ---
n_beats=int(TOTAL/beat); kick_times=[]
for b in range(n_beats):
    bt=b*beat
    intro = bt < bar   # lighter first bar
    # kick
    if not intro or b % 2 == 0:
        kn=int(0.24*SR); tt=np.arange(kn)/SR
        click=np.sin(2*np.pi*1900*tt)*np.exp(-tt*200)*0.55
        pitch=155*np.exp(-tt*38)+48
        body=np.sin(2*np.pi*pitch*tt)*np.exp(-tt*7.2)
        kick=np.tanh((body+click)*1.4)
        add(drum_bus, bt, kick, 0.9 if not intro else 0.5); kick_times.append(bt)
    if intro:
        # soft shaker only in intro
        sn=int(0.05*SR); sh=np.random.RandomState(90+b).randn(sn)*np.exp(-np.arange(sn)/SR*120)
        add(drum_bus, bt+beat/2, sh, 0.05)
        continue
    # clap on 2 & 4
    if b%4 in (1,3):
        cn=int(0.15*SR); clap=np.random.RandomState(1000+b).randn(cn)*np.exp(-np.arange(cn)/SR*52)
        clap=np.convolve(clap,[1,-0.6],mode='same')
        add(drum_bus, bt, clap, 0.24)
    # closed hats 8ths
    hn=int(0.04*SR)
    for off in (0.0, 0.5):
        hat=np.random.RandomState(int(b*10+off*10)).randn(hn)*np.exp(-np.arange(hn)/SR*160)
        add(drum_bus, bt+off*beat, hat, 0.07 if off else 0.05)
    # open hat on the '&' of beat (offbeat) every other beat
    if b%2==1:
        on=int(0.16*SR); oh=np.random.RandomState(700+b).randn(on)*np.exp(-np.arange(on)/SR*22)
        add(drum_bus, bt+beat*0.5, one_pole_lp(oh,0.6), 0.05)
    # shaker 16ths
    sn=int(0.045*SR)
    for q in (0.25,0.75):
        sh=np.random.RandomState(int(5000+b*4+q*10)).randn(sn)*np.exp(-np.arange(sn)/SR*150)
        add(drum_bus, bt+q*beat, sh, 0.04)

# crash at each 8-bar section start
sec=bar*8; s=0.0
while s < TOTAL:
    cn=int(1.2*SR); cr=np.random.RandomState(int(s)).randn(cn)*np.exp(-np.arange(cn)/SR*3.5)
    add(drum_bus, s, cr, 0.10); s+=sec

# --- Sidechain pump on melodic buses ---
pump=np.ones(n_total); duck=int(0.17*SR)
shape=0.4+0.6*(1-np.exp(-np.linspace(0,1,duck)*5))
for bt in kick_times:
    i=int(bt*SR); e=min(n_total,i+duck)
    if i<n_total: pump[i:e]=np.minimum(pump[i:e], shape[:e-i])
music_bus*=pump
lead_bus*=(0.55+0.45*pump)   # lighter duck on lead/pad

# --- Master ---
master=music_bus+lead_bus+drum_bus
master/=np.max(np.abs(master))+1e-9
# gentle 'air' high shelf via first-difference blend
air=np.concatenate([[0.0], np.diff(master)])
master=master+0.12*air
master=np.tanh(master*1.3)
master/=np.max(np.abs(master))+1e-9
# intro filter sweep (open up over first 2 bars)
sweep_n=int(bar*2*SR)
if sweep_n < len(master):
    env=np.linspace(0.35,1.0,sweep_n)
    filt=one_pole_lp(master[:sweep_n], 0.25)
    master[:sweep_n]=filt*(1-env)+master[:sweep_n]*env
fi=int(0.3*SR); fo=int(2.5*SR)
master[:fi]*=np.linspace(0,1,fi); master[-fo:]*=np.linspace(1,0,fo)
master=master[:int(TOTAL*SR)]

# stereo widen (haas)
delay=int(0.012*SR)
right=np.concatenate([np.zeros(delay), master])[:len(master)]
stereo=np.stack([master, 0.92*right], axis=1)
stereo/=np.max(np.abs(stereo))+1e-9
stereo*=0.92

sf.write('music.wav', stereo, SR)
print(f"wrote music.wav: {len(master)/SR:.1f}s stereo @ {SR}Hz, {BPM} BPM (v2 layered)")
