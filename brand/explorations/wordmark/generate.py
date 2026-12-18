import math
import os
OUT=os.path.dirname(os.path.abspath(__file__))
INK='#0B1430'; BLUE='#2747F0'
def diag(xa,ya,xb,yb,s):
    th=math.atan2(abs(yb-ya),abs(xb-xa)); t=s/math.sin(th)
    return f"M{xa-t/2:.2f},{ya}L{xa+t/2:.2f},{ya}L{xb+t/2:.2f},{yb}L{xb-t/2:.2f},{yb}Z"
def arm(xa,ya,xb,yb,s,xc):
    th=math.atan2(abs(yb-ya),abs(xb-xa)); t=s/math.sin(th)
    def at(x0,y0,x1,y1):
        k=(xc-x0)/(x1-x0); return y0+(y1-y0)*k
    yR=at(xa+t/2,ya,xb+t/2,yb); yL=at(xa-t/2,ya,xb-t/2,yb)
    return f"M{xa-t/2:.2f},{ya}L{xa+t/2:.2f},{ya}L{xc:.2f},{yR:.2f}L{xc:.2f},{yL:.2f}Z"
def rect(x,y,w,h): return f"M{x:.2f},{y:.2f}h{w:.2f}v{h:.2f}h{-w:.2f}Z"
def ring(cx,cy,r,s):  # filled ring via evenodd
    ro=r+s/2; ri=r-s/2
    return (f"M{cx+ro:.2f},{cy}A{ro} {ro} 0 1 0 {cx-ro:.2f},{cy}A{ro} {ro} 0 1 0 {cx+ro:.2f},{cy}Z"
            f"M{cx+ri:.2f},{cy}A{ri} {ri} 0 1 1 {cx-ri:.2f},{cy}A{ri} {ri} 0 1 1 {cx+ri:.2f},{cy}Z")
def arch(x,s,w,top=30,base=100):  # n/h shoulder: two stems joined by a half ring
    R=(w-s)/2; cy=top+s/2+R
    ro=R+s/2; ri=R-s/2
    return (f"M{x:.2f},{base}V{cy:.2f}A{ro} {ro} 0 0 1 {x+w:.2f},{cy:.2f}V{base}h{-s}V{cy:.2f}"
            f"A{ri} {ri} 0 0 0 {x+s:.2f},{cy:.2f}V{base}Z")
def lc(ch,x,s):
    d=[]; R=35-s/2
    if ch=='t': d+=[rect(x+12-s/2+ s/2-7+7-s/2+s/2, 8, s, 92) if False else rect(x+12-s/2,8,s,92), rect(x,30,34,s)]; w=34
    elif ch=='h': d+=[rect(x,0,s,100), arch(x,s,62)]; w=62
    elif ch=='i': d+=[rect(x,30,s,70), f"M{x+s/2+s*.62:.2f},12A{s*.62:.2f} {s*.62:.2f} 0 1 0 {x+s/2-s*.62:.2f},12A{s*.62:.2f} {s*.62:.2f} 0 1 0 {x+s/2+s*.62:.2f},12Z"]; w=s
    elif ch=='n': d+=[rect(x,30,s,70), arch(x,s,62)]; w=62
    elif ch=='k': d+=[rect(x,0,s,100), arm(x+50,30,x+s,68,s,x+s/2), arm(x+52,100,x+s,60,s,x+s/2)]; w=56
    elif ch=='o': d+=[ring(x+35,65,R,s)]; w=70
    elif ch=='w':
        tp=30; d+=[diag(x+9,tp,x+24,100,s),diag(x+44,tp,x+24,100,s),diag(x+44,tp,x+64,100,s),diag(x+79,tp,x+64,100,s)]; w=88
    elif ch=='e':
        a=math.radians(38); ro=R+s/2; ri=R-s/2; cx=x+35; cy=65
        ex_o=(cx+ro*math.cos(a),cy+ro*math.sin(a)); ex_i=(cx+ri*math.cos(a),cy+ri*math.sin(a))
        d+=[f"M{cx+ro:.2f},{cy}A{ro} {ro} 0 1 0 {ex_o[0]:.2f},{ex_o[1]:.2f}L{ex_i[0]:.2f},{ex_i[1]:.2f}A{ri} {ri} 0 1 1 {cx+ri:.2f},{cy}Z",
            rect(cx-ro+1,cy-s/2,2*ro-1,s)]; w=70
    elif ch=='b': d+=[rect(x,0,s,100), ring(x+35,65,R,s)]; w=70
    return d,w
def uc(ch,x,s):
    d=[]
    if ch=='T': d+=[rect(x,0,110,s),rect(x+55-s/2,0,s,100)]; w=110
    elif ch=='H': d+=[rect(x,0,s,100),rect(x+110-s,0,s,100),rect(x,50-s/2,110,s)]; w=110
    elif ch=='I': d+=[rect(x,0,s,100)]; w=s
    elif ch=='N':
        th=math.atan2(100,115-s); t=s/math.sin(th)
        d+=[rect(x,0,s,100),rect(x+115-s,0,s,100),f"M{x},0L{x+t:.2f},0L{x+115:.2f},100L{x+115-t:.2f},100Z"]; w=115
    elif ch=='K': d+=[rect(x,0,s,100),arm(x+100,0,x+s+4,64,s,x+s/2),arm(x+106,100,x+s,46,s,x+s/2)]; w=112
    elif ch=='O':
        ro=50; ri=50-s
        d+=[f"M{x+50},0H{x+90}A50 50 0 0 1 {x+90},100H{x+50}A50 50 0 0 1 {x+50},0Z"
            f"M{x+50},{s}A{ri} {ri} 0 0 0 {x+50},{100-s}H{x+90}A{ri} {ri} 0 0 0 {x+90},{s}Z"]; w=140
    elif ch=='W': d+=[diag(x+10,0,x+42,100,s),diag(x+80,0,x+42,100,s),diag(x+80,0,x+118,100,s),diag(x+150,0,x+118,100,s)]; w=160
    elif ch=='E': d+=[rect(x,0,s,100),rect(x,0,100,s),rect(x,50-s/2,94,s),rect(x,100-s,100,s)]; w=100
    elif ch=='B':
        def bowl(y0,y1,wr):
            r=(y1-y0)/2; ri=r-s
            return (f"M{x},{y0}H{x+wr-r}A{r} {r} 0 0 1 {x+wr-r},{y1}H{x}Z"
                    f"M{x+s},{y0+s}V{y1-s}H{x+wr-r}A{ri} {ri} 0 0 0 {x+wr-r},{y0+s}Z")
        d+=[bowl(0,50+s/2,98),bowl(50-s/2,100,106)]; w=106
    return d,w
def build(text,fn,s,gap,colors={}):
    x=0; groups=[]
    for i,ch in enumerate(text):
        d,w=fn(ch,x,s); groups.append((d,colors.get(i,INK))); x+=w+gap
    return groups,x-gap
def svg(groups,width,extra='',title=''):
    body=''.join(f'<path fill="{c}" fill-rule="evenodd" d="{p}"/>' for d,c in groups for p in d)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 {width+12:.0f} 112"><title>{title}</title>{body}{extra}</svg>'
ga,wa=build('thinkonweb',lc,15,9,{5:BLUE,6:BLUE})
open(f'{OUT}/a-blue-on.svg','w').write(svg(ga,wa,title='thinkonweb wordmark A'))
gb,wb=build('THINKONWEB',uc,16,26)
open(f'{OUT}/b-wide-caps.svg','w').write(svg(gb,wb,title='thinkonweb wordmark B'))
gc,wc=build('thinkonweb',lc,15,9)
dot=f'<circle cx="{wc+9+9:.2f}" cy="91" r="9" fill="{BLUE}"/>'
open(f'{OUT}/c-full-stop.svg','w').write(svg(gc,wc+27,dot,title='thinkonweb wordmark C'))

import re
for n in ['a-blue-on','b-wide-caps','c-full-stop']:
    t=open(f'{OUT}/{n}.svg').read().replace(INK,'#FFFFFF').replace(BLUE,'#7D93FF')
    open(f'{OUT}/{n}-white.svg','w').write(t)
