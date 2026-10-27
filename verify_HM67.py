from pathlib import Path
import hashlib,json

def main():
    if not Path('.git').is_dir(): raise ValueError('Run in C:\\Users\\TimothyLeung\\cear_8903_repo')
    base=Path('text_lit/qa/HM67')
    checks=json.loads((base/'checksums.json').read_text(encoding='utf-8'))
    for name,wanted in checks.items():
        p=Path(name)
        if not p.is_file() or hashlib.sha256(p.read_text(encoding='utf-8').encode()).hexdigest()!=wanted:
            raise ValueError('Packet missing or changed: '+name)
    plans=[]
    for kind in ['READING','METHOD']:
        p=Path('literature')/(kind+'_NOTES_v1.md')
        old=p.read_text(encoding='utf-8');note=(base/(kind+'_NOTES_HM67.md')).read_text(encoding='utf-8')
        if '## HM67 ' in old:
            if note.strip() not in old: raise ValueError('Note collision: '+str(p))
        else: plans.append((p,note))
    for p,note in plans:
        with p.open('a',encoding='utf-8') as f: f.write(note)
    receipt=dict(status='LOCAL_PACKET_CHECKSUMS_VERIFIED',files=len(checks),extraction_rerun=False,graphs_rerun=False,source_PDFs_copied=False,full_document_VQA_certified=False)
    (base/'local_install.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
    print(json.dumps(receipt,indent=2))
if __name__=='__main__': main()
