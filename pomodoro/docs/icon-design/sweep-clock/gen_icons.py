# BOOST 앱 아이콘 시안 3종 생성기 (Pillow, 결정적). 실행: python3 gen_icons.py
# 색: SAND/SWEEP 테마 값 (집중 #FF4B4B, 휴식 #3DDC84, 흰 글자+검정 외곽선). 도형만 사용(글자 없음).
import math, os
from PIL import Image, ImageDraw, ImageFont

RED=(255,75,75); GRN=(61,220,132); WHITE=(255,255,255); BLACK=(0,0,0)
TUBE=(40,40,44); TICK=(150,150,155)
M=512; S=4; HI=M*S; C=M/2
SAFE=226   # 핵심 도형 반지름 상한(내접원 256의 약 88%)

def p(x,y): return (x*S,y*S)
def box(cx,cy,r): return (*p(cx-r,cy-r),*p(cx+r,cy+r))
def new(): return Image.new('RGB',(HI,HI),BLACK)

def sweep():
    """1 SWEEP: 흰 테두리 시계판, 12시부터 시계방향으로 남은 집중 시간이 빨강 부채꼴, 흰 바늘."""
    im=new(); d=ImageDraw.Draw(im)
    R=222
    d.ellipse(box(C,C,R),fill=WHITE)            # 흰 베젤
    d.ellipse(box(C,C,R-20),fill=BLACK)
    r=R-38
    # SWEEP 테마: 남은 시간 = 빨강, 바늘이 12시에서 시계방향으로 지나간 곳은 검정
    d.pieslice(box(C,C,r),-90+110,270,fill=RED)   # 바늘 위치 = 12시에서 110°
    # 휴식 예고: 12시 직전 작은 초록 조각
    d.pieslice(box(C,C,r),270-38,270,fill=GRN)
    # 바늘(검정 외곽선 + 흰색)
    a=math.radians(-90+110); tx,ty=C+(r+2)*math.cos(a),C+(r+2)*math.sin(a)
    d.line([p(C,C),p(tx,ty)],fill=BLACK,width=34*S)
    d.line([p(C,C),p(tx,ty)],fill=WHITE,width=18*S)
    d.ellipse(box(C,C,30),fill=BLACK); d.ellipse(box(C,C,22),fill=WHITE)
    return im

def bolt():
    """2 SAND BOLT: 아래에서 차오르는 빨강(SAND 채움) 원판 + 검정 외곽선 흰 번개(BOOST)."""
    im=new(); d=ImageDraw.Draw(im); R=222
    d.ellipse(box(C,C,R),fill=TUBE)
    fill=Image.new('L',(HI,HI),0); ImageDraw.Draw(fill).rectangle((0,int(268*S),HI,HI),fill=255)
    disc=Image.new('L',(HI,HI),0); ImageDraw.Draw(disc).ellipse(box(C,C,R),fill=255)
    from PIL import ImageChops
    im.paste(Image.new('RGB',(HI,HI),RED),(0,0),ImageChops.multiply(fill,disc))
    d=ImageDraw.Draw(im)
    d.line([p(C-math.sqrt(R*R-12*12),268),p(C+math.sqrt(R*R-12*12),268)],fill=(255,190,190),width=6*S)  # SAND 수면선
    pts=[(296,92),(162,284),(246,284),(214,424),(352,222),(268,222),(318,92)]
    m=Image.new('L',(M,M),0); ImageDraw.Draw(m).polygon(pts,fill=255)
    m=m.resize((HI,HI),Image.LANCZOS).point(lambda v:255 if v>127 else 0)
    from PIL import ImageFilter
    ol=m.resize((M,M),Image.LANCZOS).filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(1)).resize((HI,HI),Image.LANCZOS)  # 검정 외곽선 약 12px
    im.paste(Image.new('RGB',(HI,HI),BLACK),(0,0),ol)
    im.paste(Image.new('RGB',(HI,HI),WHITE),(0,0),m)
    return im

def tubes():
    """3 TWIN TUBES: 설정 화면처럼 회색 튜브 두 개, 왼쪽 빨강 집중(높음) · 오른쪽 초록 휴식(낮음)."""
    im=new(); d=ImageDraw.Draw(im)
    w=150; g=26; top,bot=74,438; rad=52
    xl=C-g/2-w; xr=C+g/2
    for x in (xl,xr): d.rounded_rectangle((*p(x,top),*p(x+w,bot)),radius=rad*S,fill=TUBE)
    d.rounded_rectangle((*p(xl,184),*p(xl+w,bot)),radius=rad*S,fill=RED)
    d.rounded_rectangle((*p(xr,342),*p(xr+w,bot)),radius=rad*S,fill=GRN)
    # 수면선(SAND 테마의 밝은 선)
    d.line([p(xl+8,184+2),p(xl+w-8,184+2)],fill=(255,190,190),width=6*S)
    return im

CONCEPTS=[('1-sweep','SWEEP CLOCK',sweep),('2-bolt','SAND BOLT',bolt),('3-tubes','TWIN TUBES',tubes)]

def circ(im,bg=BLACK):
    s=im.size[0]; m=Image.new('L',(s*4,s*4),0); ImageDraw.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255)
    m=m.resize((s,s),Image.LANCZOS); o=Image.new('RGB',(s,s),bg); o.paste(im.convert('RGB'),(0,0),m); return o

def compare(items):
    F='/usr/share/fonts/truetype/sand-box/google/Barlow Semi Condensed/BarlowSemiCondensed-SemiBold.ttf'
    fl=ImageFont.truetype(F,26); fs=ImageFont.truetype(F,17)
    cols=['square 192','circle mask 192','48 · 1x','48 circle · 1x','list mock (48, grey row)']
    cw=[212,212,90,110,300]; W=200+sum(cw); rh=230; H=56+rh*len(items)
    o=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(o)
    x=200
    for c,w in zip(cols,cw): d.text((x,18),c,font=fs,fill=(160,160,165)); x+=w
    for i,(lab,im) in enumerate(items):
        y=56+i*rh; d.text((16,y+80),lab,font=fl,fill=WHITE)
        i192=im.resize((192,192),Image.LANCZOS).convert('RGB'); i48=im.resize((48,48),Image.LANCZOS).convert('RGB')
        x=200; o.paste(i192,(x,y)); x+=cw[0]
        o.paste(circ(i192),(x,y)); x+=cw[1]
        o.paste(i48,(x,y+72)); x+=cw[2]
        o.paste(circ(i48),(x,y+72)); x+=cw[3]
        # 워치 앱 목록 행 흉내: 짙은 회색 둥근 행 + 원형 48px 아이콘 + 막대(글자 자리)
        d.rounded_rectangle((x,y+58,x+280,y+134),radius=38,fill=(30,30,32))
        o.paste(circ(i48,(30,30,32)),(x+14,y+72)); d.rounded_rectangle((x+76,y+88,x+200,y+104),radius=8,fill=(200,200,205))
    return o

if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    items=[('current',Image.open('current-logo.png').convert('RGB').resize((512,512),Image.LANCZOS))]
    for folder,name,fn in CONCEPTS:
        os.makedirs(folder,exist_ok=True)
        img=fn().resize((M,M),Image.LANCZOS)
        img.convert('RGBA').save(f'{folder}/icon-512.png',optimize=True)
        img.resize((192,192),Image.LANCZOS).convert('RGBA').save(f'{folder}/icon-192.png',optimize=True)
        items.append((f'{folder[0]}  {name}',img))
    compare(items).save('compare.png',optimize=True)
    print('done')
