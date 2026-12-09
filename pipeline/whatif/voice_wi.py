import json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
LINES = ["This is you, one sip of coffee later.",
 "Caffeine slips through your gut into your blood.",
 "In about forty-five minutes, it's all in.",
 "Then it slips past the wall that guards your brain.",
 "All day, your brain piles up a tiredness signal.",
 "Caffeine plugs its locks. The signal can't land.",
 "You're not less tired. You just can't feel it.",
 "Hours later, caffeine lets go.",
 "And the tiredness was there the whole time."]
k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
out=[]
for i,l in enumerate(LINES,1):
    for v in ["am_michael","af_heart"]:
        s,sr=k.create(l,voice=v,speed=0.98,lang="en-us")
        a=np.abs(s); idx=np.where(a>0.01)[0]; s=s[max(idx[0]-240,0):idx[-1]+480]
        sf.write(f"vo/{v}_{i}.wav",s,sr)
        if v=="am_michael": out.append({"i":i,"text":l,"dur":round(len(s)/sr,3),"sr":sr})
json.dump(out,open("vo/lines.json","w"),indent=1)
print([o["dur"] for o in out], round(sum(o["dur"] for o in out),2))
