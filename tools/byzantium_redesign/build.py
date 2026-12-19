"""Local Byzantine chapter. The original store identifier is retained."""
import sys
from stories import *
sys.path.insert(0,str(T.parent))
import story_pack

chapter='byzantium'
prefix='bz_'
art_id='byz_'
logic_dir=ROOT/'dist/byzantium-logic'
films=set((T/'films.txt').read_text().split())
subtitle=dict(zip(languages,('От основания столицы до 1453 года', 'Từ khi lập đô đến năm 1453', 'From the founding of the capital to 1453')))

def prepare():
    story_pack.prepare(sys.modules[__name__])

def build(data,logic=False):
    story_pack.compile_chapter(sys.modules[__name__],data,logic)

if __name__=='__main__':
    build(list(stories()),'--logic' in sys.argv)
