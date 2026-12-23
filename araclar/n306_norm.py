# N306: istem.txt NORMALIZE + TARA. Her teslim/tek/<h>/istem.txt: TASK is listesi duzgun numarali, 'N jobs' sayisi dogru, Image 3 legend isaret renklerine gore (resim pikselinden), REMOVE/MOVE cumleleri tam,
# bridge foot ayri is, cyan yok, FORBIDDEN sonda. Kullanim: python -X utf8 -E araclar/n306_norm.py [--yaz]   (--yaz yoksa yalniz tarar)
import os, re, sys, glob, zipfile
import numpy as np, cv2
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TEK = os.path.join(KO, 'teslim', 'tek'); YAZ = '--yaz' in sys.argv
SAY = {1: 'one job', 2: 'two jobs', 3: 'three jobs', 4: 'four jobs', 5: 'five jobs'}
RENK = {'red': (0, 0, 255), 'green': (0, 220, 0), 'yellow': (0, 255, 255), 'blue': (255, 90, 0), 'orange': (0, 140, 255)}   # BGR
def var_mi(im, c, esik=150): return int((np.abs(im.astype(int) - np.array(c)).sum(2) <= 30).sum()) >= esik
def paragraflar(t):
    i = t.index('TASK ('); j = t.index('FORBIDDEN'); return t[:i], t[i:j], t[j:]
def norm(h):
    d = os.path.join(TEK, h); p = os.path.join(d, 'istem.txt'); t = open(p, encoding='utf-8').read(); im = cv2.imread(os.path.join(d, '3_duzeltme_isaretli.png'))
    pre, task, post = paragraflar(t); sorun = []
    lines = task.split('\n'); head = lines[0]; body = '\n'.join(lines[1:])
    PL = r'(MOVE BUILD PLATES|REMOVE A BUILD PLATE|REMOVE BUILD PLATES|ADD BUILD PLATES)'
    jobs, other, cur = [], [], None
    for ln in body.split('\n'):
        m = re.match(r'^(\d+)\. (.*)', ln)
        if m: cur = [m.group(2)]; jobs.append(cur); continue
        if ln.startswith(('Output exactly', 'The corrected illustration')): other.append(ln); cur = None; continue
        if re.match(PL, ln) or re.match(r'BRIDGE FOOT TRANSITION', ln): jobs.append([ln]); cur = jobs[-1]; continue
        if ln.strip() == '': cur = None; continue
        if cur is not None: cur.append(ln)
        elif ln.startswith('The courtyard floor must stay') and jobs: jobs[0].append(ln)
        else: other.append(ln)
    txt = [' '.join(j).strip() for j in jobs]
    plate = [s for s in txt if re.match(PL, s)]; bridge = [s for s in txt if s.startswith('BRIDGE FOOT')]; rest = [s for s in txt if s not in plate and s not in bridge]
    body_p = ' '.join(re.sub(r'^' + PL + r'( \([^)]*\))?:?\.? ?', '', s) for s in plate)
    segs = [x.strip() for x in re.split(r'(?=Plate R\d+ \(RED X)|(?=NEW plate G\d+:)', body_p) if x.strip()]
    Rs = [x for x in segs if x.startswith('Plate R')]; Gs = [x for x in segs if not x.startswith('Plate R')]
    paras = []
    if Rs: paras.append(('REMOVE A BUILD PLATE. ' if len(Rs) == 1 else 'REMOVE BUILD PLATES. ') + ' '.join(Rs))
    if Gs: paras.append('ADD BUILD PLATES. ' + ' '.join(Gs))
    for s in bridge: paras.append(re.sub(r'^BRIDGE FOOT TRANSITION[:.] ?', 'BRIDGE FOOT TRANSITION. ', s).replace(' and do not move or reshape the road.', ' and do not move or reshape the road (the only road change allowed is this paving texture on its last 60-100 px).'))
    out = ['%d. %s' % (n, s) for n, s in enumerate(rest, 1)]
    njob = len(out) + len(paras)
    yeni_task = 'TASK (%s in ONE pass, output ONE image)\n' % SAY[njob] + '\n'.join(out) + '\n' + '\n'.join(other) + '\n\n' + '\n\n'.join(paras) + '\n\n'
    # Image 3 legend
    has = {k: var_mi(im, c) for k, c in RENK.items()}
    isl = '\n'.join(out + paras)
    if 'Plate R' in isl and not has['red']: sorun.append('istemde kirmizi X var, resimde yok')
    if not ('Plate R' in isl) and has['red']: sorun.append('resimde kirmizi var, istemde Plate R yok')
    if ('NEW plate G' in isl) != has['green']: sorun.append('yesil daire istem/resim uyumsuz')
    if ('BLUE' in isl) != has['blue']: sorun.append('mavi cerceve istem/resim uyumsuz')
    if ('BRIDGE FOOT' in isl) != has['orange']: sorun.append('turuncu F istem/resim uyumsuz')
    if 'CYAN' in t.upper() and 'CYAN' in (pre + yeni_task + post).upper(): sorun.append('CYAN kaldi')
    for k in re.findall(r'Plate R\d+ \(RED X[^\n]*?is REMOVED completely: [^\n]*?\.', isl): pass
    for m in re.finditer(r'Plate R(\d+) \(RED X at Image 3 \((\d+),(\d+)\)', isl): pass
    rn = len(re.findall(r'Plate R\d+ \(RED X', isl)); rc = sum(1 for sg in isl.split('Plate R')[1:] if 'is REMOVED completely: ' in sg and len(sg.split('is REMOVED completely: ')[1].strip()) >= 20)
    if rn != rc: sorun.append('REMOVE cumlesi eksik (%d X, %d tam cumle)' % (rn, rc))
    m = re.search(r'(- Image 3 \(3_duzeltme_isaretli\.png.*?)(?=\n\n|\n- Image|\nTASK)', pre, flags=re.S)
    mapping = re.search(r'To map a position from Image 3 to Image 1:[^\n]*', pre); mp = (' ' + mapping.group(0)) if mapping else ''
    leg = ['MARKINGS on the illustration:']
    if has['red']: leg.append('RED X/ellipse = a build plate to remove')
    if has['green']: leg.append('GREEN ellipse = where a new build plate must be painted')
    if has['yellow']: leg.append('thin YELLOW outline (and arrows, if present) = the current castle courtyard (the paved floor enclosed by the stone wall)')
    if has['blue']: leg.append('translucent GHOST + BLUE frame = the fixed castle; the BLUE frame marks only the ground footprint (floor, wall base, bridge ends), the towers and wall tops of the ghost rise ABOVE the frame and are NOT inside it, so do not treat the frame as the inside of the wall')
    if has['orange']: leg.append('ORANGE rectangle (letter F) = the road end where the castle bridge or stairs meets the ground')
    legtxt = '- Image 3 (3_duzeltme_isaretli.png, 1536x1024): the same illustration at full size with ' + leg[0] + ' ' + '; '.join(leg[1:]) + '. The markings only show positions; they must NOT appear in the result.' + mp
    if m: pre2 = pre.replace(m.group(1), legtxt)
    else: pre2 = pre; sorun.append('Image 3 satiri bulunamadi')
    post2 = re.sub(r'leftover [^;]*marks[^;]*;', 'leftover %s marks, ghost, outlines or text;' % ', '.join(c for c, k in (('red', 'red'), ('green', 'green'), ('yellow', 'yellow'), ('blue', 'blue'), ('orange', 'orange')) if has[k]), post, count=1)
    yeni = pre2 + yeni_task + post2
    n_is = njob; sayi_ok = ('(%s in ONE' % SAY[n_is]) in yeni
    if not sayi_ok: sorun.append('is sayisi tutmuyor')
    if not yeni.rstrip().endswith('.png') or ('BRIDGE FOOT' in yeni and yeni.index('FORBIDDEN') < yeni.index('BRIDGE FOOT')): sorun.append('FORBIDDEN/OUTPUT sirasi')
    if YAZ and not sorun:
        open(p, 'w', encoding='utf-8').write(yeni)
        z = zipfile.ZipFile(os.path.join(TEK, h + '.zip'), 'w', zipfile.ZIP_DEFLATED)
        for f in sorted(os.listdir(d)):
            if f.lower().endswith(('.png', '.jpg', '.jpeg')) or f == 'istem.txt': z.write(os.path.join(d, f), h + '/' + f)
        z.close()
    return n_is, sorun, has
if __name__ == '__main__':
    for d in sorted(glob.glob(os.path.join(TEK, 'h*'))):
        if os.path.isdir(d): h = os.path.basename(d); n, s, has = norm(h); print(h, 'is', n, 'renk', [k for k, v in has.items() if v], 'SORUN' if s else 'ok', s)
