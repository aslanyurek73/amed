import urllib.request, concurrent.futures

kaynaklar = ['https://raw.githubusercontent.com/batuhansabri55/AkcagozTV_Canli/main/tr.m3u', 'https://raw.githubusercontent.com/eakcabag/canli-tv/main/paket.m3u', 'https://raw.githubusercontent.com/kimbumuratyavuz/capcanli/main/spqr.m3u']

with open("liste.m3u", encoding="utf-8") as f:
    mevcut = [l.strip() for l in f if l.strip()]
chs, seen, p = [], set(), []
for l in mevcut:
    if l.startswith("#EXTINF"): p = [l]
    elif l.startswith("#EXTVLCOPT") and p: p.append(l)
    elif l.startswith("http"):
        u = p[0].upper().replace("İ", "I")
        if p and ("FILISTIN" in u):
            chs.append(p + [l])
            seen.add(l)
        p = []
for url in kaynaklar:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        lines = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore").splitlines()
        p = []
        for l in lines:
            l = l.strip()
            if l.startswith("#EXTINF"): p = [l]
            elif l.startswith("#EXTVLCOPT") and p: p.append(l)
            elif l.startswith("http"):
                if p and l not in seen:
                    chs.append(p + [l])
                    seen.add(l)
                p = []
    except Exception as e:
        print("Kaynak hatasi:", url, e)
yasak = ["BRIC", "SATRANC", "REAL MADRID", "NBA", "FBTV", "FB TV", "SINEMA", "MOVIE", "TJK", "TAY TV", "HABER", "NTV", "CNN", "DIYANET", "BELGESEL", "COCUK", "MUZIK", "GERMANY", "RUSYA", "BI KANAL", "BIKANAL"]
yasak = ["BRIC", "SATRANC", "REAL MADRID", "NBA", "FBTV", "FB TV", "SINEMA", "MOVIE", "TJK", "TAY TV", "HABER", "NTV", "CNN", "DIYANET", "BELGESEL", "COCUK", "MUZIK", "GERMANY", "RUSYA", "BI KANAL", "BIKANAL"]
filtreli = []
for c in chs:
    u = c[0].upper().replace("Ç", "C").replace("Ç", "C").replace("İ", "I").replace("Ü", "U").replace("Ü", "U").replace("Ö", "O").replace("ö", "O").replace("Ş", "S").replace("ş", "S")
    if any(k in u for k in ["FILISTIN"]):
        filtreli.append(c)
        continue
    if any(y in u for y in yasak): continue
    if any(s in u for s in ["SPOR", "SPORT", "BEIN", "TIVIBU"]): filtreli.append(c)
def chk(c):
    try:
        req = urllib.request.Request(c[-1], headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=3) as resp:
            return c if resp.status == 200 else None
    except: return None
with concurrent.futures.ThreadPoolExecutor(50) as ex:
    act = [r for r in ex.map(chk, filtreli) if r]
out = ["#EXTM3U"]
for c in act: out.extend(c)
with open("liste.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print(f"Guncelleme tamam! Aktif kanal: {len(act)}")
