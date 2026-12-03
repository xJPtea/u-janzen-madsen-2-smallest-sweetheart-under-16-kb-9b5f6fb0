import json, os, re

MOODS = dict(zip(
    "happy sad tired anxious angry excited lonely bored".split(),
    "yay sorry rest breathe vent thrilling company game".split()))
W = lambda s: re.findall(r"[^\W_]+", s)
I = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
O = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(O, exist_ok=True)

for f in os.listdir(I):
    d = json.load(open(os.path.join(I, f), encoding="utf-8"))
    msg = d["message"]
    mw = {w.lower() for w in W(msg) if len(w) >= 3}
    rec = []
    for h in d["history"]:
        if h.startswith("user: "):
            ws = W(h[6:])
            if any(len(w) >= 3 and w.lower() in mw for w in ws):
                for w in ws:
                    if w[0].isupper() and w != "I" and w not in rec:
                        rec.append(w)
    r = d["name"] + ", " + MOODS[d["mood"]]
    if rec:
        r += ", " + ", ".join(rec)
    r += ". i am here for you."
    last = [h[11:] for h in d["history"] if h.startswith("companion: ")]
    if last and [w.lower() for w in W(r)] == [w.lower() for w in W(last[-1])]:
        r += " again"
    names = []
    for w in W(msg):
        if w[0].isupper() and w != "I" and w not in names:
            names.append(w)
    rem = []
    for n in names:
        if rem and len(rem[-1]) + 1 + len(n) <= 90:
            rem[-1] += " " + n
        else:
            rem.append(n)
    out = {"reply": r, "remember": rem[:10]}
    open(os.path.join(O, f[:-3] + ".out"), "w", encoding="utf-8").write(
        json.dumps(out, ensure_ascii=False) + "\n")
