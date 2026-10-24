from pathlib import Path
for kind in ('READING','METHOD'):
    target=Path('literature')/(kind+'_NOTES_v1.md')
    addition=Path('literature')/(kind+'_NOTES_v1_add_HM35.md')
    text=target.read_text(encoding='utf-8'); add=addition.read_text(encoding='utf-8')
    if '## HM35 —' not in text:
        with target.open('a',encoding='utf-8') as f: f.write(add)
        print('appended',target)
    else: print('already present',target)
