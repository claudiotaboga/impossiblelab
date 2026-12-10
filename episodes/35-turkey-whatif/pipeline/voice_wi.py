import json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
LINES = ["This is you, blaming the turkey. Wrong suspect.",
 "Turkey has tryptophan, the sleepy amino acid.",
 "Chicken has the same, gram for gram.",
 "Cheddar has about a third more.",
 "A plate of turkey? A quarter of a gram.",
 "Sleep supplements use four to twelve times that.",
 "Other amino acids crowd it out of your brain.",
 "The real culprit? One huge meal.",
 "This is you, blaming the plate, not the bird."]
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
