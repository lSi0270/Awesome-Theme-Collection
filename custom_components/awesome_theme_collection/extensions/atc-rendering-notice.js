// ATC rendering-mode notice. Independent of the rendering patch.
const loadedMode = new URL(import.meta.url).searchParams.get('mode');
const marker = Symbol.for('atc.rendering.notice');
if (window === window.top && !window[marker] && ['patch', 'uix'].includes(loadedMode)) {
  window[marker] = true;
  start().catch(() => {});
}
async function start() {
  await customElements.whenDefined('home-assistant');
  const connection = (await window.hassConnection)?.conn;
  if (!connection) return;
  let shownMismatch = null;
  let generation = 0;
  const check = async () => {
    const run = ++generation;
    // Bounded startup retry: the integration may load after websocket authentication.
    for (let attempt = 0; attempt < 15; attempt++) {
      if (run !== generation) return;
      try {
        const {mode, patch_digest} = await connection.sendMessagePromise({type: 'awesome_theme_collection/rendering_mode'});
        if (run !== generation) return;
        if (!['patch', 'uix'].includes(mode)) throw new Error('Rendering mode not ready');
        const modeChanged = mode !== loadedMode;
        const loadedDigest = globalThis[Symbol.for('atc.frontend.digest')];
        if (!modeChanged && mode === 'patch' && !patch_digest) throw new Error('Patch not ready');
        // Allow the patch module to finish loading before treating a missing marker as stale.
        if (!modeChanged && mode === 'patch' && !loadedDigest && attempt < 14) throw new Error('Patch marker not ready');
        const patchChanged = mode === 'patch' && loadedDigest !== patch_digest;
        if (!modeChanged && !patchChanged) { shownMismatch = null; return; }
        const mismatch = JSON.stringify([mode, patch_digest]);
        if (mismatch === shownMismatch) return;
        const root = document.querySelector('home-assistant');
        if (root) {
          await root.updateComplete;
          if (run !== generation) return;
          if (root.shadowRoot?.querySelector('notification-manager')) {
            const de = (root.hass?.language || navigator.language || '').toLowerCase().startsWith('de');
            root.dispatchEvent(new CustomEvent('hass-notification', {detail: {
              id: 'atc-rendering-reload',
              message: modeChanged
                ? (de ? 'Awesome Theme Collection: Der Rendering-Modus wurde geändert. Bitte lade die Benutzeroberfläche neu.' : 'Awesome Theme Collection: The rendering mode has changed. Please reload the frontend.')
                : (de ? 'Awesome Theme Collection: Der Frontend-Patch wurde aktualisiert. Bitte lade die Benutzeroberfläche neu.' : 'Awesome Theme Collection: The frontend patch has been updated. Please reload the frontend.'),
              action: {text: de ? 'Neu laden' : 'Reload', action: () => location.reload(), primary: true},
              duration: -1,
            }}));
            shownMismatch = mismatch;
            return;
          }
        }
      } catch (_) { /* Optional notice must never interfere with HA. */ }
      if (attempt < 14) await new Promise(resolve => setTimeout(resolve, 2000));
    }
  };
  connection.addEventListener('ready', check);
  connection.addEventListener('disconnected', () => { generation++; shownMismatch = null; });
  await check();
}
