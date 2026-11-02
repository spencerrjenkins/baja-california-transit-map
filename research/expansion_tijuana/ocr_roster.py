from pathlib import Path
import fitz,subprocess,concurrent.futures,json,hashlib
H=Path(__file__).resolve().parent;pdf=H/'cache/2017_cabildo_11-11.pdf';out=H/'cache/roster_2017';out.mkdir(exist_ok=True)
doc=fitz.open(pdf)
for i,page in enumerate(doc):
 path=out/f'p{i+1:02}.png'
 if not path.exists():page.get_pixmap(matrix=fitz.Matrix(2,2)).save(path)
def ocr(p):
 f=p.with_suffix('.txt')
 if not f.exists():
  r=subprocess.run(['tesseract',str(p),'stdout','-l','eng','--psm','3'],text=True,capture_output=True,check=True);f.write_text(r.stdout)
 return f.name
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 print(list(pool.map(ocr,sorted(out.glob('*.png')))))
(H/'roster_2017_ocr.txt').write_text('\n\n'.join(f'--- SOURCE PAGE {i+1} ---\n'+(out/f'p{i+1:02}.txt').read_text() for i in range(len(doc))))
print('done',len(doc))
