"""Expose the active rendering mode to already loaded frontend documents."""
from pathlib import Path
import hashlib

from homeassistant.components import websocket_api
from homeassistant.components.frontend import add_extra_js_url, remove_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.core import callback

from .frontend_patch import KEY as PATCH_KEY

KEY = "awesome_theme_collection_rendering_notice"
URL = "/awesome_theme_collection/atc-rendering-notice.js"


@websocket_api.websocket_command({"type": "awesome_theme_collection/rendering_mode"})
@callback
def _get_mode(hass, connection, msg):
    connection.send_result(msg["id"], {
        "mode": hass.data.get(KEY, {}).get("mode"),
        "patch_digest": hass.data.get(PATCH_KEY, {}).get("digest"),
    })


async def async_setup_notice(hass, enabled):
    state = hass.data.setdefault(KEY, {})
    path = Path(__file__).with_name("atc-rendering-notice.js")
    digest = await hass.async_add_executor_job(lambda: hashlib.sha256(path.read_bytes()).hexdigest())
    if not state.get("registered"):
        await hass.http.async_register_static_paths([StaticPathConfig(URL, str(path), False)])
        websocket_api.async_register_command(hass, _get_mode)
        state["registered"] = True
    mode = "patch" if enabled else "uix"
    url = f"{URL}?v={digest}&mode={mode}"
    if state.get("url") != url:
        async_disable_notice(hass)
        add_extra_js_url(hass, url)
        state["url"] = url
    state["mode"] = mode


def async_disable_notice(hass):
    state = hass.data.get(KEY, {})
    state["mode"] = None
    url = state.pop("url", None)
    if url:
        try:
            remove_extra_js_url(hass, url)
        except KeyError:
            pass
