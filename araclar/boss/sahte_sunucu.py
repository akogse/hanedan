"""Firestore + anonim giriş taklidi (yalnız deneme). Kuralların ana koşullarını da uygular: kendi satırı, yalnız bugün, yalnız artış."""
import json,re,time,random,urllib.parse as U
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
D={}; SAY={'oku':0,'yaz':0,'red':0}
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
        if '/v1/token' in s.path: u=U.parse_qs(b)['refresh_token'][0]; return s.yan(200,{'user_id':u,'id_token':u,'refresh_token':u,'expires_in':'3600'})
        if s.path=='/kur': D.update(json.loads(b)); return s.yan(200,{})
    def yol(s): return U.unquote(s.path.split('/documents/')[1].split('?')[0])
    def do_GET(s):
        if s.path=='/say': return s.yan(200,SAY)
        if s.path=='/hepsi': return s.yan(200,D)
        SAY['oku']+=1; y=s.yol(); s.yan(200,{'fields':sar(D[y])['mapValue']['fields']}) if y in D else s.yan(404,{})
    def do_PATCH(s):
        SAY['yaz']+=1; y=s.yol(); f={k:ac(v) for k,v in json.loads(s.govde())['fields'].items()}; uid=s.headers['Authorization'].split()[1]
        if y.startswith('lig/'):
            m=U.parse_qs(s.path.split('?')[1])['updateMask.fieldPaths'][0]; e=D.get(y,{'u':{}})['u'].get(uid,{'g':{}})['g']; n=f['u'][uid]['g']; bg=str((gun()+3)%7)
            deg={k for k in set(e)|set(n) if e.get(k)!=n.get(k)}
            if m!='u.`%s`'%uid or deg-{bg} or n.get(bg,0)<e.get(bg,0) or y.split('/')[1].split('-')[0]!=str((gun()+3)//7): SAY['red']+=1; return s.yan(403,{})
            D.setdefault(y,{'u':{}})['u'][uid]=f['u'][uid]
        else: D[y]=f
        s.yan(200,{'fields':sar(D[y])['mapValue']['fields']})
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',8911),S).serve_forever()
