"""Create the Vietnam-only review package locally. No network or production writes."""
from stories import T,ROOT,write
from build import chapter
import sys
sys.path.insert(0,str(T.parent))
import publish_content as pack

if __name__=='__main__':
    out=ROOT/'dist/vn-preview'
    manifest=pack.build(out,int(sys.argv[1]) if len(sys.argv)>1 else 1,preview_chapter=chapter)
    # Only the review APK with the new motion renderer uses this isolated channel.
    manifest['chapters'][0]['minAppVersion']='4.0.4'
    manifest['chapters'][0]['free']=True
    write(out/'manifest.json',manifest)
    pack.report(manifest,out)
