"""Keep the supplied music, existing project music and effects independent of the voices."""

from pathlib import Path
import numpy as np
import soundfile as sf
import json, subprocess as sp, sys
from scipy.signal import resample_poly, butter, sosfilt
from scipy.ndimage import maximum_filter1d, gaussian_filter1d

R = 48000
N = 75 * R
A = Path("assets")
W = Path("work")
W.mkdir(exist_ok=True)
P = Path("../full75/assets")


def stereo(p):
    a, r = sf.read(p, always_2d=True)
    assert r == R
    return np.broadcast_to(a, (len(a), 2))


def decoded(p, filters):
    raw = sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(p),
            "-ar",
            "48000",
            "-ac",
            "2",
            "-af",
            filters,
            "-f",
            "f32le",
            "-",
        ]
    )
    return np.frombuffer(raw, "<f4").reshape(-1, 2).astype("float64")


def rms(x):
    return max(1.0e-8, np.mean(x * x) ** 0.5)


def gain(x, level):
    return x * (10 ** (level / 20) / rms(x))


def deposit(bus, source, t, level, fadein=0.012, fadeout=0.016, pan=0):
    offset = round(t * R)
    a = gain(source[: len(bus) - offset], level)
    ni = min(len(a), round(fadein * R))
    no = min(len(a), round(fadeout * R))
    if ni:
        a[:ni] *= np.linspace(0, 1, ni)[:, None]
    if no:
        a[-no:] *= np.linspace(1, 0, no)[:, None]
    bus[offset : offset + len(a)] += a * np.array([min(1, 1 - pan), min(1, 1 + pan)])


voice = stereo(A / "dialogue.wav")
sound = stereo(P / "effects.wav").copy()
music = np.zeros_like(sound)
files = {
    k: stereo(p)
    for k, p in {
        "room": "../assets/street.wav",
        "town": "../assets/foley.wav",
        "props": "../film/assets/foley.wav",
        "space": "../film/assets/cosmos.wav",
    }.items()
}

# Continuous perspective layer. Offset the room loops so the background remains alive.
for i in range(15):
    t = 5 * i
    src = files["room"][
        int(R * (0.6 + i % 3 * 0.23)) : int(R * (0.6 + i % 3 * 0.23 + 5.35))
    ]
    if 9 <= i <= 12:
        src = sosfilt(butter(2, 900, fs=R, output="sos"), src, axis=0)
    deposit(
        sound,
        src,
        t,
        (-41 if i in (0, 5, 6, 11) else -39),
        0.35 if i else 0,
        0.35 if i < 14 else 0.014,
        (-1) ** i * 0.11,
    )


def fx(t, k, a, b, db, rate=1, pan=0, reverse=False):
    y = files[k][round(R * a) : round(R * b)]
    if reverse:
        y = y[::-1]
    if rate != 1:
        y = resample_poly(y, 100, round(rate * 100), axis=0)
    deposit(sound, y, t, db, 0.009, 0.038, pan)


fx(0.02, "space", 3.93, 4.55, -29, 1.19)
fx(0.49, "space", 1.48, 3.7, -36, 1.46)
fx(2.48, "town", 2.46, 4.66, -33, 1.3)
fx(6.25, "props", 3.51, 4.09, -33, 1.19, 0.36)
fx(9.02, "town", 10.64, 12.12, -34, 1.16)
fx(15.87, "props", 2.84, 4.72, -34, 1.31, -0.28)
fx(19.87, "town", 2, 4, -32, 0.91)
fx(21.51, "props", 11.65, 12.11, -36, 1.2)
fx(24.53, "space", 5.13, 5.97, -33, 1.46)
fx(31.49, "space", 2, 4.05, -32, 1.36)
fx(34.17, "space", 4.02, 4.68, -28, 0.81)
fx(38.67, "town", 0.44, 0.93, -28, 1.49)
fx(39.02, "space", 4.08, 4.73, -34, 1.22)
fx(40.75, "props", 13.5, 14.06, -33, 0.63)
fx(49.39, "space", 4.04, 5.02, -30, 0.97)
fx(51.28, "space", 2.4, 3.95, -35, 1.26, 0.07, True)
fx(53.67, "space", 4.66, 5.52, -31, 1.61)
fx(56.83, "town", 2.25, 4.2, -34, 1.77)
fx(61.87, "town", 6.46, 7.95, -32, 1.18)
fx(64.56, "town", 10.64, 12.08, -34, 1.16)
fx(68.51, "town", 10.65, 12.17, -33, 1.18)
fx(74.14, "props", 3.51, 4.59, -32, 1.28, -0.28)

# Underside of the palate, then a new year in the square.
# Preserve the actual tower's impact and the dial's rattle. Re-anchor both to contact.
for i in range(3):
    fx(56.35+i*.19,'town',5.13,6.89,-20,1.61+.15*i,(i-1)*.45)
for i in range(5):
    fx(58.38+i*.083,'town',6.64,7.51,-23 if i<2 else -31,1.13+.18*i,(-1)**i*.5)
# Clear the obsolete button and gulp cues from the earlier cut without removing room tone.
tx=np.arange(N)/R
sound*=np.interp(tx,[52.9,52.95,60.55,60.65],[1,.08,.08,1])[:,None]
deposit(sound,files['room'][R:round(10.1*R)],52.75,-40,.12,.2)
fx(53.18,'props',3.51,4.09,-33,1.25)
fx(54.6,'space',4.08,4.73,-33,1.13)
fx(55.26,'props',2.84,3.2,-26,1.33)
for j in range(3):
    fx(56.32+.17*j,'town',5.13,6.89,-25,1.18+.1*j,(j-1)*.32)
    fx(57.50+.21*j,'space',1.48,3.4,-32,1.5,(1-j)*.3)
    fx(58.37+.105*j,'town',6.64,7.51,-23,1.1+.12*j,(1-j)*.4)
fx(59.18,'space',3.93,4.55,-31,.75)
fx(60.29,'space',4.04,4.92,-32,1.31,0,True)
prior=sound.copy()
sound[round(63.8*R):]=0
for j in range(3):
    deposit(sound,files['room'][R:6*R],63.8+4.1*j,-38,.04,.39,(-1)**j*.09)
for start,stop,t,level in [(63.8,65.8,63.8,-30),(68.29,69.73,66.07,-33),(69.93,71.6,67.33,-28),(72.11,73.58,68.99,-24),(73.63,74.58,70.12,-26)]:
    deposit(sound,prior[round(start*R):round(stop*R)],t,level)
for onset,n,delay,level in [(64.8,3,.28,-34),(69.12,4,.19,-31),(70.91,11,.092,-32),(71.99,8,.099,-32),(73.13,10,.093,-31),(74.62,4,.085,-26)]:
    for i in range(n):
        fx(onset+i*delay,'town',6.64,7.51,level,.88+.17*(i%6),(-1)**i*.52)
for t,p in [(70.55,-.5),(70.84,.31),(71.48,.46),(71.8,-.4),(72.84,.28),(73.72,-.12)]:
    fx(t,'town',5.13,6.65,-30 if t<72 else -27,1.53+.32*p,p)
fx(74.59,'space',4.02,4.68,-22,1.46)
# Duck for speech before each attack, then recover across 100 ms.
v = np.sqrt(np.mean(voice.reshape(-1, 480, 2) ** 2, axis=(1, 2)))
duck = gaussian_filter1d(maximum_filter1d(np.clip(v / 0.058, 0, 1), 11), 3)
env = np.interp(np.arange(N) / 480, np.arange(len(duck)), duck)
# The previous cut has the approved edit of both supplied tracks.
music = stereo('../arg/assets/music.wav').copy()
def envelope(times):
    pts,values=zip(*times)
    return 10**(np.interp(np.arange(N)/R,pts,values)/20)[:,None]
music *= envelope([(0,-3),(3.7,-3),(4,1),(9,1),(11.65,-6),(12.34,-7),(12.52,1),(16,0),(20,-4),(22.38,0),(25.85,-3),(26.07,-11),(26.79,-11),(27.02,0),(28,-2),(31,-5),(32.82,-7),(33,1),(34.1,1),(34.36,-3),(36.2,-4),(37.75,-4),(38,-1),(41,-1),(43.28,-8),(44.1,-3),(45.18,0),(48,1),(50.84,1),(51.14,-10),(52.78,-7),(53,-2),(55.3,-2),(56.46,-6),(59.84,-4),(60.04,1.4),(61.86,1),(62.18,-3),(64,0),(68.33,1),(68.68,-3),(71.91,-3),(72.27,1.4),(72.85,-3),(73.0,-6),(74.95,-6)])
# Move the blast by 100 ms to clear the spoken B. Save the high whistle for after the line.
sound[round(12.03*R):round(12.8*R)]=sound[round(11.93*R):round(12.7*R)].copy()
sound[round(11.93*R):round(12.03*R)]=sound[round(11.68*R):round(11.78*R)]
sound[round(12.33*R):round(12.79*R)]+=sound[round(12.02*R):round(12.48*R)]*.85
fx(74.03,'town',6.64,7.52,-25,.71,-.51)
fx(74.23,'props',2.84,3.72,-25,.65,.47)
sound*=envelope([(0,0),(11.79,0),(11.94,-12),(12.28,-15),(12.35,1),(13.37,0),(25.99,0),(26.16,-6),(26.88,-4),(27.2,0),(33,1),(34.27,-3),(37.77,-2),(38,0),(43.29,-1),(43.42,-10),(44,-10),(44.16,0),(50.91,0),(51.23,-10),(52.6,-8),(53,-1),(56.09,-3),(57.4,-2),(58.43,-4),(59,-7),(60.49,-4),(60.66,-2),(68.47,0),(71.92,-1),(72.47,.3),(72.92,-4),(74.93,-4)])
sound*=10**((-1.4*env)/20)[:,None]
# A short gate on both continuous beds leaves room for a separate contact transient.
warning=envelope([(0,0),(32.995,0),(33,-12),(33.08,-12),(33.25,0),(75,0)])
music*=warning
sound*=warning
# Use one contact sample and a phase-continuous 71 to 55 Hz deceleration.
contact=decoded(A/'tremor.wav','highpass=f=95,lowpass=f=10900')[:round(R*1.32)]
u=np.arange(round(1.28*R))/R
sweep=55*u+16*(1-np.exp(-7*u))/7
thump=(np.sin(2*np.pi*sweep)*np.exp(-6.8*u)+.23*np.sin(2*np.pi*57*u)*np.exp(-2.95*u))
thump=np.column_stack((thump,thump))
sf.write(A/'sub-impact.wav',np.clip(thump*.74,-1,1),R,subtype='PCM_24')
for t,stone,low in [(12.1,-30,-27),(15.8,-30,-28),(33.25,-25.5,-23),(58+23/60,-27,-28)]:
    deposit(sound,contact,t,stone,.001,.18)
    deposit(sound,thump,t,low,.001,.08)
for t,pan in [(71.65,-.64),(72.33,.52),(73.37,-.57),(74.15,.41)]:
    deposit(sound,contact,t,-32,.002,.13,pan)
import csv
meme=np.zeros_like(sound)
for q in csv.DictReader(open('sound-cues.csv',encoding='utf8')):
    track=decoded((Path('../2027/assets/inputs') if q['id'].isalpha() else Path('../bite/assets/library'))/(q['id']+'.mp3'),'highpass=f=26'+(',aresample=48000,asetrate=62400,aresample=48000' if q['id']=='yay' and float(q['time'])>14.4 else ''))
    rate=1.30 if q['id']=='yay' and float(q['time'])>14.4 else 1
    start,end=[round(float(q[k])*R/rate) for k in ('cut_in','cut_out')]
    deposit(meme,track[start:end],float(q['time']),float(q['rms_db']),.005,.045,float(q['pan']))
# Keep the running feet and the one camera thump legible under the last question.
meme*=envelope([(0,0),(12.46,0),(12.62,-6),(13.63,-6),(14.14,0),(14.46,-2),(15.32,-2),(15.42,0),(15.98,-5),(16.41,0),(22.83,0),(22.97,-5),(23.66,0),(55.2,0),(55.29,0),(55.34,-3.2),(55.82,-3.2),(55.91,0),(56.09,-6),(56.31,0),(58.81,0),(59.01,-7),(59.72,0),(61.08,0),(61.22,-6),(61.8,0)])
tail=10**(-np.interp(tx,[70.23,70.49,74.42,74.57],[0,4,4,0])*env/20)[:,None]
meme*=tail*warning
sound*=tail
sf.write(A/'meme-cues.wav',meme,R,subtype='PCM_24')
sound+=meme
sf.write(A/'music.wav',music,R,subtype='PCM_24')
sf.write(A / "effects.wav", sound, R, subtype="PCM_24")
# Read the quantized stems back so the committed performance can be rebuilt as-is.
sound = stereo(A / "effects.wav")
music = stereo(A / "music.wav")
sf.write(W / "pre.wav", voice + sound + music, R, subtype="PCM_24")


def meter(path):
    raw = sp.run(
        [
            "ffmpeg",
            "-nostats",
            "-i",
            str(path),
            "-af",
            "loudnorm=I=-14:TP=-1.65:LRA=8:print_format=json",
            "-f",
            "null",
            "-",
        ],
        stderr=sp.PIPE,
        check=True,
    ).stderr.decode(errors="ignore")
    return json.loads(raw[raw.rfind("{") : raw.rfind("}") + 1])


value = -14 - float(meter(W / "pre.wav")["input_i"])
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        str(W / "pre.wav"),
        "-af",
        f"volume={value:.2f}dB,aresample=192000,alimiter=limit=0.8:attack=4:release=67:level=0:latency=1,aresample=48000",
        "-c:a",
        "pcm_s24le",
        str(A / "mix.wav"),
    ],
    check=True,
)
report = {"master": meter(A / "mix.wav")}
for label, x in [("effects", sound), ("music", music), ("dialogue", voice)]:
    levels = 10 * np.log10(1e-13 + np.mean(x.reshape(4500, 800, 2) ** 2, axis=(1, 2)))
    report[label] = {
        "silent_frames": int((levels < -75).sum()),
        "min_frame_rms_dbfs": round(float(min(levels)), 3),
        "median_frame_rms_dbfs": round(float(np.median(levels)), 3),
    }
    if label != "dialogue":
        assert report[label]["silent_frames"] == 0
print(report)
Path("sound-check.json").write_text(json.dumps(report, indent=2) + "\n")
