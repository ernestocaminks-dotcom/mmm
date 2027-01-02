"""Shot starts from kojima.cpp and the words of the voice (voice/words.json) -> kojima_timing.txt and /tmp/sme_k.txt (start, middle, end of every shot)."""
import re, json, pathlib
H = pathlib.Path(__file__).parent; s = (H/"kojima.cpp").read_text(); sh = [(n, eval(d)) for n, d in re.findall(r'\{"(\w+)", ([\d./ ]+), \w+Shot\}', s)]
f = 0; out = []; sme = []
for n, d in sh:
    k = round(d*30); out.append(f"{n:10s} {k/30:.4f} 1   # from frame {f} ({f/30:.3f} s), {k} frames"); sme.append(f"{n}:0,{n}:{k/60:.3f},{n}:{(k-1)/30:.3f}"); f += k
(H/"kojima_timing.txt").write_text("# name seconds speed. Cut to the words of the voice (voice/words.json). Whole frames of 1/30 s.\n"+"\n".join(out)+"\n"); pathlib.Path("/tmp/sme_k.txt").write_text("\n".join(sme)+"\n"); print(f)
