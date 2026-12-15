"""Register the ATC frontend module with a content-addressed URL."""
from pathlib import Path
import hashlib
from homeassistant.components.frontend import add_extra_js_url, remove_extra_js_url
from homeassistant.components.http import StaticPathConfig

KEY = "awesome_theme_collection_frontend_patch"
URL = "/awesome_theme_collection/atc-frontend-patch.js"

async def async_setup_patch(hass, enabled):
    if not enabled:
        async_disable_patch(hass)
        return
    path = Path(__file__).with_name("atc-frontend-patch.js")
    digest = await hass.async_add_executor_job(lambda: hashlib.sha256(path.read_bytes()).hexdigest())
    state = hass.data.setdefault(KEY, {})
    if not state.get("registered"):
        await hass.http.async_register_static_paths([StaticPathConfig(URL, str(path), False)])
        state["registered"] = True
    if state.get("digest") != digest:
        async_disable_patch(hass)
        add_extra_js_url(hass, f"{URL}?v={digest}")
        state["digest"] = digest


def async_disable_patch(hass):
    state = hass.data.get(KEY, {})
    digest = state.pop("digest", None)
    if digest:
        try:
            remove_extra_js_url(hass, f"{URL}?v={digest}")
        except KeyError:
            pass
