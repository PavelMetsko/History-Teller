"""List untranslated inputs and verify a single language after patching."""
import argparse, subprocess, sys
from offline import HERE, BASE, CACHE, LANGS, read, plan, assemble, write

def review(lang):
    en,dep,out,todo=plan(lang)
    memory=read(CACHE/(lang+'.json'))
    todo={k:v for k,v in en.items() if k not in out and k not in dep and v not in memory}
    folder=BASE.parents[1]/'chapters-i18n'
    folder.mkdir(exist_ok=True)
    write(folder/(lang+'.missing.json'),todo)
    if todo:
        print(lang,len(todo),'missing, see',folder/(lang+'.missing.json'))
        return 2
    assemble(lang,folder)
    if not (folder/'en.json').exists():
        write(folder/'en.json',en)
    code=subprocess.call([sys.executable,str(HERE/'audit_release.py'),str(folder),'--langs',lang,
                          '--report',str(folder/(lang+'.audit.jsonl')),'--samples','1'])
    with (folder/(lang+'.cards.jsonl')).open('w') as stream:
        subprocess.run([sys.executable,str(HERE/'card_review.py'),str(folder),'--lang',lang],stdout=stream,check=True)
    if (folder/(lang+'.cards.jsonl')).stat().st_size:
        print('Card collisions, see',folder/(lang+'.cards.jsonl'))
        return 1
    return code

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lang',choices=LANGS)
    sys.exit(review(parser.parse_args().lang))
