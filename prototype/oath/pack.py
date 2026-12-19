"""Bundle the isolated playtest. No change to production manifests."""
from pathlib import Path
import base64,json
p=Path(__file__).resolve().parent
root=p.parents[1]
def asset(pattern):
    return 'data:image/png;base64,'+base64.b64encode(next((root/'generated_images').glob(pattern)).read_bytes()).decode()
data={'back':asset('exec-b16abb31-*.png'),'faces':asset('exec-e7717181-*.png')}
html=(p/'index.html').read_text().replace('/*ASSETS*/',json.dumps(data)).replace('/*GAME*/','\n'.join((p/name).read_text() for name in ['../shared/feedback.js','story.js','../shared/drawing.js','stage.js','../shared/player.js']))
out=root/'dist'/'theatre'/'Tarpeia.html'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(html)

(out.parent/'Tarpeia-II.html').write_text(html.replace("start(location.hash==='#second'?1:0)","start(1)"))
