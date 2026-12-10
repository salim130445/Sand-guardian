// Builds the test copy of the game that Cloudflare serves next to the API.
// The game files in the repo root are only read, never changed: the server link is added to the copy.
import { cpSync, mkdirSync, readFileSync, writeFileSync, rmSync, readdirSync, existsSync } from 'node:fs';
const root = new URL('../', import.meta.url).pathname, out = new URL('./public/', import.meta.url).pathname;
rmSync(out, { recursive: true, force: true }); mkdirSync(out, { recursive: true });
for (const d of ['img', 'audio', 'i18n']) if (existsSync(root + d)) cpSync(root + d, out + d, { recursive: true });
for (const f of readdirSync(root)) if (/\.(webp|png|jpg|ico)$/i.test(f)) cpSync(root + f, out + f);
// server/game holds the test version of the game (newer than the public one in the repo root).
const game = new URL('./game/', import.meta.url).pathname, hasGame = existsSync(game + 'index.html');
if (hasGame && existsSync(game + 'img')) cpSync(game + 'img', out + 'img', { recursive: true });
let html = readFileSync((hasGame ? game : root) + 'index.html', 'utf8');
const anchor = '(function(){\nconst $=id=>document.getElementById(id);';
if (!html.includes(anchor)) throw new Error('build: game script anchor not found, index.html changed');
html = html.replace(anchor, anchor + "window.__sgNet={name:()=>{try{return (P.pf&&P.pf.n)||''}catch(e){return ''}},restore:(n,img)=>{try{if(n)P.pf.n=n;if(img)P.pf.img=img;saveP();coinsUI();return true}catch(e){return false}},rank:()=>{try{const d=rpD();return {s:d.sk,p:d.tp|0,l:cbLook,st:{r:P.st.runs|0,w:P.st.wins|0,k:P.st.kills|0,lv:d.n|0}}}catch(e){return null}}};");
// Runs before the game reads its save: a player arriving from the old link with "#mv=..." brings their progress along.
const mover = `<script>(function(){try{var h=location.hash;if(h.indexOf('#mv=')!==0)return;history.replaceState(null,'',location.pathname);var b=h.slice(4).replace(/-/g,'+').replace(/_/g,'/');while(b.length%4)b+='=';var o=JSON.parse(decodeURIComponent(escape(atob(b))));if(!o||typeof o!=='object'||typeof o['sg-prog']!=='string')return;JSON.parse(o['sg-prog']);var has=localStorage.getItem('sg-prog');if(!confirm(has?'تبي تنقل تقدمك من الرابط القديم؟ بيستبدل التقدم الموجود على هذا الرابط.':'تبي تنقل تقدمك من الرابط القديم وتكمل من مكانك؟'))return;for(var k in o)if(/^sg-[a-z0-9-]+$/.test(k)&&k!=='sg-net'&&k!=='sg-code-ok'&&typeof o[k]==='string'&&o[k].length<400000)localStorage.setItem(k,o[k])}catch(e){}})();</script>`;
if (!html.includes('<head>')) throw new Error('build: <head> not found');
html = html.replace('<head>', '<head>' + mover);
if (!html.includes('</body>')) throw new Error('build: </body> not found');
html = html.replace('</body>', '<script src="net.js"></script></body>');
writeFileSync(out + 'index.html', html);
cpSync(new URL('./net.js', import.meta.url).pathname, out + 'net.js');
console.log('build: test game copied to public/');
