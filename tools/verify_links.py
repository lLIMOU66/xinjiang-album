# -*- coding: utf-8 -*-
import json, os, re
ROOT = r"F:\Work buddy\2026-11-03-15-56-59\xinjiang-album-deploy"
p = os.path.join(ROOT, "data.js")
t = open(p, encoding="utf-8").read()
s = t[t.index("=") + 1:].strip().rstrip(";")
d = json.loads(s)

missing, refs = [], []
def add(rel):
    if not rel:
        return
    if rel.startswith("http") or rel.startswith("/"):
        return
    rel = rel[len("local/"):] if rel.startswith("local/") else rel
    refs.append(rel)
    if not os.path.exists(os.path.join(ROOT, rel)):
        missing.append(rel)

for tr in d["trips"]:
    for e in tr.get("entries", []):
        for ph in e.get("galleryImages", []):
            add(ph)
            # 高清图由缩略图映射到 hd/
            if ph.startswith("assets/"):
                add("assets/hd/" + os.path.basename(ph))
        for v in e.get("videos", []):
            add(v.get("src")); add(v.get("poster"))
        for lp in e.get("livePhotos", []):
            add(lp.get("poster")); add(lp.get("src"))

print("refs:", len(refs), "missing:", len(missing))
for m in missing:
    print("MISSING", m)

# 残留被删视频
for dead in ["bh-20261020-001", "bh-20261020-007"]:
    hit = [r for r in refs if dead in r]
    print("dead ref", dead, hit)
