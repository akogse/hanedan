# saglam kaledeki iki catlak kalenin kendi tasiyla kapatilir
import numpy as np,cv2
from PIL import Image
c=np.array(Image.open('/home/claude/hanedan/assets/kale_buyuk.webp').convert('RGBA')); o=c.copy(); B=o[:,:,2::-1].copy(); D=B.copy()
def kop(sx,sy,w,h,dx,dy,ay=False,poly=None):
    global D
    S=B[sy:sy+h,sx:sx+w].copy(); S=S[:,::-1].copy() if ay else S; k=np.zeros((h,w),np.uint8); k[2:-2,2:-2]=255
    D=cv2.seamlessClone(S,D,k,(dx+w//2,dy+h//2),cv2.NORMAL_CLONE)
kop(538,922,32,38,546,829)
kop(652,938,56,40,652,899); kop(652,938,56,40,652,861,True); B2=B; B=D.copy(); kop(652,938,56,40,650,880); kop(652,938,30,30,640,915); B=B2
c[:,:,:3]=D[:,:,::-1]; Image.fromarray(c).save('/tmp/b1/kale_buyuk.webp',quality=95)
cv2.imwrite('/tmp/b1/kare/kb.jpg',cv2.resize(np.hstack([B[800:1000,500:760],D[800:1000,500:760]]),None,fx=2.6,fy=2.6))
