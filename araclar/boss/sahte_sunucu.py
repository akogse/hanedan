"""Firestore + anonim giriş taklidi (yalnız deneme). Kuralların ana koşullarını da uygular: kendi satırı, yalnız bugün, yalnız artış."""
import json,re,time,random,urllib.parse as U
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
D={}; SUR={}; APPLE={}; SAY={'oku':0,'yaz':0,'red':0}
gun=lambda:int(time.time()//86400)
def ac(v):
    if 'stringValue' in v: return v['stringValue']
    if 'integerValue' in v: return int(v['integerValue'])
    return {k:ac(q) for k,q in v['mapValue'].get('fields',{}).items()}
def sar(v): return {'stringValue':v} if isinstance(v,str) else {'integerValue':str(v)} if isinstance(v,int) else {'mapValue':{'fields':{k:sar(q) for k,q in v.items()}}}
class S(BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def yan(s,k,o):
        b=json.dumps(o).encode(); s.send_response(k); s.send_header('Access-Control-Allow-Origin','*'); s.send_header('Access-Control-Allow-Headers','*'); s.send_header('Access-Control-Allow-Methods','*'); s.send_header('Content-Type','application/json'); s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_OPTIONS(s): s.yan(200,{})
    def govde(s): return s.rfile.read(int(s.headers.get('Content-Length',0) or 0))
    def do_POST(s):
        b=s.govde().decode()
        if 'signUp' in s.path: u='ben%04d'%random.randrange(9999); return s.yan(200,{'localId':u,'idToken':u,'refreshToken':u,'expiresIn':'3600'})
        if 'signInWithIdp' in s.path:
            q=json.loads(b); a=U.parse_qs(q['postBody'])['id_token'][0]; e=q.get('idToken')
            if a in APPLE and e and APPLE[a]!=e: return s.yan(200,{'errorMessage':'FEDERATED_USER_ID_ALREADY_LINKED','needConfirmation':True})
            u=APPLE.setdefault(a,e or 'yeni%04d'%random.randrange(9999)); return s.yan(200,{'localId':u,'idToken':u,'refreshToken':u,'expiresIn':'3600'})
        if 'revokeToken' in s.path: SAY['iptal']=SAY.get('iptal',0)+1; return s.yan(200,{})
        if 'accounts:delete' in s.path:
            u=json.loads(b)['idToken']; [APPLE.pop(k) for k in list(APPLE) if APPLE[k]==u]; SAY['silinen']=SAY.get('silinen',0)+1; return s.yan(200,{})
        if '/v1/token' in s.path: u=U.parse_qs(b)['refresh_token'][0]; return s.yan(200,{'user_id':u,'id_token':u,'refresh_token':u,'expires_in':'3600'})
        if s.path.split('?')[0].endswith(':runQuery'):
            SAY['oku']+=1; f=json.loads(b)['structuredQuery']['where']['compositeFilter']['filters']; lo,hi=[int(x['fieldFilter']['value']['integerValue']) for x in f]
            l=sorted([(v['s'],k) for k,v in D.items() if k.startswith('ittifak/') and lo<v.get('s',0)<hi],reverse=True)[:8]
            return s.yan(200,[{'document':{'name':'projects/x/databases/(default)/documents/'+k,'fields':sar(D[k])['mapValue']['fields']}} for _,k in l] or [{'readTime':'x'}])
        if s.path=='/kur': D.update(json.loads(b)); return s.yan(200,{})
    def yol(s): return U.unquote(s.path.split('/documents/')[1].split('?')[0])
    def do_GET(s):
        if s.path=='/say': return s.yan(200,SAY)
        if s.path=='/hepsi': return s.yan(200,D)
        SAY['oku']+=1; y=s.yol(); s.yan(200,{'fields':sar(D[y])['mapValue']['fields'],'updateTime':str(SUR.get(y,0))}) if y in D else s.yan(404,{})
    def do_DELETE(s):
        y=s.yol(); uid=s.headers['Authorization'].split()[1]
        if y.split('/')[1]!=uid: SAY['red']+=1; return s.yan(403,{})
        D.pop(y,None); s.yan(200,{})
    def do_PATCH(s):
        SAY['yaz']+=1; y=s.yol(); f={k:ac(v) for k,v in json.loads(s.govde())['fields'].items()}; uid=s.headers['Authorization'].split()[1]
        q=U.parse_qs(s.path.split('?')[1]) if '?' in s.path else {}; ms=q.get('updateMask.fieldPaths')
        if ('currentDocument.exists' in q and y in D) or ('currentDocument.updateTime' in q and q['currentDocument.updateTime'][0]!=str(SUR.get(y,0))): SAY['on']=SAY.get('on',0)+1; return s.yan(409,{})
        SUR[y]=SUR.get(y,0)+1
        if y.startswith('ittifak/'):
            h=(gun()+3)//7; e=D.get(y); yeni=json.loads(json.dumps(e)) if e else {'u':{}}
            if not ms: yeni=f
            for m in ms or []:
                if m.startswith('u.'):
                    k=m[3:-1]
                    if k in f.get('u',{}): yeni['u'][k]=f['u'][k]
                    else: yeni['u'].pop(k,None)
                elif m in f: yeni[m]=f[m]
            eu=e['u'] if e else {}; deg={k for k in set(eu)|set(yeni['u']) if eu.get(k)!=yeni['u'].get(k)}; n=len(yeni['u']); r=yeni['u'].get(uid); o=eu.get(uid)
            ok=n<=30 and (yeni['s']==h*100+(n if n<30 else 0) or ms==['sv'])
            ok&=deg<={uid,yeni.get('cik')} and all(k==uid or (k not in yeni['u'] and eu[k]['v']<h-2) for k in deg)
            if r and uid in deg:
                ok&=r['v']==h and ((o is None and r['p']==0) or (o is not None and o['v']==h and 0<=r['p']-o['p']<=1000 and r['pv']==o['pv'] and r['pp']==o['pp']) or (o is not None and o['v']<h and r['p']<=1000))
            if e and yeni.get('sv')!=e.get('sv'): ok&=uid in eu and yeni['sv']['h']==h and (e.get('sv') or {'h':0})['h']!=h
            if not ok: SAY['red']+=1; print('RED',y,ms,f,flush=True); return s.yan(403,{})
            D[y]=yeni
        elif y.startswith('kayit/'):
            if y.split('/')[1]!=uid or (y in D and f['n']!=D[y]['n']+1): SAY['red']+=1; return s.yan(403,{})
            D[y]=f
        elif y.startswith('savas/'):
            if ms==['b'] and 'b' not in D.get(y,{'b':1}): D[y]['b']=f['b']
            elif not ms and y not in D: D[y]=f
            else: SAY['red']+=1; return s.yan(403,{})
        elif y.startswith('lig/'):
            m=U.parse_qs(s.path.split('?')[1])['updateMask.fieldPaths'][0]; e=D.get(y,{'u':{}})['u'].get(uid,{'g':{}})['g']
            if uid not in f.get('u',{}): D[y]['u'].pop(uid,None); return s.yan(200,{'fields':{}})
            n=f['u'][uid]['g']; bg=str((gun()+3)%7)
            deg={k for k in set(e)|set(n) if e.get(k)!=n.get(k)}
            if m!='u.`%s`'%uid or deg-{bg} or n.get(bg,0)<e.get(bg,0) or y.split('/')[1].split('-')[0]!=str((gun()+3)//7): SAY['red']+=1; return s.yan(403,{})
            D.setdefault(y,{'u':{}})['u'][uid]=f['u'][uid]
        elif y.startswith('posta/'):
            q=U.parse_qs(s.path.split('?')[1]) if '?' in s.path else {}; m=q.get('updateMask.fieldPaths',[None])[0]
            if m is None and uid==y.split('/')[1] and not f['p']: D[y]={'p':{}}
            elif m=='p.`%s`'%uid and list(f['p'])==[uid]: D.setdefault(y,{'p':{}})['p'][uid]=f['p'][uid]
            else: SAY['red']+=1; return s.yan(403,{})
        else: D[y]=f
        s.yan(200,{'fields':sar(D[y])['mapValue']['fields']})
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',8911),S).serve_forever()
