exec(open('/tmp/h/pkt.py').read().split("if __name__")[0]); from plan import takim
KU=Image.open(R+'/assets/kule_gozcu_3.webp').convert('RGBA')
def ciz(k,F,g,sp,hv,kutu=None,yol=None,ad=''):
    T=tab(k); im=resim(T['img']); W,H,X0,Y0=T['W'],T['H'],T['X0'],T['Y0']
    if kutu: NX,NY,NW=kutu; NH=NW*1024/1536; q=1536/NW; c=np.full((1024,1536,3),128,np.uint8); w,h=round(W*q),round(H*q); ox,oy=round((X0-NX)*q),round((Y0-NY)*q); s_=cv2.resize(im,(w,h),interpolation=3); 
    else: NX,NY,NW,NH=X0,Y0,W,H; q=1536/W; c=cv2.resize(im,(1536,1024),interpolation=3)
    if kutu: x0,y0=max(ox,0),max(oy,0); x1,y1=min(1536,ox+w),min(1024,oy+h); c[y0:y1,x0:x1]=s_[y0-oy:y1-oy,x0-ox:x1-ox]
    X=lambda x,y:(round((x-NX)*q),round((y-NY)*q)); v=Image.fromarray(c[:,:,::-1]).convert('RGBA'); sc=g/912*q; f=X(*F)
    if yol: a=np.array(v.convert('RGB'))[:,:,::-1].copy(); cv2.polylines(a,[np.int32([X(*p) for p in yol])],False,(80,130,180),int(88*q)); v=Image.fromarray(a[:,:,::-1]).convert('RGBA')
    cas=takim(hv); cas=cas.resize((round(1536*sc),round(1024*sc)),1); L=Image.new('RGBA',(1536,1024)); L.paste(cas,(round(f[0]-375*sc),round(f[1]-868*sc))); v.alpha_composite(L); t=KU.resize((round(222*q),round(355*q)),1)
    for x,y in sorted(sp,key=lambda z:z[1]): a,b=X(x,y); d=Image.new('RGBA',(1536,1024)); d.paste(t,(round(a-111*q),round(b-280*q))); v.alpha_composite(d)
    a=np.array(v.convert('RGB'))[:,:,::-1].copy()
    for gx in range(-500,3200,250): z=X(gx,0); cv2.putText(a,str(gx),(z[0],14),0,.4,(255,255,255),1); cv2.line(a,(z[0],18),(z[0],1023),(255,255,255),1) if gx%500==0 else 0
    for gy in range(-500,1700,250): z=X(0,gy); cv2.putText(a,str(gy),(2,z[1]),0,.4,(255,255,255),1); cv2.line(a,(0,z[1]),(1535,z[1]),(255,255,255),1) if gy%500==0 else 0
    return a
if __name__=='__main__':
    T=tab('stage9_donus'); print(T['W'],T['H'],T['X0'],T['Y0'],T['g'],AG['h09d'],T['P'],T['sp'],T['kh'] and T['kh'][1]); T=tab('stage14_tam'); print(T['P'],AG['h14t'],T['g'],T['kh'] and T['kh'][1])
    a=ciz('stage14_tam',(2110,670),760,[(240,0),(240,300),(240,600),(616,150),(616,440),(616,740),(980,60),(980,370),(1270,470),(1010,700),(1560,560),(1330,730)],'',(-560,-700,3679),[(1450,890),(1640,880),(1850,830),(2010,740),(2100,672)])
    b=ciz('stage9_donus',AG['h09d'],tab('stage9_donus')['g'],[],'')
    cv2.imwrite('/tmp/h/pl.jpg',np.vstack([a,b]),[1,85])
