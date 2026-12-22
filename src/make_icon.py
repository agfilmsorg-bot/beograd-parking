from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
dark='#2b2f3a'; blue='#1f7fc9'
def art(S=2048,k=1.0):
    im=Image.new('RGB',(S,S)); d=ImageDraw.Draw(im)
    top=(190,240,90); bot=(128,206,52)
    for y in range(S):
        t=y/S; d.line([(0,y),(S,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    def P(v): return S/2+(v-.5)*S*k
    def R(v): return v*S*k
    # soft shadow of the car
    sh=Image.new('L',(S,S),0); sd=ImageDraw.Draw(sh)
    sd.rounded_rectangle([P(.24),P(.22),P(.76),P(.54)],radius=R(.10),fill=140)
    sd.rounded_rectangle([P(.14),P(.46),P(.86),P(.80)],radius=R(.11),fill=140)
    for x in (.20,.68): sd.rounded_rectangle([P(x),P(.74),P(x+.12),P(.88)],radius=R(.04),fill=140)
    im.paste((60,120,20),(0,0),sh.filter(ImageFilter.GaussianBlur(R(.02))))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle([P(.24),P(.20),P(.76),P(.52)],radius=R(.10),fill='#ffffff')
    d.rounded_rectangle([P(.30),P(.26),P(.70),P(.47)],radius=R(.06),fill='#bfe0ff')
    for x in (.20,.68): d.rounded_rectangle([P(x),P(.72),P(x+.12),P(.86)],radius=R(.04),fill=dark)
    d.rounded_rectangle([P(.14),P(.44),P(.86),P(.78)],radius=R(.11),fill='#ffffff')
    for x in (.29,.71):
        d.ellipse([P(x-.085),P(.52),P(x+.085),P(.69)],fill='#fff3b8',outline=dark,width=int(R(.012)))
        d.ellipse([P(x-.035),P(.565),P(x+.035),P(.635)],fill=dark)
        d.ellipse([P(x-.012),P(.572),P(x+.012),P(.596)],fill='white')
    d.rounded_rectangle([P(.40),P(.62),P(.60),P(.74)],radius=R(.025),fill=blue)
    f=ImageFont.truetype(F,int(R(.10))); bb=d.textbbox((0,0),'P',font=f)
    d.text((P(.5)-(bb[2]+bb[0])/2,P(.68)-(bb[3]+bb[1])/2),'P',font=f,fill='white')
    return im
def icon(n,path,pad=0):
    art(k=1-pad).resize((n,n),Image.LANCZOS).save(path)
