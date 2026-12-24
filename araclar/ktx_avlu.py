# N337: KTX_LISTE (ortam) = dosya listesi (satir basi bir yol) ise yalniz onlar; E asset (tablo_*_e*.webp) icin ktx_e.yml.
# N328: kale avlu dokulari (avlu_arka/on/dir x gunduz/gece/kis/firtina) -> KTX2 (UASTC seviye 4, RDO 0, on-carpilmis alfa; boyutlar 4'un kati; ktx_uret.py 'diger' ayari ile ayni) + PSNR dogrulama (>=32 dB)
import glob,os,subprocess,sys,json,numpy as np
from PIL import Image
B=os.environ['BASISU']; os.makedirs('hazir',exist_ok=True); os.makedirs('cikti/assets/ktx',exist_ok=True); R={}
LISTE=[l.strip() for l in open(os.environ['KTX_LISTE'],encoding='utf-8') if l.strip() and not l.startswith('#')] if os.environ.get('KTX_LISTE') else sorted(glob.glob('assets/avlu_*.webp')+glob.glob('assets/kaide*.webp'))
for f in LISTE:
    ad=os.path.splitext(os.path.basename(f))[0]
    im=Image.open(f).convert('RGBA'); W4,H4=(im.width+3)//4*4,(im.height+3)//4*4
    if (W4,H4)!=im.size:
        b=Image.new('RGBA',(W4,H4)); b.paste(im,(0,0)); im=b
    pm=Image.frombytes('RGBA',im.size,im.convert('RGBa').tobytes()); png='hazir/%s.png'%ad; pm.save(png)
    subprocess.run([B,'-ktx2','-uastc','-uastc_level','4','-no_multithreading',png,'-output_path','cikti/assets/ktx/'],check=True,stdout=subprocess.DEVNULL)
    k='cikti/assets/ktx/%s.ktx2'%ad
    d='coz/'+ad; os.makedirs(d,exist_ok=True)
    subprocess.run([B,'-unpack','-no_ktx','-output_path',d,k],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    cr=sorted(glob.glob(d+'/**/*unpacked_rgb_RGBA32*.png',recursive=True)); ca=sorted(glob.glob(d+'/**/*unpacked_a_RGBA32*.png',recursive=True))
    ps=None; c=cr
    if cr and ca:
        a=np.asarray(pm).astype(float); rgb=np.asarray(Image.open(cr[0]).convert('RGB')).astype(float); al=np.asarray(Image.open(ca[0]).convert('RGBA')).astype(float)[...,0]
        b=np.dstack([rgb,al])
        if a.shape==b.shape:
            mse=((a-b)**2).mean(); ps=99.0 if mse==0 else float(10*np.log10(255**2/mse))
    R[ad]={'webp_kb':round(os.path.getsize(f)/1024,1),'ktx2_kb':round(os.path.getsize(k)/1024,1),'boyut':list(Image.open(f).size),'psnr':None if ps is None else round(ps,2),'psnr_ok':bool(ps is not None and ps>=32.0),'cozulen':os.path.basename(c[0]) if c else None}
    print(ad,R[ad],flush=True)
json.dump(R,open('cikti/ozet.json','w'),indent=1)
ESIK=float(os.environ.get('PSNR_ESIK','32'))
for v in R.values(): v['psnr_ok']=bool(v['psnr'] is not None and v['psnr']>=ESIK)
json.dump(R,open('cikti/ozet.json','w'),indent=1)
sys.exit(0 if all(v['psnr_ok'] for v in R.values()) else 3)
