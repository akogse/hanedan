# ZIP istem.txt'ten (REMOVE/ADD koordinatlari, Image 3 px) bugunku TABLO yuvalarina uygulanmis yuva listesi uretir. world=(x3*1.875-288, y3*1.875-454)
import sys,re,json; sys.path.insert(0,'araclar'); import harita_denetim as HD
k,istem,out=sys.argv[1:4]; D=HD.veri(); sp=[tuple(q) for q in D['harita_'+k]['spots']]
t=open(istem,encoding='utf-8').read()
W=lambda x,y:(x*1.875-288,y*1.875-454)
rem=[W(*map(int,m)) for m in re.findall(r'RED X at Image 3 \((\d+),(\d+)\)',t)]
add=[W(*map(int,m)) for m in re.findall(r'(?i)GREEN (?:RING|ELLIPSE) at Image 3 \((\d+),(\d+)\)',t)]
for r in rem:
    j=min(range(len(sp)),key=lambda i:(sp[i][0]-r[0])**2+(sp[i][1]-r[1])**2); d=((sp[j][0]-r[0])**2+(sp[j][1]-r[1])**2)**.5
    print('REMOVE',[round(v) for v in r],'-> spot',j+1,sp[j],'d',round(d)); 
    if d<110: sp.pop(j)
for a in add: print('ADD',[round(v) for v in a]); sp.append((round(a[0]),round(a[1])))
print(len(sp),'yuva'); json.dump([list(q) for q in sp],open(out,'w'))
