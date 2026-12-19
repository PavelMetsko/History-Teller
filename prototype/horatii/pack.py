"""Bundle the isolated playtest. No change to production manifests."""
from pathlib import Path
import base64,json
p=Path(__file__).resolve().parent
root=p.parents[1]
def asset(pattern):
    return 'data:image/png;base64,'+base64.b64encode(next((root/'generated_images').glob(pattern)).read_bytes()).decode()
data={'keys':asset('exec-dddfcaca-*.png'),'between':asset('exec-fdb36cb3-*.png'),'cloth':asset('exec-058ba609-*.png'),'bodies':asset('exec-1361f506-*.png'),'back':asset('exec-147fec68-*.png'),'faces':asset('exec-62f3ff0a-*.png')}
html=(p/'../oath/index.html').read_text().replace('Цена слова','Горации и Куриации').replace('</style>','#places button:nth-child(2){order:-1} #places button:nth-child(3){order:-2}</style>').replace('/*ASSETS*/',json.dumps(data)).replace('/*GAME*/','\n'.join((p/name).read_text() for name in ['../shared/feedback.js','story.js','../shared/drawing.js','stage.js','cinema.js','../shared/player.js']))
html=html.replace('</style>',(p/'guide.css').read_text()+'</style>')
tip='<div class="line" id="tip" aria-live="polite">Загрузка…</div>'
html=html.replace(tip,'').replace('<footer>',tip+'<footer>')
html=html.replace('<dialog id="card">','<dialog id="cinema"><canvas id="movie" width="1280" height="720"></canvas><button id="skip">Пропустить ›</button></dialog><dialog id="card">')
out=root/'dist'/'theatre'/'Horatii.html'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(html)

(out.parent/'Horatii-II.html').write_text(html.replace("start(location.hash==='#second'?1:0)","start(1)"))
