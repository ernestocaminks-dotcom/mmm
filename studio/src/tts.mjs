// Voice: one wav per speech line. usage: node src/tts.mjs story.json outdir
import {KokoroTTS} from 'kokoro-js'; import fs from 'fs';
const [,,st,out]=process.argv; const s=JSON.parse(fs.readFileSync(st)); fs.mkdirSync(out,{recursive:true});
const t=await KokoroTTS.from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX',{dtype:'q8',device:'cpu'});
let i=0; for(const l of s.speech){const a=await t.generate(l.text,{voice:l.voice,speed:l.speed||1.2});await a.save(`${out}/v${i++}.wav`)}
i=0; for(const v of ['am_puck','bm_george','am_michael','am_fenrir']){const a=await t.generate('Ha ha ha ha ha! Ha ha ha!',{voice:v,speed:1.25});await a.save(`${out}/ha${i++}.wav`)}
