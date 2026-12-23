# N305: bir isin (komut + tum cocuk surecleri) bellegini 1 sn aralikla olcer (yalniz kendi baslattigi surec agaci). psutil gerekmez (ctypes).
# Kullanim: python -X utf8 -E araclar/n305_is_olc.py "<is adi>" -- komut arg...   -> satir: is | tepe WS MB | ort WS MB | tepe Private MB | sure sn
import sys, subprocess, time, ctypes, ctypes.wintypes as wt, json, os
k32 = ctypes.WinDLL('kernel32', use_last_error=True); ps = ctypes.WinDLL('psapi', use_last_error=True)
class PE(ctypes.Structure): _fields_ = [('dwSize', wt.DWORD), ('cntUsage', wt.DWORD), ('pid', wt.DWORD), ('heap', ctypes.c_void_p), ('mid', wt.DWORD), ('thr', wt.DWORD), ('ppid', wt.DWORD), ('pri', ctypes.c_long), ('fl', wt.DWORD), ('exe', ctypes.c_wchar * 260)]
class PMC(ctypes.Structure): _fields_ = [('cb', wt.DWORD), ('pf', wt.DWORD), ('peakws', ctypes.c_size_t), ('ws', ctypes.c_size_t), ('qpp', ctypes.c_size_t), ('qp', ctypes.c_size_t), ('qnpp', ctypes.c_size_t), ('qnp', ctypes.c_size_t), ('pagefile', ctypes.c_size_t), ('peakpf', ctypes.c_size_t)]
k32.CreateToolhelp32Snapshot.restype = ctypes.c_void_p; k32.OpenProcess.restype = ctypes.c_void_p
def tablo():
    h = k32.CreateToolhelp32Snapshot(2, 0); e = PE(); e.dwSize = ctypes.sizeof(PE); t = {}
    ok = k32.Process32FirstW(ctypes.c_void_p(h), ctypes.byref(e))
    while ok: t[e.pid] = (e.ppid, e.exe); ok = k32.Process32NextW(ctypes.c_void_p(h), ctypes.byref(e))
    k32.CloseHandle(ctypes.c_void_p(h)); return t
def mem(pid):
    h = k32.OpenProcess(0x1000 | 0x0010, False, pid)
    if not h: return 0, 0
    m = PMC(); m.cb = ctypes.sizeof(PMC); ok = ps.GetProcessMemoryInfo(ctypes.c_void_p(h), ctypes.byref(m), m.cb); k32.CloseHandle(ctypes.c_void_p(h))
    return (m.ws, m.pagefile) if ok else (0, 0)
def agac(kok, t):
    s = {kok}; d = True
    while d:
        d = False
        for p, (pp, _) in t.items():
            if pp in s and p not in s: s.add(p); d = True
    return s
def main():
    i = sys.argv.index('--'); ad = sys.argv[1]; cmd = sys.argv[i + 1:]
    t0 = time.time(); pr = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); ws_l = []; pv_l = []
    while pr.poll() is None:
        t = tablo(); a = [mem(p) for p in agac(pr.pid, t)]; ws_l.append(sum(x[0] for x in a) / 2**20); pv_l.append(sum(x[1] for x in a) / 2**20); time.sleep(1)
    sure = time.time() - t0; r = dict(is_=ad, tepe_ws_mb=round(max(ws_l or [0])), ort_ws_mb=round(sum(ws_l) / max(1, len(ws_l))), tepe_private_mb=round(max(pv_l or [0])), sure_sn=round(sure), kod=pr.returncode, ornek=len(ws_l))
    print(json.dumps(r, ensure_ascii=False)); open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'notlar', 'inceleme', 'n305', 'is_olcumleri.jsonl'), 'a', encoding='utf-8').write(json.dumps(r, ensure_ascii=False) + '\n')
if __name__ == "__main__": main()
