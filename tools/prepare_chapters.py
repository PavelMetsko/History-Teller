#!/usr/bin/env python3
"""Build a verified nine-chapter package locally. No network or edits to Content."""
import argparse
from pathlib import Path
import subprocess
import sys
import shutil
import tempfile
import publish_content as pack
import stage_chapters
import check_staged_bundle

TOOLS=Path(__file__).resolve().parent
sys.path.insert(0,str(TOOLS/'i18n'))
import offline
import card_review


def freeze(bundle):
    """Keep immutable standalone files on APFS without duplicating media blocks."""
    import ctypes
    import os
    clone = ctypes.CDLL(None, use_errno=True).clonefile
    clone.argtypes = [ctypes.c_char_p,ctypes.c_char_p,ctypes.c_int]
    clone.restype = ctypes.c_int
    for target in (bundle/'f').iterdir():
        if target.is_symlink():
            temp = target.with_suffix('.copy')
            if clone(os.fsencode(target.resolve(strict=True)),os.fsencode(temp),0):
                number=ctypes.get_errno()
                raise OSError(number,os.strerror(number),str(target))
            temp.replace(target)


def prepare(out, version, source, copy):
    if out.exists() or out.is_symlink() or version < 1:
        raise ValueError('Specify a fresh output directory and a positive version')
    if not source.exists():
        stage_chapters.stage(source)
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent,prefix='.preparing-') as tmp:
        tmp=Path(tmp)
        local=tmp/'catalog'
        local.mkdir()
        for item in source.iterdir():
            if item.name!='i18n':
                (local/item.name).symlink_to(item.resolve(strict=True),target_is_directory=item.is_dir())
        languages=local/'i18n'
        languages.mkdir()
        offline.BASE=source/'i18n'
        for lang in ('en','ru'):
            shutil.copyfile(offline.BASE/(lang+'.json'),languages/(lang+'.json'))
        for lang in offline.LANGS:
            offline.assemble(lang,languages)
        subprocess.run([sys.executable,str(TOOLS/'i18n/audit_release.py'),str(languages),
                        '--report',str(out.with_suffix('.audit.jsonl'))],check=True)
        en=offline.read(languages/'en.json')
        levels=[offline.read(path) for path in local.glob('*/levels/*.json')]
        for lang in offline.LANGS:
            collisions=list(card_review.review(levels,en,offline.read(languages/(lang+'.json'))))
            if collisions:
                raise ValueError(f'{lang}: {len(collisions)} card collisions, e.g. {collisions[0]}')
        pack.CONTENT=local
        bundle=tmp/'bundle'
        clone = copy and sys.platform == 'darwin'
        m=pack.build(bundle,version,link_objects=clone or not copy,minimum='5.0.0')
        if clone:
            freeze(bundle)
        # Linked objects refer to existing project files, except translated catalogs.
        # Freeze the latter before removing the transient staging directory.
        if not copy:
            for path in languages.glob('*.json'):
                h=m['files']['content/i18n/'+path.name]['h']
                obj=bundle/'f'/h
                if obj.is_symlink():
                    obj.unlink()
                    shutil.copyfile(path,obj)
        check_staged_bundle.check(bundle,check_staged_bundle.LANGS,2087)
        pack.report(m,bundle)
        bundle.rename(out)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--source',type=Path,default=stage_chapters.OUT)
    p.add_argument('--version',type=int,required=True)
    p.add_argument('--copy',action='store_true',help='Make a portable copy of every object')
    args=p.parse_args()
    prepare(args.out.absolute(),args.version,args.source.absolute(),args.copy)
