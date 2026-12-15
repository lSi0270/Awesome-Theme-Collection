/*!
 * Awesome Theme Collection – Frontend Rendering Patch
 * Copyright (c) 2026 lSi0270 (https://github.com/lSi0270)
 * Original implementation developed for Awesome Theme Collection v2.0.
 * Early-render theme styling using createRenderRoot and adoptedStyleSheets.
 * SPDX-License-Identifier: MIT
 * https://github.com/lSi0270/Awesome-Theme-Collection
 *
 * MIT License
 *
 * Copyright (c) 2026 lSi0270 (https://github.com/lSi0270)
 *
 * Permission is hereby granted, free of charge, to any person obtaining a copy
 * of this software and associated documentation files (the "Software"), to deal
 * in the Software without restriction, including without limitation the rights
 * to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 * copies of the Software, and to permit persons to whom the Software is
 * furnished to do so, subject to the following conditions:
 *
 * The above copyright notice and this permission notice shall be included in all
 * copies or substantial portions of the Software.
 *
 * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 * IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 * FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 * AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 * LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 * OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
 * SOFTWARE.
 */
(() => {
'use strict';
  const patchMarker = Symbol.for('atc.frontend.digest');
  if (!globalThis[patchMarker]) globalThis[patchMarker] = new URL(import.meta.url).searchParams.get('v');

function install(tag, css) {
const key = Symbol.for('atc.frontend.P02.' + tag);
let status;
function fail(error) {
if (status.state === 'failed') return;
status.state = 'failed';
console.warn('[ATC P45] ' + tag, error);
}
try {
if (globalThis[key]) return;
status = globalThis[key] = {state: 'waiting'};
if (!globalThis.customElements || !globalThis.CSSStyleSheet || !globalThis.ShadowRoot || !('adoptedStyleSheets' in ShadowRoot.prototype)) {
status.state = 'unsupported'; return;
}
const sheet = new CSSStyleSheet();
sheet.replaceSync(css);
const patchClass = () => {
const proto = customElements.get(tag).prototype;
const original = proto.createRenderRoot;
if (typeof original !== 'function') { status.state = 'unsupported'; return; }
Object.defineProperty(proto, 'createRenderRoot', {
configurable: true, writable: true,
value: function (...args) {
const root = original.apply(this, args);
if (status.state !== 'installed') return root;
try {
if (root && 'adoptedStyleSheets' in root && !root.adoptedStyleSheets.includes(sheet)) {
root.adoptedStyleSheets = [...root.adoptedStyleSheets, sheet];
}
} catch (error) { fail(error); }
return root;
}
});
let initializeExisting;
if (['hui-sections-view', 'ha-sidebar', 'hui-root', 'ha-drawer', 'ha-panel-config', 'ha-toast'].includes(tag)) {
const ensureSheet = (host) => {
if (status.state !== 'installed') return;
try {
const root = host.shadowRoot;
if (root && 'adoptedStyleSheets' in root && !root.adoptedStyleSheets.includes(sheet)) {
root.adoptedStyleSheets = [...root.adoptedStyleSheets, sheet];
}
} catch (error) { fail(error); }
};
if (tag === 'ha-sidebar') {
initializeExisting = () => {
const app = document.querySelector('home-assistant');
const main = app?.shadowRoot?.querySelector('home-assistant-main');
const root = main?.shadowRoot;
const sidebar = root?.querySelector('ha-sidebar') ||
root?.querySelector('ha-drawer')?.shadowRoot?.querySelector('ha-sidebar');
if (sidebar) ensureSheet(sidebar);
};
}
if (tag === 'ha-drawer' || tag === 'ha-panel-config') {
initializeExisting = () => {
const main = document.querySelector('home-assistant')?.shadowRoot?.querySelector('home-assistant-main');
const root = main?.shadowRoot;
const drawer = root?.querySelector('ha-drawer');
const host = tag === 'ha-drawer' ? drawer : (root?.querySelector('ha-panel-config') || root?.querySelector('partial-panel-resolver')?.shadowRoot?.querySelector('ha-panel-config') || drawer?.querySelector('ha-panel-config'));
if (host) ensureSheet(host);
};
}
if (tag === 'hui-root') {
initializeExisting = () => {
const app = document.querySelector('home-assistant');
const main = app?.shadowRoot?.querySelector('home-assistant-main');
const panel = main?.shadowRoot?.querySelector('ha-panel-lovelace') ||
main?.shadowRoot?.querySelector('partial-panel-resolver')?.shadowRoot?.querySelector('ha-panel-lovelace');
const lovelace = panel?.shadowRoot?.querySelector('hui-root');
if (lovelace) ensureSheet(lovelace);
};
}
for (const method of ['connectedCallback', 'willUpdate']) {
const previous = proto[method];
if (typeof previous !== 'function') continue;
try {
Object.defineProperty(proto, method, {
configurable: true, writable: true,
value: function (...args) {
const result = previous.apply(this, args);
ensureSheet(this);
return result;
}
});
} catch (error) { console.warn('[ATC P45] Lifecycle hook unavailable', method, error); }
}
}
status.state = 'installed';
if (initializeExisting) {
try { initializeExisting(); } catch (error) { console.warn('[ATC P45] sidebar initial lookup', error); }
}
};
if (['hui-heading-card', 'ha-alert', 'ha-card', 'hui-sections-view', 'ha-sidebar', 'hui-root', 'ha-drawer', 'ha-panel-config', 'ha-toast'].includes(tag) && customElements.get(tag)) {
patchClass();
} else {
customElements.whenDefined(tag).then(patchClass).catch(fail);
}
} catch (error) { if (status) fail(error); }
}
install('hui-heading-card', `@container style(--atc-patch-enabled: 1){.content .heading{font-family:var(--custom-font-family-heading) !important;font-size:var(--ha-font-size-xl, 18px) !important;}.content .heading.subtitle, :host([heading-style="subtitle"]) .content .heading{font-size:var(--ha-font-size-l, 16px) !important;}}`);
install('ha-alert', `@container style(--atc-patch-enabled: 1){:host{--ha-alert-icon-size:var(--default-icon-size, 24px);}.icon{--mdc-icon-size:var(--default-icon-size, 24px);flex:0 0 var(--ha-alert-icon-size);align-self:center;display:flex;align-items:center;justify-content:center;}.icon > ha-svg-icon, .icon > slot::slotted(ha-icon), .icon > slot::slotted(ha-svg-icon){--mdc-icon-size:var(--default-icon-size, 24px);width:var(--ha-alert-icon-size);height:var(--ha-alert-icon-size);}}`);
install('ha-card', `@container style(--atc-patch-enabled: 1){:host{--mdc-icon-size:var(--default-icon-size, 24px);}}@container style(--atc-soft3d-outline: 1){:host{position:relative;}:host::before{content:"";position:absolute;inset:3px;border-radius:max(0px, calc(var(--default-card-border-radius, 10px) - 3px));border:var(--atc-soft3d-rim-border, 1px solid rgba(255,255,255,.16));box-shadow:var(--atc-soft3d-rim-shadow, inset 0 -1px 0 rgba(0,0,0,.12));pointer-events:none;opacity:var(--atc-soft3d-outline, 0);z-index:1;}@container style(--atc-soft3d-native-suppress: 1){:host::before{content:none;}}:host-context(hui-heading-card)::before,
      :host-context(hui-markdown-card)::before,
      :host-context(advanced-camera-card)::before,
      :host-context(mushroom-chips-card)::before,
      :host-context(mushroom-title-card)::before{content:none;}}`);
install('ha-toast', `@container style(--atc-patch-enabled: 1){:host{--ha-color-neutral-10:transparent !important;--ha-color-on-neutral-loud:var(--primary-text-color);--ha-border-radius-sm:var(--ha-card-border-radius, 14px);--wa-shadow-l:var(--custom-card-shadows);}div.toast{background:var(--custom-card-gradient), var(--card-background-color) !important;border:var(--custom-glow-border) !important;}}`);
install('ha-dialog', `@container style(--atc-patch-enabled: 1){wa-dialog::part(dialog){background:var(--popup-custom-wallpaper, var(--lovelace-background, none)) !important;background-attachment:scroll !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;}}`);
install('wa-dialog', `@container style(--atc-patch-enabled: 1){dialog.dialog{background:var(--popup-custom-wallpaper, var(--lovelace-background, none)) !important;background-attachment:scroll !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;}}`);
install('wa-drawer', `@container style(--atc-patch-enabled: 1){:host(#drawer) dialog.drawer{background:var(--popup-custom-wallpaper, var(--lovelace-background, none)) !important;background-attachment:scroll !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;overflow:hidden !important;border-radius:18px 18px 0px 0px !important;}:host(#drawer) panel, :host(#drawer) .body, :host(#drawer) .container, :host(#drawer){background:transparent !important;}}`);
install('ha-drawer', `@container style(--atc-patch-enabled: 1){:host{background:transparent !important;--primary-background-color:transparent !important;--data-table-background-color:transparent !important;}:host::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background:var(--lovelace-background, transparent) !important;background-attachment:scroll !important;will-change:transform;}}`);
install('ha-panel-config', `@container style(--atc-patch-enabled: 1){:host{--data-table-background-color:transparent !important;}}`);
install('hui-sections-view', `@container style(--atc-patch-enabled: 1){@container style(--section-background-always: On){div.section-container{padding:var(--ha-space-2) !important;border-radius:var(--default-card-border-radius) !important;box-shadow:var(--section-shadows) !important;background:var(--section-background, var(--lovelace-background, none)) !important;}}@container style(--section-background-always: Off){div.section-container:has([style*="background"]){border-radius:var(--default-card-border-radius) !important;border:1px solid rgba(130, 130, 130, 0.2) /* ATC_SECTION_BORDER_COLOR_METAL */;box-shadow:var(--section-shadows) !important;background:var(--section-background, var(--lovelace-background, none)) !important;}}}`);
install('hui-root', `@container style(--atc-patch-enabled: 1){:host{--mdc-icon-size:var(--default-icon-size, 24px);}div div.header slot div.toolbar{box-shadow:var(--custom-toolbar-shadow, no) !important;z-index:10 !important;background:var(--toolbar-wallpaper, no) !important;}ha-tab-group-tab{font-size:var(--toolbar-item-fontsize) !important;font-family:var(--custom-font-family-header) !important;}ha-tab-group-tab[active]{font-size:var(--toolbar-item-selected-fontsize) !important;color:var(--toolbar-item-selected-text-color) !important;}}`);
install('ha-sidebar', `@container style(--atc-patch-enabled: 1){:host{--mdc-icon-size:var(--default-icon-size, 24px);}ha-list-item-button.selected{--sidebar-selected-text-color:var(--sidebar-item-selected-text-color);--sidebar-selected-icon-color:var(--sidebar-item-selected-text-color);color:var(--sidebar-item-selected-text-color) !important;}ha-list-item-button.selected::before{box-shadow:inset 3px 3px 7px color-mix(in srgb, var(--accent-color, var(--primary-color)), #000000), inset -2px -2px 6px color-mix(in srgb, var(--accent-color, var(--primary-color)) 74%, #ffffff) !important;border-radius:var(--default-card-border-radius, 14px) !important;opacity:1 !important;background-color:var(--accent-color, var(--primary-color)) !important;background-image:none !important;}ha-list-item-button::before{transition:opacity 160ms ease, box-shadow 160ms ease;}ha-list-item-button.selected .item-text{color:var(--sidebar-item-selected-text-color) !important;font-size:var(--sidebar-item-selected-fontsize) !important;}ha-list-item-button .item-text{font-size:var(--sidebar-item-fontsize) !important;font-family:var(--custom-font-family-sidebar) !important;margin-left:calc((var(--mdc-icon-size) - 24px) / 2);}ha-list-item-button ha-icon{margin-left:calc((24px - var(--mdc-icon-size)) / 2);}div.panels-list ha-list-nav slot ha-list-item-button ha-svg-icon{width:var(--mdc-icon-size);margin-left:calc((24px - var(--mdc-icon-size)) / 2);}:host{box-shadow:var(--custom-sidebar-shadow, no) !important;z-index:10 !important;backdrop-filter:blur(1px) !important;background:var(--sidebar-wallpaper, var(--lovelace-background, none)) !important;}.badge{background-color:var(--accent-color) !important;color:var(--disabled-color) !important;font-size:var(--ha-font-size-m) !important;border-radius:var(--ha-border-radius-lg) !important;font-weight:bold !important;border:1px solid black !important;}.menu .title{font-size:0 !important;}.menu .title::after{font-family:var(--custom-font-family-sidebar) !important;content:var(--atc-sidebar-title, "Awesome Theme") !important;font-size:var(--ha-font-size-xl, 20px) !important;color:var(--sidebar-item-text-color) !important;}}`);
/* Notification drawer: mirror UIX sidebar styling, including its separate header. */
  install('notification-drawer', `
    @container style(--atc-patch-enabled: 1) {
      div.notifications {
        box-shadow: var(--custom-sidebar-shadow, none) !important;
        background: var(--sidebar-wallpaper, var(--lovelace-background, none)) !important;
      }
      ha-header-bar {
        --atc-notification-header: 1;
      }
    }
  `);
  install('ha-header-bar', `
    @container style(--atc-patch-enabled: 1) {
      @container style(--atc-notification-header: 1) {
        header.header-bar {
          background: var(--sidebar-wallpaper, var(--lovelace-background, none)) !important;
        }
      }
    }
  `);
  install('ha-tile-icon', `@container style(--atc-patch-enabled: 1){:host{--mdc-icon-size:var(--default-icon-size, 24px);--tile-icon-opacity:var(--default-icon-opacity, 0.2);}:host([interactive]:hover){--tile-icon-opacity:var(--default-icon-opacity, var(--tile-icon-hover-opacity, 0.35));}}`);
install('hui-tile-card', `@container style(--atc-patch-enabled: 1){ha-card ha-state-icon{min-width:var(--default-icon-size) !important;}@container style(--icons-glow: On){ha-card ha-tile-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--tile-icon-color)) !important;}ha-card ha-state-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--state-color)) !important;}}}`);
install('hui-button-card', `@container style(--atc-patch-enabled: 1){ha-card ha-state-icon, ha-card ha-icon{min-width:var(--default-icon-size) !important;}@container style(--icons-glow: On){ha-card ha-state-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--state-color, currentColor)) !important;}}}`);
install('hui-cover-open-close-card-feature', `@container style(--atc-patch-enabled: 1){ha-control-button{--atc-cover-control:1;}}`);
install('ha-control-button', `@container style(--atc-cover-control: 1){@container style(--control-set-background: On){button.button{background:var(--custom-card-gradient) !important;box-shadow:var(--control-button-shadows) !important;border:var(--custom-card-border) !important;}}}`);
install('mushroom-shape-icon', `@container style(--atc-patch-enabled: 1){.shape, .shape.disabled{background-color:transparent !important;}.shape.disabled ::slotted(*){color:var(--default-icon-off-color) !important;}::slotted(ha-state-icon){background-color:transparent !important;min-width:var(--default-icon-size) !important;}@container style(--icons-glow: On){.shape:not(.disabled){filter:var(--atc-mushroom-light-glow, none) !important;}}}`);
install('mushroom-light-card', `@container style(--atc-patch-enabled: 1){ha-card mushroom-shape-icon{--atc-mushroom-light-glow:drop-shadow(0 0 10px var(--state-light-active-color, var(--state-active-color, rgb(var(--rgb-state-light-color)))));}}`);
install('mushroom-climate-card', `@container style(--atc-patch-enabled: 1){ha-card mushroom-shape-icon{--atc-mushroom-light-glow:drop-shadow(0 0 10px var(--state-climate-active-color, var(--state-active-color, currentColor)));}}`);
install('mushroom-fan-card', `@container style(--atc-patch-enabled: 1){ha-card mushroom-shape-icon{--atc-mushroom-light-glow:drop-shadow(0 0 10px var(--state-fan-active-color, var(--state-active-color, currentColor)));}}`);
install('mushroom-entity-card', `@container style(--atc-patch-enabled: 1){ha-card mushroom-shape-icon{--atc-mushroom-light-glow:drop-shadow(0 0 10px var(--state-active-color, currentColor));}}`);
install('mushroom-button', `@container style(--atc-patch-enabled: 1){@container style(--control-set-background: On){button.button{background:var(--custom-card-gradient) !important;box-shadow:var(--control-button-shadows) !important;border:var(--custom-card-border) !important;}}}`);
install('mushroom-input-number', `@container style(--atc-patch-enabled: 1){@container style(--atc-mushroom-climate: 1){@container style(--control-set-background: On){div#container{border-radius:var(--default-card-sub-border-radius) !important;background:var(--custom-card-gradient) !important;box-shadow:var(--control-button-shadows) !important;border:var(--custom-card-border) !important;}}}}`);
install('mushroom-select-option-control', `@container style(--atc-patch-enabled: 1){@container style(--control-set-background: On){ha-control-select-menu{border-radius:var(--default-card-sub-border-radius) !important;background:var(--custom-card-gradient) !important;box-shadow:var(--control-button-shadows) !important;border:var(--custom-card-border) !important;}}}`);
install('mushroom-climate-temperature-control', `@container style(--atc-patch-enabled: 1){mushroom-input-number{--atc-mushroom-climate:1;}}`);
install('mushroom-chips-card', `@container style(--atc-patch-enabled: 1){ha-card{--ha-card-background:var(--card-background-color);--ha-card-box-shadow:none;--ha-card-border:var(--ha-card-border-width, 1px) solid var(--atc-original-card-border-color);--ha-card-border-color:var(--atc-original-card-border-color);}}`);
install('mushroom-title-card', `@container style(--atc-patch-enabled: 1){ha-card{--ha-card-background:var(--card-background-color);--ha-card-box-shadow:none;--ha-card-border:var(--ha-card-border-width, 1px) solid var(--atc-original-card-border-color);--ha-card-border-color:var(--atc-original-card-border-color);}}`);
install('hui-entities-card', `@container style(--atc-patch-enabled: 1){@container style(--icons-glow: On){ha-card ha-tile-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--tile-icon-color)) !important;}ha-card ha-state-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--state-color)) !important;}}}`);
install('hui-generic-entity-row', `@container style(--atc-patch-enabled: 1){state-badge{--atc-row-icon-size:var(--default-icon-size);}}@container style(--atc-patch-enabled: 1){@container style(--icons-glow: On){ha-state-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--state-color)) !important;}}}`);
install('state-badge', `@container style(--atc-patch-enabled: 1){ha-state-icon{min-width:var(--atc-row-icon-size, auto);--mdc-icon-size:var(--atc-row-icon-size, inherit);}}@container style(--atc-patch-enabled: 1){@container style(--icons-glow: On){ha-state-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--state-color)) !important;}}}`);
})();
(() => {
'use strict';
const key = Symbol.for('atc.frontend.P03.bubble-card');
let failed = false;
const fail = error => { if (!failed) { failed = true; console.warn('[ATC P45] bubble-card', error); } };
try {
if (globalThis[key] || !globalThis.customElements || !globalThis.CSSStyleSheet || !globalThis.ShadowRoot || !('adoptedStyleSheets' in ShadowRoot.prototype)) return;
globalThis[key] = true;
const sheet = new CSSStyleSheet();
sheet.replaceSync(`
@container style(--atc-patch-enabled: 1) {
:host([data-atc-bubble-card]){--bubble-main-background-color:transparent !important;--bubble-button-background-color:transparent !important;--bubble-climate-background-color:transparent !important;}:host([data-atc-bubble-card]) ha-card,
      :host([data-atc-bubble-card]) .bubble-climate-card,
      :host([data-atc-bubble-card]) .bubble-button-card-container,
      :host([data-atc-bubble-card]) .bubble-card-background{background:var(--custom-card-gradient) !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;border-radius:var(--default-card-border-radius) !important;}/* main icon styling and optional glow. */:host([data-atc-bubble-card]) .is-off .bubble-main-icon{opacity:1 !important;}:host([data-atc-bubble-card]) ha-card .bubble-main-icon-container{--mdc-icon-size:var(--default-icon-size) !important;color:var(--default-icon-off-color) !important;}:host([data-atc-bubble-card]) .is-on[class="button"] .bubble-main-icon,
      :host([data-atc-bubble-card]) .is-on[class="is-light is-on"] .bubble-main-icon{@container style(--icons-glow: On){filter:drop-shadow(0px 0px 6px var(--bubble-icon-color)) !important;}}:host([data-atc-bubble-card]) ha-card .bubble-main-icon-container[data-state="on"] .bubble-main-icon{@container style(--icons-glow: On){filter:drop-shadow(0 0 10px var(--state-color, currentColor)) !important;}}@container style(--icons-glow: On){:host([data-atc-bubble-card]) .bubble-main-icon-container,
        :host([data-atc-bubble-card]) .bubble-icon-container{overflow:visible !important;}}:host([data-atc-bubble-card]) ha-card ha-state-icon{min-width:var(--default-icon-size) !important;}@container style(--icons-glow: On){:host([data-atc-bubble-card]) ha-card ha-state-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--state-color)) !important;}}/* mirror existing UIX controls, before first paint. */@container style(--control-set-background: On){:host([data-atc-bubble-card]) .bubble-sub-button.bubble-sub-button.bubble-sub-button,
        :host([data-atc-bubble-card]) .bubble-media-button.bubble-media-button.bubble-media-button,
        :host([data-atc-bubble-card]) .bubble-cover-button.bubble-cover-button.bubble-cover-button,
        :host([data-atc-bubble-card]) .bubble-climate-container.bubble-climate-container.bubble-climate-container,
        :host([data-atc-bubble-card]) .bubble-temperature-container.bubble-temperature-container.bubble-temperature-container{background:var(--custom-card-gradient) !important;box-shadow:var(--control-button-shadows) !important;border:var(--custom-card-border) !important;border-radius:var(--default-card-border-radius) !important;transition:none !important;}:host([data-atc-bubble-card]) .bubble-sub-button.bubble-sub-button.bubble-sub-button.bright-background,
        :host([data-atc-bubble-card]) .bubble-media-button.bubble-media-button.bubble-media-button.bright-background,
        :host([data-atc-bubble-card]) .bubble-cover-button.bubble-cover-button.bubble-cover-button.bright-background{background:var(--state-active-color) !important;}}:host([data-atc-bubble-card]) .bubble-container{background:var(--custom-card-gradient) !important;border-radius:var(--default-card-border-radius) !important;}
}
`);
const extraSheet = new CSSStyleSheet();
extraSheet.replaceSync(`
@container style(--atc-patch-enabled: 1) {
:host([class*="bubble-"]):has(.bubble-separator) ha-card,
:host([class*="bubble-"]):has(.bubble-empty-column) ha-card,
:host([class*="bubble-"]) .bubble-separator,
:host([class*="bubble-"]) .bubble-empty-column,
.bubble-separator, .bubble-empty-column{background:transparent !important;background-color:transparent !important;border:none !important;box-shadow:none !important;}/* Soft 3D: Bubble separator/empty column must not inherit the rim pseudo-element. */:host([class*="bubble-"]):has(.bubble-separator) ha-card::before,
:host([class*="bubble-"]):has(.bubble-empty-column) ha-card::before,
:host([class*="bubble-"]):has(.bubble-separator) ha-card::after,
:host([class*="bubble-"]):has(.bubble-empty-column) ha-card::after{content:none !important;display:none !important;box-shadow:none !important;border:none !important;}/* ATC: target the actual separator within Bubble Card's shadow root.
   Do not depend on a class on :host. Preserve .bubble-line. */ha-card:has(.bubble-container.bubble-separator),
ha-card:has(.bubble-empty-column){background:transparent !important;background-image:none !important;border:0 none transparent !important;box-shadow:none !important;--custom-card-gradient:transparent;--custom-card-border:none;--custom-card-shadows:none;}ha-card:has(.bubble-container.bubble-separator)::before,
ha-card:has(.bubble-container.bubble-separator)::after,
ha-card:has(.bubble-empty-column)::before,
ha-card:has(.bubble-empty-column)::after{content:none !important;display:none !important;opacity:0 !important;box-shadow:none !important;}ha-card .bubble-container.bubble-separator,
ha-card .bubble-empty-column{background:transparent !important;background-image:none !important;border:none !important;box-shadow:none !important;}ha-card .bubble-name{font-size:var(--ha-font-size-m) !important;font-weight:normal !important;}.bubble-pop-up-background{background:var(--popup-custom-wallpaper, var(--lovelace-background, none)) !important;background-attachment:scroll !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;}.bubble-pop-up-header, .bubble-header, .bubble-header-card{background:transparent !important;border:none !important;box-shadow:none !important;}.bubble-header{.bubble-name{font-size:var(--ha-font-size-xl) !important;line-height:22px !important;color:var(--ha-heading-card-title-color) !important;font-family:var(--custom-font-family-heading) !important;}.bubble-main-icon{color:var(--ha-heading-card-title-color) !important;}}/* actual popup button surface, including Bubble's classic/HA header specificity. */:host([data-atc-bubble-styled]) .bubble-pop-up > .bubble-header-container > .bubble-header .bubble-button-card-container.bubble-container{background:var(--custom-card-gradient) !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;border-radius:var(--default-card-border-radius) !important;}:host([data-atc-bubble-styled]) .bubble-pop-up > .bubble-header-container > .bubble-header .bubble-background.bubble-button-background{background:transparent !important;transition:none !important;}div.calendar-container div.calendar-item div.calendar-content{div.event-title{font-size:var(--ha-font-size-m) !important;}div.event-time{font-size:var(--ha-font-size-s) !important;}}div.calendar-container div.calendar-item{padding:5px !important;}.bubble-close-button{background:var(--custom-card-gradient) !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;border-radius:var(--default-card-border-radius) !important;}@container style(--atc-soft3d-outline: 1){:host([data-atc-bubble-styled]) .bubble-container:not(.bubble-separator):not(.bubble-empty-column)::before{content:"";position:absolute;inset:3px;border-radius:max(0px, calc(var(--default-card-border-radius, 10px) - 3px));border:var(--atc-soft3d-rim-border, 1px solid rgba(255,255,255,.16));box-shadow:var(--atc-soft3d-rim-shadow, inset 0 -1px 0 rgba(0,0,0,.12));pointer-events:none;opacity:var(--atc-soft3d-outline, 0);z-index:1;}ha-card:has(.bubble-container){--atc-soft3d-native-suppress:1;}}
}
`);
const specialSheet = new CSSStyleSheet();
specialSheet.replaceSync(`
@container style(--atc-patch-enabled: 1) {
:host([class*="bubble-"]:not([class*="pop-up"])){--bubble-main-background-color:transparent !important;--bubble-button-background-color:transparent !important;--bubble-climate-background-color:transparent !important;}:host([class*="bubble-"]:not([class*="pop-up"])) ha-card,
:host([class*="bubble-"]) .bubble-climate-card,
:host([class*="bubble-"]) .bubble-button-card-container,
:host([class*="bubble-"]) .bubble-close-button,
:host([class*="bubble-"]) .bubble-card-background{background:var(--custom-card-gradient) !important;box-shadow:var(--custom-card-shadows) !important;border:var(--custom-card-border) !important;border-radius:var(--default-card-border-radius) !important;}:host([class*="bubble-"]) .bubble-container{background:var(--custom-card-gradient) !important;border-radius:var(--default-card-border-radius) !important;}/* main icon styling and optional glow. */:host([data-atc-bubble-styled]) .is-off .bubble-main-icon{opacity:1 !important;}:host([data-atc-bubble-styled]) ha-card .bubble-main-icon-container{--mdc-icon-size:var(--default-icon-size) !important;color:var(--default-icon-off-color) !important;}:host([data-atc-bubble-styled]) .is-on[class="button"] .bubble-main-icon,
      :host([data-atc-bubble-styled]) .is-on[class="is-light is-on"] .bubble-main-icon{@container style(--icons-glow: On){filter:drop-shadow(0px 0px 6px var(--bubble-icon-color)) !important;}}:host([data-atc-bubble-styled]) ha-card .bubble-main-icon-container[data-state="on"] .bubble-main-icon{@container style(--icons-glow: On){filter:drop-shadow(0 0 10px var(--state-color, currentColor)) !important;}}@container style(--icons-glow: On){:host([data-atc-bubble-styled]) .bubble-main-icon-container,
        :host([data-atc-bubble-styled]) .bubble-icon-container{overflow:visible !important;}}:host([data-atc-bubble-styled]) ha-card ha-state-icon{min-width:var(--default-icon-size) !important;}@container style(--icons-glow: On){:host([data-atc-bubble-styled]) ha-card ha-state-icon[data-state="on"]{filter:drop-shadow(0px 0px 10px var(--state-color)) !important;}}/* mirror existing UIX controls, before first paint. */@container style(--control-set-background: On){:host([data-atc-bubble-styled]) .bubble-sub-button.bubble-sub-button.bubble-sub-button,
        :host([data-atc-bubble-styled]) .bubble-media-button.bubble-media-button.bubble-media-button,
        :host([data-atc-bubble-styled]) .bubble-cover-button.bubble-cover-button.bubble-cover-button,
        :host([data-atc-bubble-styled]) .bubble-climate-container.bubble-climate-container.bubble-climate-container,
        :host([data-atc-bubble-styled]) .bubble-temperature-container.bubble-temperature-container.bubble-temperature-container{background:var(--custom-card-gradient) !important;box-shadow:var(--control-button-shadows) !important;border:var(--custom-card-border) !important;border-radius:var(--default-card-border-radius) !important;transition:none !important;}:host([data-atc-bubble-styled]) .bubble-sub-button.bubble-sub-button.bubble-sub-button.bright-background,
        :host([data-atc-bubble-styled]) .bubble-media-button.bubble-media-button.bubble-media-button.bright-background,
        :host([data-atc-bubble-styled]) .bubble-cover-button.bubble-cover-button.bubble-cover-button.bright-background{background:var(--state-active-color) !important;}}
}
`);
customElements.whenDefined('bubble-card').then(() => {
const proto = customElements.get('bubble-card').prototype;
const original = proto.attachShadow;
if (typeof original !== 'function') return;
Object.defineProperty(proto, 'attachShadow', { configurable: true, writable: true,
value: function (...args) {
const root = original.apply(this, args);
if (failed) return root;
try {
const type = this.config?.card_type;
const regular = ['button','climate','cover','select','media-player','sub-buttons'].includes(type);
const special = ['separator','empty-column','pop-up','calendar','horizontal-buttons-stack'].includes(type);
if ((regular || special) && root && 'adoptedStyleSheets' in root) {
const missing = [regular ? sheet : specialSheet, extraSheet].filter(s => !root.adoptedStyleSheets.includes(s));
              if (missing.length) root.adoptedStyleSheets = [...root.adoptedStyleSheets, ...missing];
if (regular) this.setAttribute('data-atc-bubble-card', '');
this.setAttribute('data-atc-bubble-styled', '');
}
} catch (error) { fail(error); }
return root;
}
});
}).catch(fail);
} catch (error) { fail(error); }
})();
