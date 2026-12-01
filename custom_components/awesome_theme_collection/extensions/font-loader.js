// Shared global font registration; no dashboard dependency.
if (!window.awesomeFontsRefresh) {
  const registered = new Map();
  let pending, again = false;
  async function sync() {
    const response = await fetch('/local/fonts/loader/fonts.json', {cache:'no-store'});
    if (!response.ok) throw new Error('Font library unavailable');
    const entries = await response.json();
    if (!Array.isArray(entries)) throw new Error('Invalid font library');
    const next = new Map();
    for (const entry of entries) {
      if (!/^[A-Za-z0-9-]+\.(woff2?|ttf|otf)$/.test(entry.file)) continue;
      const key = JSON.stringify([entry.family,entry.weight,entry.style,entry.file,entry.sha256]);
      try {
        const face = registered.get(key) || new FontFace(entry.family, `url(/local/fonts/${entry.file}?v=${encodeURIComponent(entry.sha256 || entry.file)})`, {weight:entry.weight,style:entry.style});
        next.set(key,face);
      } catch (error) { console.warn('Awesome Fonts:', error); }
    }
    let changed = false;
    for (const [key,face] of registered) if (!next.has(key)) {document.fonts.delete(face);registered.delete(key);changed=true;}
    for (const [key,face] of next) if (!registered.has(key)) {document.fonts.add(face);registered.set(key,face);changed=true;}
    if (changed) window.dispatchEvent(new Event('awesome-fonts-ready'));
  }
  window.awesomeFontsRefresh = () => {
    if (pending) {again=true;return pending;}
    pending = (async()=>{do {again=false;try {await sync();} catch(error){console.warn('Awesome Fonts:',error);}} while(again);})().finally(()=>{pending=null;});
    return pending;
  };
  window.awesomeFontsReady = window.awesomeFontsRefresh();
  let subscribed, subscribing=false;
  async function subscribe() {
    const connection=document.querySelector('home-assistant')?.hass?.connection;
    if (!connection || subscribed===connection || subscribing) return;
    subscribing=true;
    try {await connection.subscribeEvents(()=>window.awesomeFontsRefresh(),'awesome_fonts_changed');subscribed=connection;} catch(error) {console.warn('Awesome Fonts event:',error);} finally {subscribing=false;}
  }
  // Polling also covers clients without event subscription permission.
  setInterval(()=>{if (!document.hidden) {window.awesomeFontsRefresh();subscribe();}},5000);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden){window.awesomeFontsRefresh();subscribe();}});
  subscribe();
}
