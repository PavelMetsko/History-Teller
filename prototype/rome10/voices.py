from pathlib import Path
import sys, urllib.error
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'tools'))
import gen_audio_11labs as api
out=Path(__file__).parent/'voices'
out.mkdir(exist_ok=True)
key=api._key()
for name,desc in dict(laugh='two short smug youthful male chuckles',anger='a sharp angry male exertion grunt',sad='a shocked adult woman gasping then softly sobbing',wow='an amazed male gasp',sigh='a gentle relieved sigh').items():
    dest=out/(name+'.mp3')
    if dest.exists():continue
    try:
        data=api._post('sound-generation?output_format=mp3_44100_128',dict(text='Single dry cartoon game vocal reaction, '+desc+', nonverbal only, no words, no music, no ambience',duration_seconds=1.3,prompt_influence=.5),key,25)
    except urllib.error.URLError as ex:
        sys.exit('ElevenLabs: '+str(ex))
    if len(data)<1000:sys.exit('Empty response')
    dest.write_bytes(data)
