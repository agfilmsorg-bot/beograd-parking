from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
def art(S=2048, k=1.0):
    im=Image.new('RGB',(S,S)); d=ImageDraw.Draw(im)
    top=(255,214,72); bot=(255,176,46)
    for y in range(S):
        t=y/S; d.line([(0,y),(S,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    def X(v): return S/2+(v-0.5)*S*k
    def Y(v): return S/2+(v-0.5)*S*k
    def R(v): return v*S*k
    # soft shadow under car
    sh=Image.new('L',(S,S),0); sd=ImageDraw.Draw(sh)
    sd.ellipse([X(0.17),Y(0.83),X(0.83),Y(0.90)],fill=90); sh=sh.filter(ImageFilter.GaussianBlur(R(0.015)))
    im.paste((200,120,20),(0,0),sh)
    red='#e2323f'; dark='#2b2f3a'; blue='#1f7fc9'
    # cabin
    d.rounded_rectangle([X(0.31),Y(0.50),X(0.66),Y(0.68)],radius=R(0.07),fill=red)
    d.rounded_rectangle([X(0.345),Y(0.535),X(0.48),Y(0.645)],radius=R(0.03),fill='#d4ecff')
    d.rounded_rectangle([X(0.505),Y(0.535),X(0.625),Y(0.645)],radius=R(0.03),fill='#d4ecff')
    # body
    d.rounded_rectangle([X(0.17),Y(0.62),X(0.83),Y(0.80)],radius=R(0.08),fill=red)
    # headlight (eye) and taillight
    d.ellipse([X(0.745),Y(0.655),X(0.805),Y(0.715)],fill='#fff8d6')
    d.ellipse([X(0.768),Y(0.676),X(0.792),Y(0.700)],fill=dark)
    d.rounded_rectangle([X(0.175),Y(0.665),X(0.21),Y(0.705)],radius=R(0.012),fill='#ffd0d4')
    # wheels
    for cx in (0.32,0.68):
        d.ellipse([X(cx-0.085),Y(0.80-0.085),X(cx+0.085),Y(0.80+0.085)],fill=dark)
        d.ellipse([X(cx-0.035),Y(0.80-0.035),X(cx+0.035),Y(0.80+0.035)],fill='#c9ced8')
    # map pin with P
    cx,cy,r=0.5,0.27,0.175; tip=0.505
    d.polygon([(X(cx-r*0.78),Y(cy+r*0.62)),(X(cx+r*0.78),Y(cy+r*0.62)),(X(cx),Y(tip))],fill=blue)
    d.ellipse([X(cx-r),Y(cy-r),X(cx+r),Y(cy+r)],fill=blue)
    d.ellipse([X(cx-r*0.70),Y(cy-r*0.70),X(cx+r*0.70),Y(cy+r*0.70)],fill='white')
    f=ImageFont.truetype(F,int(R(0.20)))
    bb=d.textbbox((0,0),'P',font=f)
    d.text((X(cx)-(bb[2]+bb[0])/2,Y(cy)-(bb[3]+bb[1])/2),'P',font=f,fill=blue)
    return im
def icon(n,path,pad=0):
    art(k=1-pad).resize((n,n),Image.LANCZOS).save(path)
if __name__=='__main__':
    im=art(); im.resize((512,512),Image.LANCZOS).save('/tmp/work/icon_preview.png')
    # phone-size check
    m=Image.new('RGB',(560,180),'#1b2433')
    for i,s in enumerate((60,120)):
        a=im.resize((s,s),Image.LANCZOS); m.paste(a,(30+i*200,(180-s)//2))
    m.save('/tmp/work/icon_small.png')
