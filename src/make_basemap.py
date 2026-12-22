import numpy as np, math, json, base64, io
from PIL import Image
lat0=44.82; lon0=20.46; mlat=111320; mlon=111320*math.cos(math.radians(lat0))
pts=[(621,338,44.8257158,20.4557649),(632,252,44.8286677,20.4563297),(843,518,44.8198216,20.4660411),(1070,599,44.81717,20.47680),(878,781,44.8112354,20.4679267),(975,718,44.8133806,20.4721259),(841,618,44.816647,20.4660427),(1069,527,44.81934,20.47673),(840,648,44.8154602,20.4656549),(896,615,44.8168277,20.4688768)]
P=np.array([[p[0],p[1],1] for p in pts],float); E=np.array([[p[3],p[2],1] for p in pts])
B,_,_,_=np.linalg.lstsq(E,P[:,:2],rcond=None)  # (lon,lat,1)->(px,py) in 1312 coords
s=4772/1312
im=Image.open('/tmp/work/pdf/hi-1.png').convert('RGB')
# target bounds
S,N,W,Ea=44.8080,44.8320,20.4520,20.4850
Wt=1500; Ht=int(Wt*((N-S)*mlat)/((Ea-W)*mlon))
# output pixel (u,v) -> lon=W+u*(Ea-W)/Wt, lat=N-v*(N-S)/Ht -> src px (in hi-res) = s*B^T [lon,lat,1]
dl=(Ea-W)/Wt; dt=-(N-S)/Ht
# src_x = s*(B00*lon + B10*lat + B20)
a=s*B[0,0]*dl; b=s*B[1,0]*dt; c=s*(B[0,0]*W+B[1,0]*N+B[2,0])
d=s*B[0,1]*dl; e=s*B[1,1]*dt; f=s*(B[0,1]*W+B[1,1]*N+B[2,1])
out=im.transform((Wt,Ht),Image.AFFINE,(a,b,c,d,e,f),resample=Image.BICUBIC,fillcolor=(232,228,218))
# mask the legend panel: anything whose source x < 385 (1312 coords)
buf=io.BytesIO(); out.save(buf,'JPEG',quality=62,optimize=True)
print(Wt,Ht,len(buf.getvalue()))
out.save('/tmp/work/build/basemap.jpg','JPEG',quality=62,optimize=True)
json.dump({"bounds":[[S,W],[N,Ea]]},open('/tmp/work/build/basemap.json','w'))
