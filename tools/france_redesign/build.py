"""Local france chapter. The original store identifier is retained."""
import sys
from stories import *
sys.path.insert(0,str(T.parent))
import story_pack

chapter='revolution'
prefix='fr_'
art_id='fra_'
logic_dir=ROOT/'dist/france-logic'
films=set((T/'films.txt').read_text().split())
subtitle=dict(zip(languages,('От галлов до 1913 года', 'Từ người Gaul đến năm 1913', 'From the Gauls to 1913')))

def prepare():
    story_pack.prepare(sys.modules[__name__])

def build(data,logic=False):
    story_pack.compile_chapter(sys.modules[__name__],data,logic)

if __name__=='__main__':
    build(list(stories()),'--logic' in sys.argv)
