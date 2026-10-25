"""HM49: capture rendered-PDF evidence. No visual-QA certification or publication."""
from pathlib import Path
import argparse,hashlib,json,csv
import pdfplumber
import pypdfium2 as pdfium
from PIL import Image,ImageDraw
OUT=Path('tex_staged/hm49_pdfqa')
EXPECTED='2b01e09e015adaa699240024b562dbd72849973a'
TERMS=['weather contrasts with a paired reference','sensitivity to humidity provenance and target weights']

def capture(source,out,pin=None):
    raw=source.read_bytes();blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
    if pin is not None and blob!=pin:raise ValueError('PDF differs from inspected HM48 build; do not bypass')
    hits=[];rows=[];texts=[]
    with pdfplumber.open(source) as pdf:
        for i,page in enumerate(pdf.pages):
            text=page.extract_text() or '';texts.append(text)
            halves=[page.crop((0,0,page.width/2,page.height)),page.crop((page.width/2,0,page.width,page.height))]
            normals=[' '.join(t.lower().split()) for t in [text]+[(p.extract_text() or '') for p in halves]]
            if any(term in normal for term in TERMS for normal in normals):hits.append(i)
            chars=[c for c in page.chars if c.get('text','').strip()]
            outside=sum(c['x0']<-.5 or c['top']<-.5 or c['x1']>page.width+.5 or c['bottom']>page.height+.5 for c in chars)
            rows.append(dict(page=i+1,text_chars=len(text),glyphs=len(chars),minimum_font_pt=min((c['size'] for c in chars),default=None),glyphs_outside_page=outside,weather_heading=i in hits))
    if not hits:raise ValueError('Weather headings not found; inspect text before selecting pages')
    out.mkdir(parents=True,exist_ok=True);n=len(rows);selected=sorted({j for i in hits for j in range(max(0,i-1),min(n,i+2))})
    pdf=pdfium.PdfDocument(raw)
    def image(i,scale):
        page=pdf[i];bitmap=page.render(scale=scale);im=bitmap.to_pil().convert('RGB').copy();bitmap.close();page.close();return im
    for i in selected:
        image(i,2).save(out/f'page_{i+1:03d}.png');(out/f'page_{i+1:03d}.txt').write_text(texts[i],encoding='utf-8')
    sheets=[]
    for start in range(0,n,6):
        sheet=Image.new('RGB',(1000,2010),'white');draw=ImageDraw.Draw(sheet)
        for k,i in enumerate(range(start,min(start+6,n))):
            im=image(i,.75);im.thumbnail((480,630));x=(k%2)*500+10;y=(k//2)*670+25;sheet.paste(im,(x,y));draw.text((x,y-18),f'PDF page {i+1}',fill='black')
        name=f'overview_{start+1:03d}_{min(start+6,n):03d}.png';sheet.save(out/name);sheets.append(name)
    pdf.close()
    with (out/'page_metrics.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    data={'source':str(source),'source_git_blob':blob,'source_sha256':hashlib.sha256(raw).hexdigest(),'pages':n,'heading_pages':[i+1 for i in hits],'detail_pages':[i+1 for i in selected],'overview_sheets':sheets,'visual_QA':'PENDING_REVIEW','scope':'Full-document layout overviews; weather-heading pages and neighbors at144dpi. Glyph metrics do not establish good typography or detect every overlap.'}
    (out/'manifest.json').write_text(json.dumps(data,indent=2),encoding='utf-8');return data

def selftest():
    import tempfile
    from reportlab.pdfgen import canvas
    with tempfile.TemporaryDirectory() as t:
        root=Path(t);p=root/'fixture.pdf';c=canvas.Canvas(str(p))
        for text in ['Before','Weather contrasts with a paired reference','After']:c.drawString(40,700,text);c.showPage()
        c.save();r=capture(p,root/'qa')
        assert r['heading_pages']==[2] and r['detail_pages']==[1,2,3]
        assert len(list((root/'qa').glob('page_*.png')))==3
        assert r['visual_QA']=='PENDING_REVIEW'
        try:capture(p,root/'bad','wrong');raise AssertionError('Wrong PDF accepted')
        except ValueError:pass
        print('PASS: discovery, neighboring pages, rendered outputs, source pin and no false QA certification; synthetic PDF only')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');a=p.parse_args()
    if a.selftest:selftest()
    else:print(json.dumps(capture(Path('hh_preliminary_analysis.pdf'),OUT,EXPECTED),indent=2))
