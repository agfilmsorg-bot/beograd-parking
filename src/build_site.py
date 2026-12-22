import json,base64,sys
from PIL import Image, ImageDraw, ImageFont
src='/mnt/project-files/parking-app/'
out='/tmp/work/site/'
t=open(src+'src/template.html').read()
z=json.load(open(src+'zones.geojson'))
t=t.replace('__ZONES__',json.dumps(z,ensure_ascii=False,separators=(',',':')))
t=t.replace('__BASEMAP__',base64.b64encode(open(src+'src/basemap.jpg','rb').read()).decode())
t=t.replace('__BOUNDS__',json.dumps(json.load(open(src+'src/basemap.json'))['bounds']))
import datetime
t=t.replace('__BUILD__',(datetime.datetime.utcnow()+datetime.timedelta(hours=1)).strftime('%d.%m %H:%M'))
open(out+'index.html','w').write(t)
def icon(n,path,pad=0):
    S=1024; im=Image.new('RGB',(S,S),'#0a8fd8'); d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(S*0.62*(1-pad)))
    d.rounded_rectangle([S*0.18,S*0.74,S*0.82,S*0.84],radius=S*0.05,fill='#d7263d')
    bb=d.textbbox((0,0),'P',font=f); w=bb[2]-bb[0]; h=bb[3]-bb[1]
    d.text(((S-w)/2-bb[0],S*0.40-h/2-bb[1]),'P',font=f,fill='#ffffff')
    im.resize((n,n),Image.LANCZOS).save(path)
icon(180,out+'apple-touch-icon.png'); icon(192,out+'icon-192.png'); icon(512,out+'icon-512.png'); icon(512,out+'icon-maskable-512.png',pad=0.2)
m={"name":"Резидентская парковка","short_name":"Парковка","lang":"ru","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#eef0f2","theme_color":"#eef0f2",
"icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
json.dump(m,open(out+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(out+'_headers','w').write("/manifest.webmanifest\n  Content-Type: application/manifest+json\n")
print('built')
