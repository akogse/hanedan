import json,sys,collections,bisect
def analiz(path,esik=60):
    tr=json.load(open(path,encoding='utf-8')); ev=tr['traceEvents'] if isinstance(tr,dict) else tr
    # renderer main thread
    main=None
    for e in ev:
        if e.get('ph')=='M' and e.get('name')=='thread_name' and e.get('args',{}).get('name')=='CrRendererMain':
            main=(e['pid'],e['tid']); 
    # birden fazla olabilir: sayfa olani, en cok RunTask'a sahip
    cnt=collections.Counter((e['pid'],e['tid']) for e in ev if e.get('name')=='RunTask' and e.get('ph')=='X')
    cand=[(e['pid'],e['tid']) for e in ev if e.get('ph')=='M' and e.get('name')=='thread_name' and e.get('args',{}).get('name')=='CrRendererMain']
    main=max(cand,key=lambda k:cnt[k]) if cand else cnt.most_common(1)[0][0]
    X=[e for e in ev if e.get('ph')=='X' and (e['pid'],e['tid'])==main and 'dur' in e]
    X.sort(key=lambda e:e['ts'])
    runs=[e for e in X if e['name']=='RunTask' and e['dur']/1000>=esik]
    # cpu profile
    nodes={}; samples=[]  # (ts,nodeid)
    for e in ev:
        if e.get('name')=='ProfileChunk' and (e['pid'],e['tid'])==main:
            cp=e['args']['data']['cpuProfile']; 
            for n in cp.get('nodes',[]): nodes[n['id']]=(n['callFrame'].get('functionName') or '(anon)', (n['callFrame'].get('url') or '').split('/')[-1][:30], n['callFrame'].get('lineNumber'))
            ts=e['args']['data'].get('timeDeltas',[]); sm=cp.get('samples',[]); t=e['ts'] if False else None
    # ProfileChunk ts: sample zamani = Profile.startTime + kumulatif delta; Profile olayi
    start=None
    for e in ev:
        if e.get('name')=='Profile' and (e['pid'],e['tid'])==main: start=e['args']['data']['startTime']
    t=start or 0
    for e in ev:
        if e.get('name')=='ProfileChunk' and (e['pid'],e['tid'])==main:
            d=e['args']['data']; sm=d['cpuProfile'].get('samples',[]); td=d.get('timeDeltas',[])
            for s_,dd in zip(sm,td): t+=dd; samples.append((t,s_))
    samples.sort(); sts=[s[0] for s in samples]
    out=[]
    for r in runs:
        a,b=r['ts'],r['ts']+r['dur']
        kids=[e for e in X if e is not r and e['ts']>=a and e['ts']+e['dur']<=b and e['name']!='RunTask']
        agg=collections.defaultdict(float)
        for k in kids: agg[k['name']]+=k['dur']/1000
        gc=sum(v for k,v in agg.items() if 'GC' in k or 'gc' in k)
        i0=bisect.bisect_left(sts,a); i1=bisect.bisect_right(sts,b)
        fn=collections.Counter()
        for ts_,nid in samples[i0:i1]: fn[nodes.get(nid,('?','',0))]+=1
        out.append(dict(ms=round(r['dur']/1000),gc=round(gc),top=sorted(agg.items(),key=lambda x:-x[1])[:5],fn=[(k,v) for k,v in fn.most_common(6)]))
    return len(X),len(runs),out
if __name__=='__main__':
    n,m,o=analiz(sys.argv[1]); print('main thread olay',n,'uzun gorev (>60ms)',m)
    for r in sorted(o,key=lambda r:-r['ms'])[:12]: print(r['ms'],'ms gc',r['gc'],'|',[(k,round(v)) for k,v in r['top']],'|',[(f"{k[0]}@{k[1]}:{k[2]}",v) for k,v in r['fn'][:4]])
