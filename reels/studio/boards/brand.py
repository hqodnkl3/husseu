# شعار أركون على باب بورد المستخدم (متتبَّع)، وتضبيب ملصق مورّد الجهاز داخل البورد. python brand.py <video.mov> <media dir>
import cv2,numpy as np,sys,os,subprocess as S
V,M=sys.argv[1:3];H0=os.path.dirname(os.path.abspath(__file__))
def rd(ss,n):
    a=S.run(['ffmpeg','-v','error','-ss',str(ss),'-i',V,'-vf','fps=30','-frames:v',str(n),'-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(a,np.uint8).reshape(-1,1920,1080,3).copy()
def wr(name,fr):
    p=S.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',f'{M}/{name}'],stdin=S.PIPE)
    for f in fr:p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
g=lambda f:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
# الباب
F=rd(0,42);door=np.float32([[300,10],[1010,510],[1070,1480],[250,1920]])
W,H=1000,1450;D=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),door)
vent=cv2.perspectiveTransform(np.float32([[[620,1056],[784,1064],[790,1300],[624,1320]]]),np.linalg.inv(D))[0];print('vent',vent.round())
L=cv2.imread(H0+'/src/door_logo.png',cv2.IMREAD_UNCHANGED).astype(np.float32);lh,lw=L.shape[:2]
cx,cy,w=635,1240,500;h=w*lh/lw
A=np.float32([[w/lw,0,cx-w/2],[0,h/lh,cy-h/2],[0,0,1]])
mask=np.zeros((1920,1080),np.uint8)
for x0,y0,x1,y1 in [(360,230,460,340),(580,410,1000,830),(600,1030,1000,1340),(330,1510,430,1630)]: mask[y0:y1,x0:x1]=255
p=cv2.goodFeaturesToTrack(g(F[0]),200,.01,8,mask=mask);p0=p.copy();prev=g(F[0]);T=np.eye(3)
for i,f in enumerate(F):
    if i:
        c=g(f);q,st,_=cv2.calcOpticalFlowPyrLK(prev,c,p,None,winSize=(31,31),maxLevel=4);ok=st[:,0]==1;p,p0=q[ok],p0[ok];prev=c
        T,inl=cv2.findHomography(p0,p,cv2.RANSAC,3)
        if i%10==0:print(i,len(p),int(inl.sum()))
    X=T@D@A;im=cv2.warpPerspective(L,X,(1080,1920),flags=cv2.INTER_AREA);a=im[...,3:]/255*.93
    sh=cv2.GaussianBlur(f,(0,0),9).astype(np.float32)/235  # إضاءة الباب نفسه على الشعار
    F[i]=np.clip(f*(1-a)+im[...,:3]*np.clip(sh,0,1.05)*a,0,255)
wr('door.mp4',F)
# الداخل
ref=rd(20,1)[0];sf=cv2.SIFT_create(4000);k0,d0=sf.detectAndCompute(g(ref),None);bf=cv2.BFMatcher()
zones=[np.float32([[[672,1212],[795,1205],[800,1330],[676,1345]]]),np.float32([[[740,1368],[815,1355],[818,1405],[742,1422]]])]
def clean(name,ss,n):
    R=rd(ss,n)
    for i,f in enumerate(R):
        k,d=sf.detectAndCompute(g(f),None);m=[a for a,b in bf.knnMatch(d0,d,k=2) if a.distance<.7*b.distance]
        X,inl=cv2.findHomography(np.float32([k0[a.queryIdx].pt for a in m]),np.float32([k[a.trainIdx].pt for a in m]),cv2.RANSAC,4)
        if i%15==0:print(name,i,len(m),int(inl.sum()))
        mk=np.zeros((1920,1080),np.float32)
        for z in zones: cv2.fillConvexPoly(mk,cv2.perspectiveTransform(z,X)[0].astype(int),1)
        mk=cv2.GaussianBlur(mk,(0,0),4)[...,None];R[i]=(f*(1-mk)+cv2.GaussianBlur(f,(0,0),13)*mk)
    wr(name,R)
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__' and len(sys.argv)<4:  # أي وسيط ثالث = الباب فقط
    with ProcessPoolExecutor(3) as e: list(e.map(clean,['real1.mp4','real2.mp4','real3.mp4'],[19.6,20.7,23.0],[36,36,42]))
