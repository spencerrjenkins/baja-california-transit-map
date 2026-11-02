from pathlib import Path
import json,subprocess,concurrent.futures
from PIL import Image
import numpy as np

H=Path(__file__).resolve().parent;D=H/'cache/roster_2017';JOBS=[];ROWS=[]
for page in range(10,18):
 im=Image.open(D/f'p{page:02}.png').convert('L');a=np.array(im);h,w=a.shape
 # Detect long dark grid borders, accepting scan skew as a small vertical band.
 dark=(a<int(140));dilated=np.logical_or.reduce([np.roll(dark,shift,axis=0) for shift in range(-5,6)]);coverage=dilated[:,int(.17*w):int(.87*w)].mean(axis=1); coverage[dilated[:,:int(.12*w)].mean(axis=1)>.8]=0
 ys=np.flatnonzero(coverage>.80);ys=ys[(ys>h*.21)&(ys<h*.95)];groups=[]
 for y in ys:
  if not groups or y-groups[-1][-1]>12:groups.append([int(y)])
  else:groups[-1].append(int(y))
 bounds=[round(sum(g)/len(g)) for g in groups];print(page,bounds)
 for i,(top,bot) in enumerate(zip(bounds,bounds[1:])):
  if bot-top<35:continue
  row={'page':page,'row':i,'bounds':[top,bot]};ROWS.append(row)
  for key,left,right in [('source_id',.162,.205),('operator',.208,.495),('name',.501,.778)]:
   p=D/f'cell_{page}_{i}_{key}.png';im.crop((int(left*w),top+4,int(right*w),bot-4)).save(p);JOBS.append((row,key,p))
def ocr(j):
 row,key,p=j;r=subprocess.run(['tesseract',str(p),'stdout','-l','eng','--psm','6'],capture_output=True,text=True,check=True);return row,key,r.stdout.strip()
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for row,key,value in pool.map(ocr,JOBS):row[key]=value
(H/'roster_2017_cells.json').write_text(json.dumps(ROWS,ensure_ascii=False,indent=2));print('rows',len(ROWS))
