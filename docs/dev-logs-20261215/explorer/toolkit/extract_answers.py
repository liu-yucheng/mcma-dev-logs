import re, io, sys, glob

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

BOXED = re.compile(r"\\boxed\{")
for d in sorted(glob.glob("calculus-*/")):
    html = open(d + "attempt.html", encoding="utf-8").read()
    n = len(BOXED.findall(html))
    # grab up to the first 3 boxed fragments with balanced braces
    frags = []
    for m in BOXED.finditer(html):
        depth, i = 1, m.end()
        start = i
        while i < len(html) and depth > 0 and i - start < 400:
            c = html[i]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            i += 1
        frags.append(html[start : i - 1])
        if len(frags) >= 3:
            break
    print(d[:-1], f"[{n} boxed]")
    for f in frags:
        f2 = re.sub(r"\\[a-zA-Z]+", " ", f)
        f2 = re.sub(r"[{}$\\]", "", f2)
        print("   *", " ".join(f2.split())[:110])
