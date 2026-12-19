"""Create the Byzantium-only review package locally. No network or production writes."""
from stories import T,ROOT,write,C
from build import chapter
import sys
sys.path.insert(0,str(T.parent))
import publish_content as pack
pack.CONTENT=C

if __name__=='__main__':
    out=ROOT/'dist/byzantium-preview'
    manifest=pack.build(out,int(sys.argv[1]) if len(sys.argv)>1 else 1,preview_chapter=chapter)
    pack.report(manifest,out)
