// Builds the test copy of the game that Cloudflare serves next to the API.
// The game files in the repo root are only read, never changed: the server link is added to the copy.
import { cpSync, mkdirSync, readFileSync, writeFileSync, rmSync, readdirSync, existsSync } from 'node:fs';
const root = new URL('../', import.meta.url).pathname, out = new URL('./public/', import.meta.url).pathname;
rmSync(out, { recursive: true, force: true }); mkdirSync(out, { recursive: true });
for (const d of ['img', 'audio', 'i18n']) if (existsSync(root + d)) cpSync(root + d, out + d, { recursive: true });
for (const f of readdirSync(root)) if (/\.(webp|png|jpg|ico)$/i.test(f)) cpSync(root + f, out + f);
let html = readFileSync(root + 'index.html', 'utf8');
const anchor = '(function(){\nconst $=id=>document.getElementById(id);';
if (!html.includes(anchor)) throw new Error('build: game script anchor not found, index.html changed');
html = html.replace(anchor, anchor + "window.__sgNet={name:()=>{try{return (P.pf&&P.pf.n)||''}catch(e){return ''}}};");
if (!html.includes('</body>')) throw new Error('build: </body> not found');
html = html.replace('</body>', '<script src="net.js"></script></body>');
writeFileSync(out + 'index.html', html);
cpSync(new URL('./net.js', import.meta.url).pathname, out + 'net.js');
console.log('build: test game copied to public/');
