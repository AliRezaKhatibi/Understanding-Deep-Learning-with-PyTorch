from pathlib import Path
from PIL import Image,ImageDraw
import json, math
P=Path(__file__).parent; A=P/'assets';A.mkdir(exist_ok=True)
report=json.loads((P/'pytorch-results.json').read_text());data=json.loads((P/'data.js').read_text()[11:-1]);
def tent(x):return max(0,2*x)-4*max(0,x-.5)+2*max(0,x-1)
def comp(x,k):
 for _ in range(k):x=tent(x)
 return x
def save(name,frames):
 frames[0].save(A/(name+'.png'));frames[0].save(A/(name+'.gif'),save_all=True,append_images=frames[1:],duration=190,loop=0)
def frame(title):
 im=Image.new('RGB',(640,320),'#fffdf9');d=ImageDraw.Draw(im);d.text((24,12),title,fill='#103f36');return im,d
def line(d,ys,color='#0c5748',maxy=1):
 d.line((48,280,610,280),fill='#526760',width=2);d.line((48,45,48,280),fill='#526760',width=2);d.line([(48+i*560/(len(ys)-1),280-230*v/maxy) for i,v in enumerate(ys)],fill=color,width=3)
for name in ['fold','depth','interpolation','relu','learning','digits']:
 frames=[]
 for k in range(24):
  im,d=frame(name.upper())
  if name=='fold':
   x=k/23;line(d,[tent(i/200) for i in range(201)]);p=(48+560*x,280-230*tent(x));d.ellipse((p[0]-6,p[1]-6,p[0]+6,p[1]+6),fill='#b58a36')
  elif name=='depth':
   n=1+k//4;line(d,[comp(i/1024,n) for i in range(1025)]);d.text((450,12),f'{2**n} regions',fill='#103f36')
  elif name=='interpolation':
   n=1+k;line(d,[(i/240)**2 for i in range(241)]);line(d,[(lambda x,j: (1-(x*n-j))*(j/n)**2+(x*n-j)*((j+1)/n)**2)(i/240,min(n-1,int(i/240*n))) for i in range(241)],'#b58a36')
  elif name=='relu':
   b=(k-12)/12;line(d,[max(0,i/200+b)/2 for i in range(201)])
  elif name=='learning':
   n=2+int(k*58/23);h=report['results'][1]['history'][:n];line(d,[v[0] for v in h],maxy=2.5);line(d,[v[1] for v in h],'#b58a36',2.5);d.text((450,12),f'epoch {n}',fill='#103f36')
  else:
   s=data['samples'][k];h=s['x'];
   for idx,l in enumerate(data['models']['deep']):
    z=[sum(a*v for a,v in zip(w,h))+b for w,b in zip(l['W'],l['b'])];h=z if idx==2 else [max(0,v) for v in z]
   for i,v in enumerate(s['x']):
    q=int(v*255);x=60+i%8*26;y=55+i//8*26;d.rectangle((x,y,x+25,y+25),fill=(q,q,q))
   d.text((315,100),f'True: {s["y"]}',fill='#103f36');d.text((315,135),f'Predicted: {max(range(10),key=lambda j:h[j])}',fill='#103f36')
  frames.append(im)
 save(name,frames)
# Additional, distinct explanatory animations: activation mask and matched parameter budget.
from PIL import ImageFont
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
try: large=ImageFont.truetype(fontpath,22);small=ImageFont.truetype(fontpath,15)
except OSError: large=small=ImageFont.load_default()
for name in ['mask-flow','matched-budget']:
 frames=[]
 for k in range(25):
  im=Image.new('RGB',(800,420),'#fffdf9');d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,786,406),radius=18,outline='#d5ded6',width=2)
  if name=='mask-flow':
   x=-3+6*k/24;y=-1;z=[x+2*y+1,-x+y+2];h=[max(0,t) for t in z];o=3*h[0]-2*h[1]+.5
   d.text((40,32),'Activation mask | exact forward computation',font=large,fill='#103f36')
   for a in [(100,155),(100,265)]:
    for b in [(340,155),(340,265)]:d.line((*a,*b),fill='#b5c9c0',width=3)
   for j,a in enumerate([(340,155),(340,265)]):d.line((*a,625,210),fill='#16866b' if h[j]>0 else '#b5c9c0',width=4)
   for xx,yy,v,lab in [(100,155,x,'x1'),(100,265,y,'x2'),(340,155,h[0],'h1'),(340,265,h[1],'h2'),(625,210,o,'output')]:
    c='#0c5748' if v>0 else '#526760';d.ellipse((xx-35,yy-35,xx+35,yy+35),fill=c);d.text((xx-24,yy-10),f'{v:.2f}',font=small,fill='white');d.text((xx-18,yy+42),lab,font=small,fill='#20352f')
   d.text((40,355),f'z = ({z[0]:.2f}, {z[1]:.2f})  |  mask = ({int(z[0]>0)}, {int(z[1]>0)})',font=large,fill='#103f36')
  else:
   d.text((40,32),'Matched budgets | measured validation loss',font=large,fill='#103f36');epoch=1+int(k*59/24)
   d.line((75,340,750,340),fill='#526760',width=2);d.line((75,95,75,340),fill='#526760',width=2)
   for tick in range(6):
    v=tick*.5; yy=340-v*96;d.line((75,yy,750,yy),fill='#d5ded6');d.text((35,yy-8),f'{v:.1f}',font=small,fill='#526760')
   for i,c in [(0,'#0c5748'),(1,'#b58a36')]:
    h=report['results'][i]['history'][:epoch];pts=[(75+675*j/59,340-96*v[1]) for j,v in enumerate(h)];
    if len(pts)>1:d.line(pts,fill=c,width=4)
    else:d.ellipse((pts[0][0]-3,pts[0][1]-3,pts[0][0]+3,pts[0][1]+3),fill=c)
   d.text((85,65),'Shallow: 2410',font=small,fill='#0c5748');d.text((320,65),'Deep: 2411',font=small,fill='#b58a36');d.text((580,65),f'Epoch {epoch}',font=small,fill='#20352f');d.text((310,365),'Fixed split / seed 42',font=small,fill='#526760')
  frames.append(im)
 save(name,frames)
