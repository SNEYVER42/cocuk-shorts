"""python motor/kont.py final/b22_sapka.mp4 -> boyut, süre, ses seviyesi, ani kare değişimi"""
import sys
sys.path.insert(0,'motor')
import cv2,sys,subprocess,importlib.util as u,numpy as np,re,os,glob
for f in sys.argv[1:]:
    b=os.path.basename(f)[:3]
    s=u.spec_from_file_location('sahneler_'+b,f'bolumler/{b}/sahneler.py');M=u.module_from_spec(s);s.loader.exec_module(M)
    kes=[a for _,a,_ in M.B.sahneler]
    v=cv2.VideoCapture(f);n=int(v.get(7));onc=None;D=[]
    while True:
        ok,k=v.read()
        if not ok:break
        k=cv2.resize(k,(90,160),interpolation=3).astype(np.int16)
        D.append(0 if onc is None else float(np.abs(k-onc).mean()));onc=k
    D=np.array(D); bek=[i for i,x in enumerate(D) if x>9 and min(abs(i/24-a) for a in kes)>.45 and x>3*np.median(D[max(0,i-6):i+7])]
    e=subprocess.run(['ffmpeg','-nostats','-i',f,'-af','ebur128','-vn','-f','null','-'],capture_output=True,text=True).stderr
    print('KONTROL',b,int(v.get(3)),int(v.get(4)),n,round(n/24,1),'sn',re.findall(r'I:\s+(-?[\d.]+)',e)[-1],'LUFS beklenen',round(M.B.toplam,1),'sıçrama',[(i,round(D[i],1)) for i in bek],flush=True)
