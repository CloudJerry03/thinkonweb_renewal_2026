import math, os
OUT=os.path.dirname(os.path.abspath(__file__))
INK='#0B1430'; BLUE='#2747F0'
def rect(x,y,w,h): return f"M{x:.2f},{y:.2f}h{w:.2f}v{h:.2f}h{-w:.2f}Z"
def poly(pts): return 'M'+'L'.join(f"{a:.2f},{b:.2f}" for a,b in pts)+'Z'
def diag(xa,ya,xb,yb,s):
    th=math.atan2(abs(yb-ya),abs(xb-xa)); t=s/math.sin(th)
    return poly([(xa-t/2,ya),(xa+t/2,ya),(xb+t/2,yb),(xb-t/2,yb)])
def arm(xa,ya,xb,yb,s,xc):
    th=math.atan2(abs(yb-ya),abs(xb-xa)); t=s/math.sin(th)
    at=lambda x0,y0,x1,y1: y0+(y1-y0)*(xc-x0)/(x1-x0)
    return poly([(xa-t/2,ya),(xa+t/2,ya),(xc,at(xa+t/2,ya,xb+t/2,yb)),(xc,at(xa-t/2,ya,xb-t/2,yb))])
def ring(cx,cy,ro,ri):
    return (f"M{cx+ro:.2f},{cy}A{ro} {ro} 0 1 0 {cx-ro:.2f},{cy}A{ro} {ro} 0 1 0 {cx+ro:.2f},{cy}Z"
            f"M{cx+ri:.2f},{cy}A{ri} {ri} 0 1 1 {cx-ri:.2f},{cy}A{ri} {ri} 0 1 1 {cx+ri:.2f},{cy}Z")
def power(cx,cy,ro,ri,s,g=34,top=None):
    P=lambda r,a:(cx+r*math.sin(math.radians(a)),cy-r*math.cos(math.radians(a)))
    o1,o2,i2,i1=P(ro,g),P(ro,360-g),P(ri,360-g),P(ri,g)
    arc=(f"M{o1[0]:.2f},{o1[1]:.2f}A{ro} {ro} 0 1 1 {o2[0]:.2f},{o2[1]:.2f}L{i2[0]:.2f},{i2[1]:.2f}"
         f"A{ri} {ri} 0 1 0 {i1[0]:.2f},{i1[1]:.2f}Z")
    return arc, rect(cx-s/2,cy-ro-2 if top is None else top,s,ro+2-(ro-ri)*0.2 if top is None else cy-top)
S=16
def uc(ch,x,v=None,s=S):
    n=[];f=[]
    if ch=='T': n=[rect(x,0,110,s),rect(x+55-s/2,0,s,100)]; w=110
    elif ch=='H': n=[rect(x,0,s,100),rect(x+110-s,0,s,100),rect(x,50-s/2,110,s)]; w=110
    elif ch=='I':
        if v=='cursor': f=[rect(x,-18,s,136)]
        else: n=[rect(x,0,s,100)]
        w=s
    elif ch=='N':
        th=math.atan2(100,115-s); t=s/math.sin(th)
        n=[rect(x,0,s,100),rect(x+115-s,0,s,100),poly([(x,0),(x+t,0),(x+115,100),(x+115-t,100)])]; w=115
    elif ch=='K':
        if v=='open':
            W=x+104; ax=x+s+13; th=math.atan2(50,W-ax); t=s/math.sin(th)
            n=[rect(x,0,s,100)]; f=[poly([(W-t,0),(W,0),(ax+t,50),(W,100),(W-t,100),(ax,50)])]
        else:
            n=[rect(x,0,s,100),arm(x+100,0,x+s/2,60,s,x+s/2),diag(x+46,35.2,x+106,100,s)]
            if v=='shared': f=n[1:]; n=n[:1]
        w=112
    elif ch=='O':
        ri=50-s
        if v=='power':
            a,b=power(x+52,50,52,52-s,s); f=[a,b]; w=104
        elif v=='link':
            f=[f"M{x+50},0H{x+110}V100H{x+50}A50 50 0 0 1 {x+50},0Z"
               f"M{x+50},{s}A{ri} {ri} 0 0 0 {x+50},{100-s}H{x+110-s}V{s}Z"]; w=110
        else:
            n=[f"M{x+50},0H{x+90}A50 50 0 0 1 {x+90},100H{x+50}A50 50 0 0 1 {x+50},0Z"
               f"M{x+50},{s}A{ri} {ri} 0 0 0 {x+50},{100-s}H{x+90}A{ri} {ri} 0 0 0 {x+90},{s}Z"]; w=140
    elif ch=='W':
        if v=='cross':
            f=[diag(x+8,0,x+46,100,s),diag(x+84,0,x+46,100,s),diag(x+46,0,x+84,100,s),diag(x+122,0,x+84,100,s)]; w=130
        else:
            n=[diag(x+10,0,x+42,100,s),diag(x+80,0,x+42,100,s),diag(x+80,0,x+118,100,s),diag(x+150,0,x+118,100,s)]; w=160
    elif ch=='E':
        if v=='lines': f=[rect(x,0,96,s),rect(x,50-s/2,96,s),rect(x,100-s,96,s)]; w=96
        else: n=[rect(x,0,s,100),rect(x,0,100,s),rect(x,50-s/2,94,s),rect(x,100-s,100,s)]; w=100
    elif ch=='B':
        def bowl(y0,y1,wr):
            r=(y1-y0)/2; ri=r-s
            return (f"M{x},{y0}H{x+wr-r}A{r} {r} 0 0 1 {x+wr-r},{y1}H{x}Z"
                    f"M{x+s},{y0+s}V{y1-s}H{x+wr-r}A{ri} {ri} 0 0 0 {x+wr-r},{y0+s}Z")
        n=[bowl(0,50+s/2,98),bowl(50-s/2,100,106)]; w=106
    if v=='blue': f+=n; n=[]
    return n,f,w
def lc(ch,x,v=None,s=15):
    n=[];f=[];R=35-s/2
    def arch(x,top=30,base=100,w=62):
        r=(w-s)/2; cy=top+s/2+r; ro=r+s/2; ri=r-s/2
        return (f"M{x:.2f},{base}V{cy:.2f}A{ro} {ro} 0 0 1 {x+w:.2f},{cy:.2f}V{base}h{-s}V{cy:.2f}"
                f"A{ri} {ri} 0 0 0 {x+s:.2f},{cy:.2f}V{base}Z")
    if ch=='t': n=[rect(x+12-s/2,8,s,92),rect(x,30,34,s)]; w=34
    elif ch=='h': n=[rect(x,0,s,100),arch(x)]; w=62
    elif ch=='i':
        r=s*.62; n=[rect(x,30,s,70),f"M{x+s/2+r:.2f},12A{r} {r} 0 1 0 {x+s/2-r:.2f},12A{r} {r} 0 1 0 {x+s/2+r:.2f},12Z"]; w=s
    elif ch=='n': n=[rect(x,30,s,70),arch(x)]; w=62
    elif ch=='k': n=[rect(x,0,s,100),arm(x+50,30,x+s,68,s,x+s/2),arm(x+52,100,x+s,60,s,x+s/2)]; w=56
    elif ch=='o':
        if v=='power': a,b=power(x+36,65,36,36-s,s,top=24); f=[a,b]; w=72
        else: n=[ring(x+35,65,R+s/2,R-s/2)]; w=70
    elif ch=='w': n=[diag(x+9,30,x+24,100,s),diag(x+44,30,x+24,100,s),diag(x+44,30,x+64,100,s),diag(x+79,30,x+64,100,s)]; w=88
    elif ch=='e':
        a=math.radians(38); ro=R+s/2; ri=R-s/2; cx=x+35; cy=65
        eo=(cx+ro*math.cos(a),cy+ro*math.sin(a)); ei=(cx+ri*math.cos(a),cy+ri*math.sin(a))
        n=[f"M{cx+ro:.2f},{cy}A{ro} {ro} 0 1 0 {eo[0]:.2f},{eo[1]:.2f}L{ei[0]:.2f},{ei[1]:.2f}A{ri} {ri} 0 1 1 {cx+ri:.2f},{cy}Z",rect(cx-ro+1,cy-s/2,2*ro-1,s)]; w=70
    elif ch=='b': n=[rect(x,0,s,100),ring(x+35,65,R+s/2,R-s/2)]; w=70
    return n,f,w
def build(text,fn,gap,var={},join={}):
    x=0;N=[];F=[]
    for i,ch in enumerate(text):
        n,f,w=fn(ch,x,var.get(i)); N+=n; F+=f
        x+= w-join[i] if i in join else w+gap
    return N,F,x-gap
def svg(N,F,w,ink,feat):
    p=lambda d,c:''.join(f'<path fill="{c}" fill-rule="evenodd" d="{q}"/>' for q in d)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -24 {w+12:.0f} 148">{p(N,ink)}{p(F,feat)}</svg>'
C=[]
def concept(key,title,idea,N,F,w):
    for suf,ink,feat in [('',INK,INK),('-accent',INK,BLUE),('-blue',BLUE,BLUE),('-white','#FFFFFF','#FFFFFF')]:
        open(f'{OUT}/{key}{suf}.svg','w').write(svg(N,F,w,ink,feat))
    C.append((key,title,idea))
U='THINKONWEB'; G=26
concept('01-link-on','이어진 ON','O의 오른쪽 획이 그대로 N이 돼요. 생각이 웹으로 이어진다는 뜻, MANUSCRIPT LINK의 "링크"',*build(U,uc,G,{5:'link',6:'blue'},{5:S}))
concept('02-power-o','전원 O','ON의 O를 전원 버튼(⏻)으로. 읽으면 THINK ON, 켜져 있는 회사',*build(U,uc,G,{5:'power'}))
concept('03-cursor-i','커서 I','THINK의 I를 글 쓰는 커서처럼 길게. 원고를 쓰고 생각하는 순간. 사이트에서 깜빡이게 할 수 있어요',*build(U,uc,G,{2:'cursor'}))
concept('04-lines-e','줄 E','WEB의 E를 세로획 없이 세 줄로. 원고의 글줄, 정리된 정보',*build(U,uc,G,{8:'lines'}))
concept('05-open-k','열린 K','K의 팔을 세로획에서 떼어 냄. 닫혀 있지 않은 생각, 다음으로 나아가는 방향',*build(U,uc,G,{4:'open'}))
concept('06-cross-w','엮인 W','W의 두 V를 겹쳐 가운데가 엮이게. 웹(그물), 사람과 학회를 엮는 일',*build(U,uc,G,{7:'cross'}))
concept('07-nk','N과 K가 한 획','N의 마지막 획이 K의 첫 획. 일이 끊기지 않고 이어지는 흐름',*build(U,uc,G,{3:'blue',4:'shared'},{3:S}))
concept('08-power-o-lc','전원 o (소문자)','02번을 소문자로. 더 부드럽고 친근해요',*build('thinkonweb',lc,9,{5:'power'}))
cards=''.join(f'''<div class="c"><div class="hd2"><h2>{k+1}. {t}</h2><p>{d}</p></div>
<div class="big"><img src="{n}.svg"></div>
<div class="row"><div class="cell"><img src="{n}-accent.svg"><span>특징만 파랑</span></div><div class="cell"><img src="{n}-blue.svg"><span>전체 파랑</span></div><div class="cell dark"><img src="{n}-white.svg"></div><div class="cell"><img class="tiny" src="{n}.svg"><span>헤더 크기</span></div></div></div>''' for k,(n,t,d) in enumerate(C))
open(f'{OUT}/sheet.html','w').write('''<!doctype html><meta charset="utf-8"><style>body{margin:0;font-family:"Pretendard","Noto Sans KR",sans-serif;background:#F2F6FF;padding:24px;display:grid;grid-template-columns:1fr 1fr;gap:16px;color:#0B1430}
.c{background:#fff;border-radius:16px;padding:26px 30px}.hd2 h2{font-size:18px;margin:0}.hd2 p{margin:6px 0 0;font-size:13.5px;color:#4A5570;line-height:1.5}
.big{margin:26px 0 22px}.big img{height:66px;max-width:100%}.row{display:flex;gap:10px;align-items:stretch}
.cell{flex:1;border:1px solid #E2E8F4;border-radius:10px;padding:12px;display:flex;flex-direction:column;gap:6px;justify-content:center}.cell img{width:100%}.cell img.tiny{width:auto;height:18px}
.cell span{font-size:11px;color:#7A859E}.dark{background:#0B1430;border-color:#0B1430}</style>'''+cards)
