"""Offline localization. Requires an extracted EN→target Argos model, CTranslate2 and SentencePiece."""
import argparse, json, re, time
from pathlib import Path
from derived import dependencies, render
from names import prepare, restore

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / 'dist/chapters-source/i18n'
CACHE = HERE / 'memory'
LANGS = 'de es fr it nl pl pt vi'.split()

def read(p):
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}

def write(p, data):
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n', encoding='utf-8')
    tmp.replace(p)

def plan(lang):
    en=read(BASE/'en.json')
    assert en
    dep=dependencies(en)
    existing=read(BASE/(lang+'.json'))
    patch=read(HERE/(lang+'_patch.json'))
    out={k:v for k,v in existing.items() if k in en and (lang=='vi' or not k.startswith(('act.','chapter.','map.')))}
    glossary=read(HERE/(lang+'_glossary.json'))
    for k,v in en.items():
        if k not in out and v in glossary and (k.startswith('char.') or (k.startswith('scene.') and k.count('.')==1)):
            out[k]=glossary[v]
    out.update({k:v for k,v in patch.items() if k in en})
    for k,v in en.items():
        if k not in out and k.endswith('.source'):
            out[k]=v
    pending=dict.fromkeys(v for k,v in en.items() if k not in out and k not in dep)
    return en,dep,out,pending

def translate(lang,folder):
    import ctranslate2, sentencepiece
    en,dep,out,todo=plan(lang)
    memory=CACHE/(lang+'.json')
    def split(text):
        # Splitting prevents a sentence model from silently dropping the end of a story.
        return re.split(r'(?<!\bSt\.)(?<!\bDr\.)(?<!\bMr\.)(?<!\bMs\.)(?<!\b[A-Z]\.)(?<=[.!?]) +(?=[“"A-Z0-9À-Ž])',text)
    parts={v:split(v) for v in todo}
    cache=BASE.parents[1]/'localization-work'/(lang+'.parts.json')
    old=read(cache)
    missing=list(dict.fromkeys(x for v in parts.values() for x in v if x not in old))
    missing.sort(key=len)
    print(lang,len(todo),len(missing),'pending',flush=True)
    if not missing:
        write(memory,{k:" ".join(old[x] for x in v) for k,v in parts.items()})
        return
    bpe=(folder/'bpe.model').is_file()
    if bpe:
        from bpe import BPEProcessor
        sp=BPEProcessor(folder/'bpe.model',lang)
    else:
        sp=sentencepiece.SentencePieceProcessor(model_file=str(folder/'sentencepiece.model'))
    model=ctranslate2.Translator(str(folder/'model'),compute_type='int8',intra_threads=1,inter_threads=6)
    start=time.time()
    batch=1024
    for i in range(0,len(missing),batch):
        chunk=missing[i:i+batch]
        src=sp.encode([prepare(x) for x in chunk],out_type=str)
        results=model.translate_batch(src,beam_size=1,max_batch_size=96,max_decoding_length=160,disable_unk=True,no_repeat_ngram_size=4)
        for k,r in zip(chunk,results):
            tokens=r.hypotheses[0]
            v=(sp.decode(tokens) if bpe else ''.join(tokens).replace('▁',' ')).strip()
            if v and not re.search(r'[а-яА-Я]|<unk>|>>\w+<<',v):
                if k[-1:] in ('.','?','!') and v[-1:] not in ('.','?','!','…'):
                    v+=k[-1]
                old[k]=v
        saved={k:" ".join(old[x] for x in v) for k,v in parts.items() if all(x in old for x in v)}
        write(cache,old)
        write(memory,saved)
        print(lang,len(saved),round(time.time()-start,1),flush=True)

def decode_bytes(text):
    def decode(match):
        return bytes.fromhex(''.join(re.findall(r'<0x(..)>',match[0]))).decode('utf8', errors='replace')
    return re.sub(r'(?:<0x[0-9A-Fa-f]{2}>)+',decode,text)

def assemble(lang,dest):
    en,dep,out,todo=plan(lang)
    saved=read(CACHE/(lang+'.json'))
    for k,v in en.items():
        if k not in out and k not in dep and v in saved:
            out[k]=restore(v,decode_bytes(saved[v]),lang)
    for k,keys in dep.items():
        if k not in out and all(p in out for p in keys):
            out[k]=render(k,[out[p] for p in keys],lang)
    absent=set(en)-set(out)
    if absent:raise ValueError((lang,len(absent),[(k,en[k]) for k in sorted(absent)[:4]]))
    write(dest/(lang+'.json'),out)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--lang',choices=LANGS)
    a.add_argument('--model',type=Path)
    a.add_argument('--out',type=Path)
    args=a.parse_args()
    if args.model:
        assert args.lang
        translate(args.lang,args.model)
    if args.out:
        for l in [args.lang] if args.lang else LANGS:assemble(l,args.out)
