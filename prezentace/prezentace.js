// Prehravac prezentace: jeden krok = jedna veta komentare (audio/<id>_<k>.mp3)
const stage = document.getElementById('stage');
const slides = Array.from(stage.querySelectorAll('.slide'));
const SC = window.SCENAR;
const titulek = document.getElementById('titulek');
const vyber = document.getElementById('kapitola');
const tlHraj = document.getElementById('hraj');
const audio = new Audio();

// Obsah mist: data-soubory="jmeno|stav|poznamka; ..." (stav: novy, zmena, chybi, ign, prazdne)
document.querySelectorAll('.misto[data-soubory]').forEach(misto => {
  misto.dataset.soubory.split(';').map(t => t.trim()).filter(Boolean).forEach(zapis => {
    const [jmeno, stav, poznamka] = zapis.split('|').map(t => t.trim());
    const chip = document.createElement('div');
    chip.className = 'chip ' + (stav || '');
    chip.append(Object.assign(document.createElement('span'), { textContent: jmeno }));
    if (poznamka) chip.append(Object.assign(document.createElement('em'), { textContent: poznamka }));
    misto.appendChild(chip);
  });
});

let s = 0;
let k = 0;
let token = 0;
let hraje = false;

function prizpusob() {
  const m = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
  stage.style.transform = 'scale(' + m + ')';
  stage.style.left = (window.innerWidth - 1920 * m) / 2 + 'px';
  stage.style.top = (window.innerHeight - 1080 * m) / 2 + 'px';
}

// trida animace -> vtipny efekt (audio/efekty, vyrabi efekty.py); data-zvuk ma prednost
const EFEKTY = [['bouchni', 'bum'], ['lisuj', 'krach'], ['tres', 'bzuk'], ['trese', 'bzuk'], ['blesk', 'bzuk'],
  ['pad', 'pad'], ['skok', 'vzum'], ['let', 'vzum'], ['jed', 'vzum'], ['teleport', 'vzum'], ['zvoni', 'cink'],
  ['vyskoc', 'boing'], ['hlaska', 'cink'], ['preklad', 'cvak'], ['term', 'cvak']];
let posledniEfekt = 0;

function efekt(nove) {
  for (const e of nove) {
    const jmeno = e.dataset.zvuk || (EFEKTY.find(([t]) => e.classList.contains(t)) || [])[1];
    // jeden efekt na krok, at to neni kakofonie
    if (!jmeno || Date.now() - posledniEfekt < 300) continue;
    posledniEfekt = Date.now();
    const a = new Audio('audio/efekty/' + jmeno + '.mp3');
    a.volume = 0.35;
    a.play().catch(() => {});
    return;
  }
}

function vykresli() {
  const el = slides[s];
  slides.forEach((e, i) => e.classList.toggle('akt', i === s));
  const nove = [...el.querySelectorAll('[data-k]')].filter(e => Number(e.dataset.k) === k && !e.classList.contains('on'));
  el.querySelectorAll('[data-k]').forEach(e => e.classList.toggle('on', Number(e.dataset.k) <= k));
  // uvodni snimek kapitoly = fanfara
  efekt(el.classList.contains('uvod') && k === 0 ? [{ dataset: { zvuk: 'tada' }, classList: { contains: () => false } }] : nove);
  titulek.textContent = SC[s].vety[k] || '';
  vyber.value = s;
}

function jdi(ns, nk) {
  if (ns !== s) {
    // novy snimek: smazat stav, aby se animace prehraly znovu
    const el = slides[ns];
    el.querySelectorAll('.on').forEach(e => e.classList.remove('on'));
    void el.offsetWidth;
  }
  s = ns;
  k = nk;
  vykresli();
}

function posun(smer) {
  if (smer > 0) {
    if (k < SC[s].vety.length - 1) { jdi(s, k + 1); return true; }
    if (s < slides.length - 1) { jdi(s + 1, 0); return true; }
    return false;
  }
  if (k > 0) { jdi(s, k - 1); return true; }
  if (s > 0) { jdi(s - 1, SC[s - 1].vety.length - 1); return true; }
  return false;
}

const pauza = ms => new Promise(r => setTimeout(r, ms));
// bez zvuku necha vetu na obrazovce podle jeji delky
const dobaCteni = () => 1500 + 60 * (SC[s].vety[k] || '').length;

function hrajVetu() {
  return new Promise(res => {
    const nahradni = () => setTimeout(res, dobaCteni());
    audio.src = 'audio/' + SC[s].id + '_' + k + '.mp3';
    audio.onended = () => res();
    audio.onerror = nahradni;
    audio.play().catch(e => { if (e.name !== 'NotSupportedError') nahradni(); });
  });
}

function zastav() {
  token++;
  audio.pause();
  hraje = false;
  tlHraj.textContent = '▶ Přehrát';
}

let stalNa = -1;
async function prehraj() {
  if (stalNa === s && k === SC[s].vety.length - 1) { stalNa = -1; posun(1); }
  const my = ++token;
  hraje = true;
  tlHraj.textContent = '⏸ Pauza';
  while (my === token) {
    await hrajVetu();
    if (my !== token) return;
    if (slides[s].classList.contains('zastav') && k === SC[s].vety.length - 1) { stalNa = s; zastav(); return; }
    await pauza(1000);
    if (my !== token) return;
    const konecSnimku = k === SC[s].vety.length - 1;
    if (!posun(1)) break;
    if (konecSnimku) await pauza(1800);
  }
  if (my === token) zastav();
}

SC.forEach((sl, i) => vyber.add(new Option((i + 1) + '. ' + sl.titul, i)));
vyber.onchange = () => { zastav(); jdi(Number(vyber.value), 0); vyber.blur(); };

document.getElementById('dal').onclick = () => { zastav(); posun(1); };
document.getElementById('zpet').onclick = () => { zastav(); posun(-1); };
tlHraj.onclick = () => (hraje ? zastav() : prehraj());
const zavriStart = () => { document.getElementById('start').style.display = 'none'; };
// znelka pohadky pred prvni vetou; kdyz chybi nebo nehraje, jen se pokracuje
function znelka() {
  return new Promise(res => {
    const z = new Audio('audio/znelka.mp3');
    z.volume = 0.6;
    z.onended = res;
    z.onerror = res;
    z.play().catch(res);
  });
}
document.getElementById('spust').onclick = async () => { zavriStart(); await znelka(); prehraj(); };
document.getElementById('znovu').onclick = () => { zastav(); jdi(0, 0); prehraj(); };
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight') { e.preventDefault(); zastav(); posun(1); }
  else if (e.key === 'ArrowLeft') { e.preventDefault(); zastav(); posun(-1); }
  else if (e.key === ' ') { e.preventDefault(); hraje ? zastav() : prehraj(); }
});
window.addEventListener('resize', prizpusob);

prizpusob();
vykresli();
// index.html#id-snimku otevre rovnou dany snimek se vsemi kroky
const zAdresy = SC.findIndex(sl => '#' + sl.id === location.hash);
if (zAdresy >= 0) { zavriStart(); jdi(zAdresy, SC[zAdresy].vety.length - 1); }
