// Monta reels "com slides embutidos": avatar (MP4 do HeyGen) + camada de telas animadas (montagem.html).
// Uso: [PUNCH=<t>] node render-montagem.cjs <pasta> <avatar.mp4> [segE_ini segE_fim]
//   <pasta>/montagem.html: camada 1080x1920 transparente com setT(t), TOTAL e body[data-ready=1]
//   segE (opcional): intervalo em que o avatar sobe pro painel de baixo (formato b, tela em cima 55%)
// Saída: <pasta>/reel.mp4 (áudio do avatar).
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execSync } = require('child_process');
(async () => {
  const dir = path.resolve(process.argv[2]); const av = path.resolve(process.argv[3]);
  const [e0, e1] = [process.argv[4], process.argv[5]];
  const fps = 25; const fr = path.join(dir, 'frames'); fs.rmSync(fr, { recursive: true, force: true }); fs.mkdirSync(fr);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + dir + '/montagem.html', { waitUntil: 'networkidle' }); await p.waitForFunction(() => document.body.dataset.ready === '1');
  const total = await p.evaluate(() => TOTAL); const n = Math.round(total * fps);
  for (let f = 0; f < n; f++) { await p.evaluate(t => setT(t), f / fps); await p.screenshot({ path: path.join(fr, String(f).padStart(4, '0') + '.png'), omitBackground: true }); }
  await b.close();
  // avatar no painel de baixo (formato b): recorte do rosto 1080x864 a partir de y=520, colado em y=1056
  const seg = e0 ? `[0:v]split[a][b];[b]crop=1080:864:0:520[sh];[a][sh]overlay=0:1056:enable='between(t,${e0},${e1})'[base];` : `[0:v]null[base];`;
  // PUNCH=<t> (opcional): a partir de t o avatar corta pra um enquadramento 15% mais fechado no rosto, com tremor RGB de 4 quadros
  //   (use junto com um flash na camada HTML com pico no mesmo t, que esconde o corte)
  const P = process.env.PUNCH;
  const punch = P ? `[base]split[p1][p2];[p2]scale=1242:2208,crop=1080:1920:81:190[pz];[p1][pz]overlay=0:0:enable='gte(t,${P})',rgbashift=rh=-14:bh=14:enable='between(t,${P},${(+P + 0.16).toFixed(2)})'[base2];` : `[base]null[base2];`;
  execSync(`ffmpeg -v error -y -i "${av}" -framerate ${fps} -i "${fr}/%04d.png" -filter_complex "${seg}${punch}[base2][1:v]overlay=0:0:shortest=1,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 21 -c:a aac -b:a 128k -movflags +faststart "${dir}/reel.mp4"`);
  fs.rmSync(fr, { recursive: true, force: true }); console.log('ok', n, 'frames');
})();
