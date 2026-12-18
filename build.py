# src.html içindeki __FACE__ / __FOOD2__ ... yer tutucularını base64 görsellerle doldurup index.html üretir
import base64, os
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'src.html')).read()
for key,fn in [('__FACE__','face.jpg'),('__FOOD2__','food2.jpg'),('__FOOD3__','food3.jpg'),('__FOOD4__','food4.jpg'),('__USTA__','usta.jpg')]:
    s=s.replace(key,base64.b64encode(open(os.path.join(D,fn),'rb').read()).decode())
open(os.path.join(D,'index.html'),'w').write(s)
print("index.html built")
