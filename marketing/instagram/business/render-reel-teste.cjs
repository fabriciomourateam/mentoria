// node render-reel-teste.cjs <pasta> [fps]: renderiza reel.html -> reel.mp4 (áudio mudo) + capa.jpg (frame do gancho)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execSync } = require('child_process');
(async () => {
  const dir = path.resolve(process.argv[2]); const fps = +(process.argv[3] || 30); const fr = path.join(dir, 'frames'); fs.rmSync(fr, { recursive: true, force: true }); fs.mkdirSync(fr);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + dir + '/reel.html', { waitUntil: 'networkidle' }); await p.waitForFunction(() => document.body.dataset.ready === '1');
  const total = await p.evaluate(() => TOTAL); const n = Math.round(total * fps);
  await p.evaluate(() => setT(+(window.COVER_T || 3.0))); await p.screenshot({ path: path.join(dir, 'capa.jpg'), type: 'jpeg', quality: 93 });
  for (let f = 0; f < n; f++) { await p.evaluate(t => setT(t), f / fps); await p.screenshot({ path: path.join(fr, String(f).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 90 }); }
  await b.close();
  execSync(`ffmpeg -v error -y -framerate ${fps} -i "${fr}/%04d.jpg" -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 -shortest -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "${dir}/reel.mp4"`);
  fs.rmSync(fr, { recursive: true, force: true }); console.log('ok', dir, n);
})();
