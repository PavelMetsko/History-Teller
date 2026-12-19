"""Publish only the isolated Rome review channel. Never touch the live manifest."""
import argparse, hashlib, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import upload_r2
from check_delivery import verify

PREFIX = 'preview/rome-redesign/'
BUCKET = 'history-teller-content'
CHAPTER = 'rome_redesign'

def subset(m):
    m['chapters'] = [c for c in m['chapters'] if c['id']==CHAPTER]
    levels = m['chapters'][0]['levels']
    if levels != [f'rr_{i}' for i in range(1,241)]:
        raise ValueError('Incomplete chapter')
    for key in ('chapterFiles','chapterIndex','chapterCovers'):
        m[key] = {CHAPTER:m[key][CHAPTER]}
    m['levelFiles'] = {k:m['levelFiles'][k] for k in levels}
    paths = set(m['core'] + m['chapterFiles'][CHAPTER] + m['chapterIndex'][CHAPTER] + m['chapterCovers'][CHAPTER])
    paths.add('content/index/rome_redesign.json')
    for files in m['levelFiles'].values():
        paths.update(files)
    m['files'] = {k:m['files'][k] for k in sorted(paths)}
    return m

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dir',type=Path,default=Path('dist/rr-preview'))
    parser.add_argument('--objects',action='store_true')
    parser.add_argument('--publish',action='store_true')
    args=parser.parse_args()
    folder=args.dir
    verify(folder)
    m=subset(json.loads((folder/'manifest.json').read_text()))
    payload=json.dumps(m,ensure_ascii=False,separators=(',',':')).encode()
    objects={v['h']:(k,v['s']) for k,v in m['files'].items()}
    print(len(objects),'objects',sum(s for _,s in objects.values()),'bytes')
    if not (args.objects or args.publish):return
    s3=upload_r2.client(upload_r2.load_env())
    have={}
    for page in s3.get_paginator('list_objects_v2').paginate(Bucket=BUCKET,Prefix=PREFIX+'f/'):
        have.update({o['Key']:o['Size'] for o in page.get('Contents',[])})
    def put(h):
        path,size=objects[h]
        data=(folder/'f'/h).read_bytes()
        if len(data)!=size or hashlib.sha256(data).hexdigest()!=h:raise ValueError(path)
        key=PREFIX+'f/'+h
        if have.get(key)==size:return
        s3.put_object(Bucket=BUCKET,Key=key,Body=data,
            ContentType='video/mp4' if path.endswith('.mp4') else upload_r2.content_type(path),
            CacheControl='public, max-age=31536000, immutable')
    with ThreadPoolExecutor(max_workers=10) as pool:
        for i,_ in enumerate(pool.map(put,objects),1):
            if i%100==0:print(i,flush=True)
    if args.publish:
        s3.put_object(Bucket=BUCKET,Key=PREFIX+'manifest.json',Body=payload,ContentType='application/json',CacheControl='no-cache')
        print(PREFIX+'manifest.json',hashlib.sha256(payload).hexdigest())

if __name__=='__main__':main()
