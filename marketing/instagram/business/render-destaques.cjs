// Renderiza destaques/index.html em PNGs 1080x1920 (um por tela, nomes de names.txt).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const dir = path.join(__dirname, 'destaques');
  const names = fs.readFileSync(path.join(dir, 'names.txt'), 'utf8').trim().split('\n');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080 * names.length, height: 1920 } });
  await p.goto('file://' + path.join(dir, 'index.html')); await p.waitForFunction(() => document.body.dataset.ready === '1', null, { timeout: 60000 });
  await p.waitForTimeout(500);
  for (let i = 0; i < names.length; i++) await p.screenshot({ path: path.join(dir, names[i] + '.png'), clip: { x: i * 1080, y: 0, width: 1080, height: 1920 } });
  await b.close(); console.log(names.length, 'pngs');
})();
