"""Rebuild the standalone PDF used by Hexagon v4. The current TeX diagram uses computations/figure.py."""
from math import log, isqrt
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import reportlab

def sigma(n):
    return sum(d+(n//d if d*d != n else 0) for d in range(1,isqrt(n)+1)
               if n % d == 0)

def make():
    root=Path(reportlab.__file__).parent/'fonts'
    for family,file in [('Vera','Vera.ttf'),('VeraI','VeraIt.ttf')]:
        pdfmetrics.registerFont(TTFont(family,str(root/file)))
    w,h=445,136
    c=canvas.Canvas(str(Path(__file__).resolve().parent.parent / 'paper' / 'support.pdf'),
                    pagesize=(w,h),invariant=1)
    c.setTitle('Supporting line through 12 and 60')
    x=lambda s: 28+390*(s-.48)/4.58
    y=lambda t: 20+104*(t-.015)/1.16
    points={n:(log(n),log(sigma(n)/n)) for n in range(2,121)}
    m,b=points[12]
    slope=log(6/5)/log(5)
    line=lambda s:b+slope*(s-m)
    for n,(s,t) in points.items():
        assert t<=line(s)+1e-14
    def stroke(color,width):
        c.setStrokeColor(HexColor(color));c.setLineWidth(width)
    def fill(color): c.setFillColor(HexColor(color))
    def label(X,Y,text,size=8,align='c',font='Vera'):
        c.setFont(font,size)
        {'c':c.drawCentredString,'r':c.drawRightString,'l':c.drawString}[align](X,Y,text)
    for j in (.25,.5,.75,1):
        stroke('#DFE5E7',.38);c.line(28,y(j),418,y(j));fill('#4C5D68')
        label(23,y(j)-2.2,f'{j:.2f}',6.7,'r')
    stroke('#859BA1',.55);c.line(28,19,419,19);c.line(28,19,28,127)
    for i in range(1,6):
        c.line(x(i),19,x(i),16);label(x(i),7,str(i),7)
    label(426,16,'s',9,'l','VeraI');label(17,124,'y',9,'c','VeraI')
    for n,(s,t) in points.items():
        fill('#99AEB8')
        c.circle(x(s),y(t),1.25,stroke=0,fill=1)
    stroke('#1B6A70',1.3)
    c.line(x(.55),y(line(.55)),x(5.02),y(line(5.02)))
    for n in [12,60]:
        s,t=points[n]
        stroke('#528787',.65);c.setDash(2.3,2.4)
        c.line(x(s),19,x(s),y(t));c.setDash()
        fill('#AB4B26');c.circle(x(s),y(t),2.75,stroke=0,fill=1)
        label(x(s),y(t)+7.1,f'n = {n}',8)
    for n in [2,6,120]:
        s,t=points[n];fill('#203B50')
        c.circle(x(s),y(t),1.9,stroke=0,fill=1)
        dx,dy={2:(4,5),6:(-4,-9),120:(-5,-10)}[n]
        label(x(s)+dx,y(t)+dy,str(n),7.5,'l' if n==2 else 'r')
    c.showPage();c.save()

if __name__=='__main__':
    make()
