"""python motor/tara.py b22 -> render öncesi bütün kareleri minik tuvalde dener, çizim hatasını saniyeler içinde bulur."""
import sys,importlib.util
from pathlib import Path
import cairocffi as cairo
sys.path.insert(0,'motor')
b=sys.argv[1]
sp=importlib.util.spec_from_file_location('s',f'bolumler/{b}/sahneler.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
n=0
for i in range(int(round(m.TOPLAM*24))):
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32,8,8))  # minik tuval: yalnız hata arar
    try: m.ciz(c,i/24)
    except Exception as x:
        n+=1
        if n<3: print(b,i,type(x).__name__,x)
print(b,'hatalı kare',n,flush=True)
