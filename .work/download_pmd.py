import urllib.request, time, os
url = "https://ghfast.top/https://github.com/pmd/pmd/releases/download/pmd_releases%2F7.30.0/pmd-dist-7.30.0-bin.zip"
dest = r"C:\Users\zxdyx\Desktop\github\Notes\.work\tools\pmd-dist-7.30.0-bin.zip"
req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
t0=time.time()
with urllib.request.urlopen(req, timeout=60) as r, open(dest,"wb") as f:
    total=int(r.headers.get("Content-Length") or 0); done=0; last=0
    while True:
        chunk=r.read(1024*256)
        if not chunk: break
        f.write(chunk); done+=len(chunk)
        if time.time()-last>5:
            print(f"{done*100/total:5.1f}% {done/1048576:6.1f}MB", flush=True); last=time.time()
print("DONE", os.path.getsize(dest), f"{time.time()-t0:.0f}s")
