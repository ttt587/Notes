import re, json, pathlib, collections
root = pathlib.Path(r"C:\Users\zxdyx\Desktop\github\Notes\.work\develop\src")
sig = re.compile(r"^\s{4}(?:(?:public|private|protected|static|final|synchronized|abstract|native|strictfp)\s+)+[\w<>\[\],\.\? ]+\s+(\w+)\s*\([^;{]*\)\s*(?:throws [\w\s,\.]+)?\{")
out={}; rows=[]; total=code=comment=blank=0; classes=interfaces=0; pkg=collections.Counter(); pkg_lines=collections.Counter()
for f in sorted(root.rglob("*.java")):
    text=f.read_text(encoding="utf-8",errors="replace"); lines=text.splitlines()
    c=cm=b=0; inb=False
    for line in lines:
        s=line.strip()
        if not s: b+=1
        elif inb:
            cm+=1
            if "*/" in s: inb=False
        elif s.startswith("//"): cm+=1
        elif s.startswith("/*"):
            cm+=1
            if "*/" not in s: inb=True
        else: c+=1
    total+=len(lines); code+=c; comment+=cm; blank+=b
    classes+=len(re.findall(r"^\s*(?:public\s+|final\s+|abstract\s+)*class\s+\w+", text, re.M))
    interfaces+=len(re.findall(r"^\s*(?:public\s+)?interface\s+\w+", text, re.M))
    rel=str(f.parent.relative_to(root)); pkg[rel]+=1; pkg_lines[rel]+=len(lines)
    methods=[]
    for i,line in enumerate(lines):
        m=sig.match(line)
        if not m: continue
        depth=0; started=False; end=None
        for j in range(i,len(lines)):
            s=re.sub(r'"(\\.|[^"\\])*"','""',lines[j]); s=re.sub(r"//.*","",s)
            depth+=s.count("{")-s.count("}")
            if "{" in s: started=True
            if started and depth<=0: end=j; break
        if end is not None:
            methods.append({"name":m.group(1),"line":i+1,"len":end-i+1}); rows.append((end-i+1,str(f.relative_to(root)),m.group(1),i+1))
    out[str(f.relative_to(root))]={"loc":len(lines),"methods":methods}
rows.sort(reverse=True)
print("files",len(out),"packages",len(pkg),"classes",classes,"interfaces",interfaces)
print("loc",total,"code",code,"comment",comment,"blank",blank,"comment_ratio",round(comment/total*100,1))
print("methods",len(rows),"avg",round(sum(r[0] for r in rows)/len(rows),1),"max",rows[0][0])
print("top methods:")
for r in rows[:12]: print(f"  {r[0]:4d} {r[1]}:{r[3]} {r[2]}")
print("packages:")
for k in sorted(pkg_lines): print(f"  {k}: files={pkg[k]} loc={pkg_lines[k]}")
pathlib.Path(r"C:\Users\zxdyx\Desktop\github\Notes\.work\raw\structure.json").write_text(json.dumps(out,ensure_ascii=False),encoding="utf-8")
