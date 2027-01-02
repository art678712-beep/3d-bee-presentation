// node act.js desk|phone|calm : нажать всё и проверить результат
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = '/home/user/3d-bee-presentation/odezhda/site', M = process.argv[2];
const MT = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.glb': 'model/gltf-binary', '.webp': 'image/webp', '.woff2': 'font/woff2', '.mp4': 'video/mp4', '.jpg': 'image/jpeg' };
const s = http.createServer((q, r) => { const u = q.url.split('?')[0], f = path.join(ROOT, u === '/' ? 'index.html' : u); if (!fs.existsSync(f)) { console.log('404', u); r.writeHead(404); return r.end(); } const d = fs.readFileSync(f), g = /bytes=(\d+)-(\d*)/.exec(q.headers.range || ''); const h = { 'content-type': MT[path.extname(f)] || '', 'accept-ranges': 'bytes' }; if (g) { const a = +g[1], b = g[2] ? +g[2] : d.length - 1; r.writeHead(206, { ...h, 'content-range': `bytes ${a}-${b}/${d.length}` }); return r.end(d.subarray(a, b + 1)); } r.writeHead(200, h); r.end(d); }).listen(0);
let ok = 0, bad = 0; const T = (n, v, x = '') => { v ? ok++ : (bad++, console.log('ПЛОХО', n, x)); };
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
  const ph = M === 'phone'; const c = await b.newContext({ viewport: ph ? { width: 390, height: 844 } : { width: 1366, height: 768 }, hasTouch: ph, isMobile: ph, reducedMotion: M === 'calm' ? 'reduce' : 'no-preference' });
  const p = await c.newPage(); p.setDefaultTimeout(8000);
  p.on('pageerror', e => T('ошибка страницы', 0, e.message)); p.on('console', m => m.type() === 'error' && !/ERR_|Failed to load/.test(m.text()) && T('консоль', 0, m.text().slice(0, 200)));
  const url = 'http://localhost:' + s.address().port + '/?no3d'; await p.goto(url); await p.waitForTimeout(900);
  const cur = () => p.evaluate('deck.cur'), go = async id => { await p.evaluate(id => deck.go(deck.STEPS.findIndex(s => s.id === id), 1), id); await p.waitForTimeout(700); };
  const N = await p.evaluate('deck.STEPS.length');
  await p.click('[data-go]'); await p.waitForTimeout(600); T('кнопка обложки', await cur() === 1); T('звук включился', await p.textContent('#snd') === 'Без звука');
  await p.click('#snd'); T('звук выключен', await p.textContent('#snd') === 'Включить звук');
  await p.click('[data-pick=linen]'); await p.waitForTimeout(1300); T('выбор ткани ведёт дальше', await cur() === 2);
  if (!ph) {
    for (const k of ['ArrowDown', 'ArrowRight', 'PageDown', ' ']) { const a = await cur(); await p.keyboard.press(k); await p.waitForTimeout(420); T('клавиша ' + k, await cur() === a + 1); }
    for (const k of ['ArrowUp', 'ArrowLeft', 'PageUp']) { const a = await cur(); await p.keyboard.press(k); await p.waitForTimeout(420); T('клавиша ' + k, await cur() === a - 1); }
    await p.mouse.move(400, 400); await p.waitForTimeout(900); let a = await cur(); for (let i = 0; i < 12; i++) await p.mouse.wheel(0, 60); await p.waitForTimeout(950); T('колесо = один шаг', await cur() === a + 1, a + '→' + await cur());
    a = await cur(); await p.mouse.wheel(0, -120); await p.waitForTimeout(500); T('колесо назад', await cur() === a - 1);
    for (let i = 0; i < 12; i++) await p.keyboard.press('ArrowDown'); await p.waitForTimeout(900); T('быстрые повторы: один экран', await p.evaluate("document.querySelectorAll('.s').length") === 1);
  } else {
    const cdp = await c.newCDPSession(p); const sw = async (x0, y0, x1, y1) => { const t = (type, x, y) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x, y }] }); await t('touchStart', x0, y0); for (let i = 1; i <= 8; i++) { await t('touchMove', x0 + (x1 - x0) * i / 8, y0 + (y1 - y0) * i / 8); await p.waitForTimeout(14); } await t('touchEnd'); await p.waitForTimeout(700); };
    await go('cotton'); let a = await cur(); await sw(200, 600, 200, 300); T('палец вверх = дальше', await cur() === a + 1); await sw(200, 560, 60, 556); const sl = await p.evaluate("document.querySelector('.strip').scrollLeft"); T('фото листаются пальцем', sl > 60, sl); T('и экран на месте', await cur() === a + 1);
    await sw(200, 560, 200, 250); T('вверх по фото = дальше', await cur() === a + 2, await cur()); await sw(200, 250, 200, 560); T('палец вниз = назад', await cur() === a + 1);
    await go('start'); await sw(200, 300, 200, 500); T('на первом назад некуда', await cur() === 0);
    await go('mify'); await sw(200, 400, 360, 405); T('карточка смахнулась', await p.evaluate("document.querySelectorAll('.mc.done').length") === 1);
    await go('istochniki'); await sw(200, 600, 200, 300); T('источники крутятся', await p.evaluate("document.querySelector('.sc').scrollTop") > 50);
  }
  await p.click('#menuB'); await p.waitForTimeout(600); T('меню открыто', await p.isVisible('#menu')); T('глав 10', await p.evaluate("document.querySelectorAll('#menu [data-c]').length") === 10); await p.click('#menu [data-c="5"]'); await p.waitForTimeout(700); T('прыжок в главу', await p.evaluate('deck.STEPS[deck.cur].id') === 'viscose'); T('меню закрыто', !(await p.isVisible('#menu')));
  await go('cotton'); await p.click('.src'); await p.waitForTimeout(600); T('источник открыт', await p.isVisible('#sheet')); await p.click('#sheet [data-x]'); await p.waitForTimeout(500); T('источник закрыт', !(await p.isVisible('#sheet')));
  for (const k of ['cotton', 'linen', 'wool', 'silk', 'viscose', 'polyester']) {
    await go(k + '-volokno'); await p.evaluate("document.querySelectorAll('.pt')[1].click()"); T('точка ' + k, (await p.textContent('.say p')).length > 5);
    await go(k + '-i-ty'); const R = await p.$$('.row'); let prev = ''; for (const r of R) { await r.click(); const t = await p.textContent('.why'); T('строка ' + k, t.length > 3 && t !== prev, t); prev = t; }
  }
  await go('kaplya'); for (const q of await p.$$('.sq')) await q.click(); await p.waitForTimeout(300); T('все капли', (await p.$$eval('.sq small', e => e.every(x => x.textContent.trim().length > 3))));
  await go('pogoda'); for (const [v, w] of [['-15', 'Шерсть'], ['20', 'Полиэстер'], ['35', 'Лён']]) { await p.click(`[data-v="${v}"]`); await p.waitForTimeout(1700); const f = await p.$$eval('.rk', e => e.sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top)[0].querySelector('h3').textContent); T('погода ' + v, f === w, f); }
  await p.fill('.clim input', '-10'); await p.waitForTimeout(200); T('ползунок погоды', (await p.textContent('.deg')).includes('10'));
  await go('trenirovka'); await p.click('.run');
  await go('mify'); for (let i = 0; i < 5; i++) { await p.click('.mb [data-a="0"]'); await p.waitForTimeout(450); await p.click('.mb [data-a="0"]'); await p.waitForTimeout(500); } T('мифы по кругу', await p.textContent('.mb [data-a="0"]') === 'Миф', await p.textContent('.mb [data-a="0"]'));
  await go('birka'); const seen = new Set(); for (let i = 0; i < 5; i++) { await p.click(`.mixes [data-i="${i}"]`); for (const v of ['60', '80', '97']) { await p.fill('.lab input', v); seen.add(await p.textContent('.lab dl')); } } T('бирка отвечает по-разному', seen.size >= 11, seen.size);
  await go('vybor'); T('вернул выбор', (await p.textContent('.ret h2')).includes('лён'), await p.textContent('.ret')); await p.click('[data-jump]'); await p.waitForTimeout(600); T('в главу', await p.evaluate('deck.STEPS[deck.cur].id') === 'linen');
  await go('video'); await p.click('.v[data-i="0"] .pl'); await p.waitForTimeout(1800); T('ролик 1 играет', await p.evaluate("(()=>{const v=document.querySelector('video');return !!v&&(v.currentTime>.2||v.readyState>0||v.error?.code===4)})()"), await p.evaluate("(()=>{const v=document.querySelector('video');return v&&[v.currentTime,v.readyState,v.error&&v.error.message]})()"));
  await p.evaluate("document.querySelector('.v[data-i=\"2\"] .pl').click()"); await p.waitForTimeout(400); T('второй включил, первый замолчал', await p.evaluate("!document.querySelector('video')&&document.querySelectorAll('iframe').length===1"));
  await p.evaluate("document.querySelector('.v[data-i=\"1\"] .pl').click()"); await p.waitForTimeout(300); T('один плеер', await p.evaluate("document.querySelectorAll('iframe').length===1&&document.querySelector('iframe').src.includes('facebook')"));
  await go('istochniki'); T('после ухода тихо', await p.evaluate("!document.querySelector('iframe')")); T('дальше некуда', await p.isDisabled('#next'));
  const sm = new Set(); for (let i = 0; i < N; i++) { await p.evaluate(i => deck.go(i, 1), i); await p.waitForTimeout(60); for (const x of await p.evaluate("[...document.querySelectorAll('button,a,input')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&!e.closest('.sc,.kn,.row,.v p')&&(r.height<43||r.width<30)}).map(e=>(e.className||e.tagName)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height))")) sm.add(x.replace(/\d+x/, 'x')); } if (sm.size) console.log('мелкие зоны:', [...sm].join(' | '));
  console.log(M, 'хорошо', ok, 'плохо', bad); await b.close(); s.close();
})().catch(e => { console.log('СБОЙ', M, e.message.slice(0, 500)); process.exit(1); });
