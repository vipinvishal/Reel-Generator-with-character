"""Energetic royalty-free background track for the Docker Short.
Upbeat electronic: pad + bright arp + hard kick + claps + open hats + sidechain pump.
Pure numpy synthesis — no copyright, no keys. Tuned punchier/brighter for Shorts.
"""
import numpy as np
import soundfile as sf
import sys

SR = 44100
BPM = 124                   # energetic Shorts tempo
beat = 60.0 / BPM
bar = beat * 4
TOTAL = (float(sys.argv[1]) + 2.0) if len(sys.argv) > 1 else 45.0

n_total = int(TOTAL * SR)
music_bus = np.zeros(n_total)
drum_bus = np.zeros(n_total)

NOTE = {
    'C2':65.41,'E2':82.41,'G2':98.00,'A2':110.00,'F2':87.31,'D2':73.42,'B2':123.47,
    'C3':130.81,'E3':164.81,'G3':196.00,'A3':220.00,'F3':174.61,'D3':146.83,'B3':246.94,
    'C4':261.63,'E4':329.63,'G4':392.00,'A4':440.00,'F4':349.23,'D4':293.66,'B4':493.88,
    'C5':523.25,'E5':659.25,'G5':783.99,'A5':880.00,'F5':698.46,
}
PROG = [
    ('A2', ['A2','C3','E3'], ['A4','C5','E5','C5']),   # start minor/anthemic
    ('F2', ['F2','A2','C3'], ['F4','A4','C5','A4']),
    ('C2', ['C3','E3','G3'], ['C4','E4','G4','E4']),
    ('G2', ['G2','B2','D3'], ['G4','B4','D4','B4']),
]

def adsr(n, a, d, s, r, sus_level=0.7):
    env = np.zeros(n)
    a_n=int(a*SR); d_n=int(d*SR); r_n=int(r*SR)
    a_n=min(a_n,n); d_n=min(d_n,n-a_n); r_n=min(r_n,n-a_n-d_n)
    s_n=max(0, n-a_n-d_n-r_n)
    i=0
    if a_n: env[i:i+a_n]=np.linspace(0,1,a_n); i+=a_n
    if d_n: env[i:i+d_n]=np.linspace(1,sus_level,d_n); i+=d_n
    if s_n: env[i:i+s_n]=sus_level; i+=s_n
    if r_n: env[i:i+r_n]=np.linspace(sus_level,0,r_n)
    return env

def osc(freq, n, kind='sine', detune=0.0):
    t=np.arange(n)/SR; f=freq*(1+detune)
    if kind=='tri': return 2/np.pi*np.arcsin(np.sin(2*np.pi*f*t))
    if kind=='saw': return 2*(t*f-np.floor(0.5+t*f))
    if kind=='sqr': return np.sign(np.sin(2*np.pi*f*t))
    return np.sin(2*np.pi*f*t)

def add(buf, start_s, sig, gain):
    s=int(start_s*SR)
    if s>=len(buf): return
    e=min(len(buf), s+len(sig))
    if e<=s: return
    buf[s:e]+=sig[:e-s]*gain

block_len=bar*2; t_cursor=0.0
blocks=int(np.ceil(TOTAL/block_len))+1
for bi in range(blocks):
    bass_name, chord, arp = PROG[bi % len(PROG)]
    n=int(block_len*SR)
    pad=np.zeros(n)
    for nm in chord:
        f=NOTE[nm]
        pad += 0.5*osc(f,n,'sine')+0.24*osc(f,n,'saw',detune=0.006)+0.16*osc(f*2,n,'sine')
    pad*=adsr(n,0.5,0.5,0.0,1.0,sus_level=0.8)
    add(music_bus, t_cursor, pad, 0.09)

    f=NOTE[bass_name]
    bsig=osc(f,n,'sine')+0.4*osc(f,n,'tri')+0.14*osc(f,n,'sqr')
    bsig*=adsr(n,0.02,0.25,0.0,0.6,sus_level=0.55)
    add(music_bus, t_cursor, bsig, 0.19)

    # bright arp with octave shimmer (a touch louder for energy)
    step=beat/2; steps=int(block_len/step)
    for k in range(steps):
        nm=arp[k%len(arp)]; f=NOTE[nm]; ln=int(step*SR*0.92)
        a=0.6*osc(f,ln,'tri')+0.32*osc(f*2,ln,'sine')+0.14*osc(f*4,ln,'sine')
        a*=adsr(ln,0.003,0.08,0.0,step*0.6,sus_level=0.3)
        add(music_bus, t_cursor+k*step, a, 0.07)
    t_cursor+=block_len

# Drums: hard kick every beat, clap on 2&4, hats on offbeats + some 16ths
n_beats=int(TOTAL/beat)
kick_times=[]
for b in range(n_beats):
    bt=b*beat
    kn=int(0.22*SR); tt=np.arange(kn)/SR
    click=np.sin(2*np.pi*1900*tt)*np.exp(-tt*200)*0.55
    pitch=155*np.exp(-tt*38)+48
    body=np.sin(2*np.pi*pitch*tt)*np.exp(-tt*7.5)
    kick=np.tanh((body+click)*1.45)
    add(drum_bus, bt, kick, 0.88); kick_times.append(bt)
    if b%4 in (1,3):
        cn=int(0.14*SR)
        clap=np.random.RandomState(1000+b).randn(cn)*np.exp(-np.arange(cn)/SR*55)
        clap=np.convolve(clap,[1,-0.6],mode='same')
        add(drum_bus, bt, clap, 0.24)
    # closed hat offbeat
    hn=int(0.045*SR)
    hat=np.random.RandomState(b).randn(hn)*np.exp(-np.arange(hn)/SR*150)
    add(drum_bus, bt+beat/2, hat, 0.09)
    # extra 16th hat for drive
    hat2=np.random.RandomState(5000+b).randn(hn)*np.exp(-np.arange(hn)/SR*170)
    add(drum_bus, bt+beat*0.75, hat2, 0.05)

# Sidechain pump
pump=np.ones(n_total)
duck_len=int(0.16*SR)
shape=0.42+0.58*(1-np.exp(-np.linspace(0,1,duck_len)*5))
for bt in kick_times:
    s=int(bt*SR); e=min(n_total, s+duck_len)
    if s<n_total:
        pump[s:e]=np.minimum(pump[s:e], shape[:e-s])
music_bus*=pump

master=music_bus+drum_bus
master/=np.max(np.abs(master))+1e-9
master=np.tanh(master*1.35)
fi=int(0.5*SR); fo=int(2.5*SR)
master[:fi]*=np.linspace(0,1,fi)
master[-fo:]*=np.linspace(1,0,fo)
master=master[:int(TOTAL*SR)]

delay=int(0.011*SR)
right=np.concatenate([np.zeros(delay), master])[:len(master)]
stereo=np.stack([master, 0.93*right], axis=1)
stereo/=np.max(np.abs(stereo))+1e-9
stereo*=0.9

sf.write('music.wav', stereo, SR)
print(f"wrote music.wav: {len(master)/SR:.1f}s stereo @ {SR}Hz, {BPM} BPM (energetic)")
