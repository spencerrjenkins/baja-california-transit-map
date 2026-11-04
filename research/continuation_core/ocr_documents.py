#!/usr/bin/env python3
"""OCR public scanned procurement records into private research cache."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
import pymupdf
HERE=Path(__file__).resolve().parent
jobs=[]
for name in ['comunder_award','comunder_clarifications']:
 doc=pymupdf.open(HERE/'cache'/f'{name}.pdf')
 for i,page in enumerate(doc):
  image=HERE/'cache'/f'{name}_{i+1:02}.png'
  page.get_pixmap(matrix=pymupdf.Matrix(2.5,2.5)).save(str(image));jobs.append((name,i,image))
def recognize(job):
 name,i,image=job
 text=subprocess.check_output(['tesseract',str(image),'stdout','--psm','3'],text=True,stderr=subprocess.DEVNULL)
 return name,i,text
rows=list(ThreadPoolExecutor(2).map(recognize,jobs))
for name in ['comunder_award','comunder_clarifications']:
 text='\n'.join(f'\n=== PDF page {i+1} ===\n'+s for n,i,s in rows if n==name)
 (HERE/'cache'/f'{name}_ocr.txt').write_text(text)
 print(name,'pages',len([r for r in rows if r[0]==name]),'characters',len(text),flush=True)
