"""Local usa chapter. The original store identifier is retained."""
import sys
from stories import *
sys.path.insert(0,str(T.parent))
import story_pack

chapter='usa'
prefix='us_'
art_id='usr_'
logic_dir=ROOT/'dist/usa-logic'
films=set((T/'films.txt').read_text().split())
subtitle=dict(zip(languages,('От каньона Чако до 1913 года', 'Từ hẻm Chaco đến năm 1913', 'From Chaco Canyon to 1913')))

def prepare():
    story_pack.prepare(sys.modules[__name__])

def build(data,logic=False):
    story_pack.compile_chapter(sys.modules[__name__],data,logic)

if __name__=='__main__':
    build(list(stories()),'--logic' in sys.argv)
