"""Awesome Theme Collection for Home Assistant."""

from __future__ import annotations

import hashlib
from functools import lru_cache
import json
import logging
import re
import shutil
from pathlib import Path
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

DOMAIN = "awesome_theme_collection"

TRANSPARENT_WALLPAPER = "transparent.png"

_LOGGER = logging.getLogger(__name__)

FONT_FAMILY_DEFAULT = "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'SF Pro Display', sans-serif"

FONT_SIZE_DEFAULTS: dict[str, int] = {
    "xs": 11,
    "s": 12,
    "m": 14,
    "l": 16,
    "xl": 18,
    "2xl": 20,
    "3xl": 24,
    "4xl": 28,
    "5xl": 36,
}

FONT_SIZE_VARIABLES: dict[str, str] = {
    "xs": "ha-font-size-xs",
    "s": "ha-font-size-s",
    "m": "ha-font-size-m",
    "l": "ha-font-size-l",
    "xl": "ha-font-size-xl",
    "2xl": "ha-font-size-2xl",
    "3xl": "ha-font-size-3xl",
    "4xl": "ha-font-size-4xl",
    "5xl": "ha-font-size-5xl",
}

TEXT_COLOR_DEFAULTS: dict[str, dict[str, str]] = {
    "metal": {
        "primary_text_color_dark": "#E7EDF5",
        "secondary_text_color_dark": "#ADB9C7",
        "disabled_text_color_dark": "#636366",
        "heading_title_color_dark": "#FFBB88",
        "primary_text_color_light": "#202020",
        "secondary_text_color_light": "#373737",
        "disabled_text_color_light": "#8E8E8E",
        "heading_title_color_light": "#221100",
    },
    "leather": {
        "primary_text_color_dark": "#E7EDF5",
        "secondary_text_color_dark": "#ADB9C7",
        "disabled_text_color_dark": "#636366",
        "heading_title_color_dark": "#FFBB88",
        "primary_text_color_light": "#202020",
        "secondary_text_color_light": "#373737",
        "disabled_text_color_light": "#8E8E8E",
        "heading_title_color_light": "#221100",
    },
}

TEXT_COLOR_VARIABLES: dict[str, str] = {
    "primary_text_color_dark": "primary-text-color",
    "secondary_text_color_dark": "secondary-text-color",
    "disabled_text_color_dark": "disabled-text-color",
    "heading_title_color_dark": "ha-heading-card-title-color",
    "primary_text_color_light": "primary-text-color",
    "secondary_text_color_light": "secondary-text-color",
    "disabled_text_color_light": "disabled-text-color",
    "heading_title_color_light": "ha-heading-card-title-color",
}

ICON_DEFAULTS: dict[str, int] = {"icon_size": 24}
ICON_LIMITS: dict[str, tuple[int, int, int]] = {
    "icon_size": (16, 36, 1),
}
ICON_OFF_COLOR_DEFAULTS: dict[str, str] = {
    "icon_off_color_dark": "#929292",
    "icon_off_color_light": "#626262",
}

PRIMARY_COLOR_DEFAULTS: dict[str, str] = {
    "primary_color_dark": "#0A5CFF",
    "accent_color_dark": "#FFB200",
    "primary_color_light": "#0A5CFF",
    "accent_color_light": "#BA4B00",
}
CARD_BORDER_RADIUS_DEFAULT = 10

# Sidebar and toolbar defaults. Keys are option names without the group suffix.
SIDEBAR_DEFAULTS = {
    "metal": {
        "sidebar_title": "Home Assistant",
        "sidebar_item_fontsize": 18,
        "sidebar_item_selected_fontsize": 20,
        "sidebar_font_family": "",
        "sidebar_item_text_color_dark": "#EEEEEE",
        "sidebar_item_selected_text_color_dark": "#111111",
        "sidebar_item_text_color_light": "#202020",
        "sidebar_item_selected_text_color_light": "#EEEEEE",
        "sidebar_background_dark": "/local/wallpaper/metal3_dark.jpg",
        "sidebar_background_color_dark": "linear-gradient(90deg, rgba(22, 25, 28, 0.2), rgba(22, 25, 28, 0.2))",
        "sidebar_background_light": "/local/wallpaper/metal_light.jpg",
        "sidebar_background_color_light": "linear-gradient(90deg, rgba(224, 224, 224, 0.4), rgba(224, 224, 224, 0.4))",
    },
    "leather": {
        "sidebar_title": "Home Assistant",
        "sidebar_item_fontsize": 18,
        "sidebar_item_selected_fontsize": 20,
        "sidebar_font_family": "",
        "sidebar_item_text_color_dark": "#EEEEEE",
        "sidebar_item_selected_text_color_dark": "#111111",
        "sidebar_item_text_color_light": "#202020",
        "sidebar_item_selected_text_color_light": "#EEEEEE",
        "sidebar_background_dark": "/local/wallpaper/leather2_dark.jpg",
        "sidebar_background_color_dark": "linear-gradient(90deg, rgba(22, 25, 28, 0.2), rgba(22, 25, 28, 0.2))",
        "sidebar_background_light": "/local/wallpaper/leather2_light.jpg",
        "sidebar_background_color_light": "linear-gradient(90deg, rgba(244, 244, 244, 0.6), rgba(244, 244, 244, 0.6))",
    },
}
TOOLBAR_DEFAULTS = {
    "metal": {
        "toolbar_item_fontsize": 18,
        "toolbar_item_selected_fontsize": 18,
        "toolbar_font_family": "",
        "toolbar_item_text_color_dark": "#CCCCCC",
        "toolbar_item_selected_text_color_dark": "#EEEEEE",
        "toolbar_item_text_color_light": "#404040",
        "toolbar_item_selected_text_color_light": "#202020",
        "toolbar_background_dark": "/local/wallpaper/metal3_dark.jpg",
        "toolbar_background_color_dark": "linear-gradient(180deg, rgba(32, 35, 38, 0.6), rgba(12, 15, 18, 0.6) 10%, rgba(42, 45, 48, 0.6))",
        "toolbar_background_light": "/local/wallpaper/metal_light.jpg",
        "toolbar_background_color_light": "linear-gradient(180deg, rgba(164, 164, 164, 0.6), rgba(144, 144, 144, 0.6) 10%, rgba(234, 234, 234, 0.6))",
    },
    "leather": {
        "toolbar_item_fontsize": 18,
        "toolbar_item_selected_fontsize": 18,
        "toolbar_font_family": "",
        "toolbar_item_text_color_dark": "#CCCCCC",
        "toolbar_item_selected_text_color_dark": "#EEEEEE",
        "toolbar_item_text_color_light": "#404040",
        "toolbar_item_selected_text_color_light": "#202020",
        "toolbar_background_dark": "/local/wallpaper/leather2_dark.jpg",
        "toolbar_background_color_dark": "linear-gradient(180deg, rgba(32, 35, 38, 0.4), rgba(12, 15, 18, 0.4) 10%, rgba(42, 45, 48, 0.4))",
        "toolbar_background_light": "/local/wallpaper/leather2_light.jpg",
        "toolbar_background_color_light": "linear-gradient(180deg, rgba(204, 204, 204, 0.7), rgba(184, 184, 184, 0.7) 10%, rgba(244, 244, 244, 0.7))",
    },
}

METAL_COLOR_DEFAULTS = {
    "dashboard_color_metal_dark": (
        "linear-gradient(rgba(16, 21, 28, 0.4), "
        "rgba(16, 21, 28, 0.4))"
    ),
    "dashboard_color_metal_light": (
        "linear-gradient(rgba(224, 224, 224, 0.5), "
        "rgba(224, 224, 224, 0.5))"
    ),
    "popup_color_metal_dark": (
        "linear-gradient(rgba(16, 21, 28, 0.4), "
        "rgba(16, 21, 28, 0.4))"
    ),
    "popup_color_metal_light": (
        "linear-gradient(rgba(224, 224, 224, 0.5), "
        "rgba(224, 224, 224, 0.5))"
    ),
}

LEATHER_COLOR_DEFAULTS = {
    "dashboard_color_leather_dark": (
        "linear-gradient(rgba(16, 21, 28, 0.4), "
        "rgba(16, 21, 28, 0.4))"
    ),
    "dashboard_color_leather_light": (
        "linear-gradient(rgba(224, 224, 224, 0.8), "
        "rgba(224, 224, 224, 0.8))"
    ),
    "popup_color_leather_dark": (
        "linear-gradient(rgba(16, 21, 28, 0.4), "
        "rgba(16, 21, 28, 0.4))"
    ),
    "popup_color_leather_light": (
        "linear-gradient(rgba(224, 224, 224, 0.8), "
        "rgba(224, 224, 224, 0.8))"
    ),
}

THEME_GROUPS: dict[str, dict[str, Any]] = {
    "metal": {
        "enabled_key": "metal_enabled",
        "options_key": "themes_metal",
        "themes": {
            "metal_shadows": "Awesome-Metal-Shadows-UIX.yaml",
            "metal": "Awesome-Metal-UIX.yaml",
        },
        "wallpapers": {
            "metal_dark.jpg",
            "metal2_dark.jpg",
            "metal3_dark.jpg",
            "metal4_dark.jpg",
            "metal_light.jpg",
            "metal2_light.jpg",
            "metal3_light.jpg",
            "metal4_light.jpg",
        },
        "background_keys": (
            "background_metal_dark",
            "background_metal_light",
            "background_popup_metal_dark",
            "background_popup_metal_light",
        ),
        "colors": METAL_COLOR_DEFAULTS,
    },
    "leather": {
        "enabled_key": "leather_enabled",
        "options_key": "themes_leather",
        "themes": {
            "leather_shadows": "Awesome-Leather-Shadows-UIX.yaml",
            "leather": "Awesome-Leather-UIX.yaml",
        },
        "wallpapers": {
            "leather_dark.jpg",
            "leather2_dark.jpg",
            "leather3_dark.jpg",
            "leather_light.jpg",
            "leather2_light.jpg",
            "leather3_light.jpg",
        },
        "background_keys": (
            "background_leather_dark",
            "background_leather_light",
            "background_popup_leather_dark",
            "background_popup_leather_light",
        ),
        "colors": LEATHER_COLOR_DEFAULTS,
    },
}

# Legacy FLAT themes are no longer shipped. Keep their filenames only for
# safe cleanup of files previously installed by this integration.
LEGACY_FLAT_THEME_FILES = (
    "Awesome-Flat-Metal-Shadows-UIX.yaml",
    "Awesome-Flat-Metal-UIX.yaml",
    "Awesome-Flat-Leather-Shadows-UIX.yaml",
    "Awesome-Flat-Leather-UIX.yaml",
)
LEGACY_FLAT_THEME_KEYS = frozenset((
    "flat_metal_shadows", "flat_metal",
    "flat_leather_shadows", "flat_leather",
))

THEMES = {
    **THEME_GROUPS["metal"]["themes"],
    **THEME_GROUPS["leather"]["themes"],
}

WALLPAPERS = (
    THEME_GROUPS["metal"]["wallpapers"]
    | THEME_GROUPS["leather"]["wallpapers"]
)

DEFAULT_OPTIONS: dict[str, Any] = {
    **{f"font_family_{kind}_{group}": "" for group in ("metal", "leather") for kind in ("primary", "heading")},
    "background_metal_dark": "/local/wallpaper/metal3_dark.jpg",
    "background_metal_light": "/local/wallpaper/metal_light.jpg",
    "background_popup_metal_dark": "/local/wallpaper/metal2_dark.jpg",
    "background_popup_metal_light": "/local/wallpaper/metal2_light.jpg",
    "background_leather_dark": "/local/wallpaper/leather_dark.jpg",
    "background_leather_light": "/local/wallpaper/leather_light.jpg",
    "background_popup_leather_dark": "/local/wallpaper/leather_dark.jpg",
    "background_popup_leather_light": "/local/wallpaper/leather_light.jpg",
    **METAL_COLOR_DEFAULTS,
    **LEATHER_COLOR_DEFAULTS,
    "section_column_gap_metal": 32,
    "section_row_gap_metal": 24,
    "section_border_color_metal": "rgba(130, 130, 130, 0.2)",
    "section_column_gap_leather": 32,
    "section_row_gap_leather": 24,
    "section_border_color_leather": "rgba(130, 130, 130, 0.2)",
    "section_background_dark_metal": "/local/wallpaper/metal3_dark.jpg",
    "section_color_dark_metal": "linear-gradient(rgba(26, 31, 38, 0.4), rgba(26, 31, 38, 0.4))",
    "section_background_light_metal": "/local/wallpaper/metal2_light.jpg",
    "section_color_light_metal": "linear-gradient(rgba(224, 224, 224, 0.5), rgba(224, 224, 224, 0.5))",
    "section_background_always_set_metal": "Off",
    "icons_glow_metal": "On",
    "control_set_background_metal": "On",
    "section_background_dark_leather": "/local/wallpaper/leather2_dark.jpg",
    "section_color_dark_leather": "linear-gradient(rgba(16, 21, 28, 0.40), rgba(16, 21, 28, 0.40))",
    "section_background_light_leather": "/local/wallpaper/leather2_light.jpg",
    "section_color_light_leather": "linear-gradient(rgba(224, 224, 224, 0.60), rgba(224, 224, 224, 0.60))",
    "section_background_always_set_leather": "Off",
    "icons_glow_leather": "On",
    "control_set_background_leather": "On",
    **{
        f"font_size_{size}_{group}": default
        for group in ("metal", "leather")
        for size, default in FONT_SIZE_DEFAULTS.items()
    },
    **{
        f"{key}_{group}": value
        for group, colors in TEXT_COLOR_DEFAULTS.items()
        for key, value in colors.items()
    },
    **{
        f"{key}_{group}": value
        for group in ("metal", "leather")
        for key, value in ICON_DEFAULTS.items()
    },
    **{
        f"{key}_{group}": value
        for group in ("metal", "leather")
        for key, value in ICON_OFF_COLOR_DEFAULTS.items()
    },
    **{
        f"{key}_{group}": value
        for group in ("metal", "leather")
        for key, value in PRIMARY_COLOR_DEFAULTS.items()
    },
    "card_design_metal": "STANDARD",
    "card_design_leather": "STANDARD",
    "card_border_radius_metal": CARD_BORDER_RADIUS_DEFAULT,
    "card_border_radius_leather": CARD_BORDER_RADIUS_DEFAULT,
    **{
        f"{key}_{group}": value
        for group, fields in SIDEBAR_DEFAULTS.items()
        for key, value in fields.items()
    },
    **{
        f"{key}_{group}": value
        for group, fields in TOOLBAR_DEFAULTS.items()
        for key, value in fields.items()
    },
}

BACKGROUND_KEYS = tuple(
    key
    for group in THEME_GROUPS.values()
    for key in group["background_keys"]
)

COLOR_KEYS = tuple(
    key
    for group in THEME_GROUPS.values()
    for key in group["colors"]
)

TEXT_COLOR_KEYS = tuple(
    f"{key}_{group}"
    for group, colors in TEXT_COLOR_DEFAULTS.items()
    for key in colors
) + tuple(
    f"{key}_{group}"
    for defaults in (SIDEBAR_DEFAULTS, TOOLBAR_DEFAULTS)
    for group, fields in defaults.items()
    for key in fields
    if "text_color" in key
)

ICON_KEYS = tuple(
    f"{key}_{group}"
    for group in ("metal", "leather")
    for key in ICON_DEFAULTS
)

RGBA_PATTERN = re.compile(
    r"rgba\(\s*"
    r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\s*,\s*"
    r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\s*,\s*"
    r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\s*,\s*"
    r"(?:0(?:\.\d+)?|1(?:\.0+)?)"
    r"\s*\)",
    re.IGNORECASE,
)

HEX_COLOR_PATTERN = re.compile(
    r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|"
    r"[0-9a-fA-F]{6}|[0-9a-fA-F]{8})"
)

LINEAR_GRADIENT_PATTERN = re.compile(
    r"^linear-gradient\((.*)\)$",
    re.IGNORECASE | re.DOTALL,
)


def _file_hash(path: Path) -> str:
    """Calculate the SHA-256 hash of a file."""
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def _content_hash(content: str) -> str:
    """Calculate the SHA-256 hash of generated content."""
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def _load_manifest(path: Path) -> dict[str, Any]:
    """Load and validate the manifest of managed files."""
    if not path.exists():
        return {"themes": {}, "wallpapers": {}}

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        raise ValueError(
            "Die Dateiverwaltung konnte nicht gelesen werden."
        ) from err

    if (
        not isinstance(data, dict)
        or not isinstance(data.get("themes"), dict)
        or not isinstance(data.get("wallpapers"), dict)
    ):
        raise ValueError(
            "Die Dateiverwaltung hat ein ungültiges Format."
        )

    for category in ("themes", "wallpapers"):
        for filename, digest in data[category].items():
            if (
                not isinstance(filename, str)
                or Path(filename).name != filename
                or not isinstance(digest, str)
                or len(digest) != 64
                or any(
                    char not in "0123456789abcdef"
                    for char in digest
                )
            ):
                raise ValueError(
                    "Die Dateiverwaltung enthält ungültige Einträge."
                )

    return data


def _save_manifest(path: Path, data: dict[str, Any]) -> None:
    """Save the manifest atomically."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_suffix(".tmp")

    try:
        temporary_path.write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        temporary_path.replace(path)
    finally:
        if temporary_path.exists():
            temporary_path.unlink()


def _split_css_arguments(value: str) -> list[str] | None:
    """Split CSS arguments at top-level commas only."""
    arguments: list[str] = []
    depth = 0
    start = 0

    for index, char in enumerate(value):
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth < 0:
                return None
        elif char == "," and depth == 0:
            argument = value[start:index].strip()
            if not argument:
                return None
            arguments.append(argument)
            start = index + 1

    if depth != 0:
        return None

    final_argument = value[start:].strip()

    if not final_argument:
        return None

    arguments.append(final_argument)
    return arguments


def _valid_gradient_stop(value: str) -> bool:
    """Validate one HEX or RGBA gradient stop with optional percentage."""
    value = value.strip()
    percentage_pattern = r"(?:\s+(\d+(?:\.\d+)?%))?"

    hex_match = re.fullmatch(
        rf"(#[0-9a-fA-F]{{3}}|#[0-9a-fA-F]{{4}}|"
        rf"#[0-9a-fA-F]{{6}}|#[0-9a-fA-F]{{8}})"
        rf"{percentage_pattern}",
        value,
    )

    if hex_match and HEX_COLOR_PATTERN.fullmatch(hex_match.group(1)):
        return True

    rgba_match = re.fullmatch(
        rf"(rgba\([^()]*\)){percentage_pattern}",
        value,
        re.IGNORECASE,
    )

    return bool(
        rgba_match
        and RGBA_PATTERN.fullmatch(rgba_match.group(1))
    )


def _valid_theme_color(value: Any) -> bool:
    """Validate a HEX color or linear gradient with supported stops."""
    if not isinstance(value, str):
        return False

    value = value.strip()

    if (
        not value
        or any(
            char in value
            for char in ('"', "'", "\\", "\n", "\r", ";", "{", "}")
        )
    ):
        return False

    if HEX_COLOR_PATTERN.fullmatch(value):
        return True

    match = LINEAR_GRADIENT_PATTERN.fullmatch(value)

    if not match:
        return False

    arguments = _split_css_arguments(match.group(1))

    if arguments is None:
        return False

    direction_pattern = re.compile(
        r"(?:"
        r"to\s+(?:(?:left|right|top|bottom)"
        r"(?:\s+(?:left|right|top|bottom))?)"
        r"|[-+]?(?:\d+(?:\.\d*)?|\.\d+)"
        r"(?:deg|grad|rad|turn)"
        r")",
        re.IGNORECASE,
    )

    if arguments and direction_pattern.fullmatch(arguments[0]):
        stops = arguments[1:]
    else:
        stops = arguments

    if len(stops) < 2:
        return False

    return all(_valid_gradient_stop(stop) for stop in stops)


def _validate_options(options: dict[str, Any]) -> dict[str, Any]:
    """Validate and normalize all group-specific options."""
    values = {
        key: options.get(key, default)
        for key, default in DEFAULT_OPTIONS.items()
    }

    for key in BACKGROUND_KEYS:
        path = values[key]

        if (
            not isinstance(path, str)
            or not path.startswith("/local/")
            or any(
                char in path
                for char in ('"', "'", "\\", "\n", "\r")
            )
            or ".." in Path(path).parts
            or "?" in path
            or "#" in path
        ):
            raise ValueError(f"Ungültiger Hintergrundpfad: {key}")

    for key in COLOR_KEYS:
        color = values[key]

        if not _valid_theme_color(color):
            raise ValueError(f"Ungültige Theme-Farbe: {key}")

        values[key] = color.strip()

    for key in TEXT_COLOR_KEYS:
        color = values[key]

        if (
            not isinstance(color, str)
            or not re.fullmatch(r"#[0-9a-fA-F]{6}", color)
        ):
            raise ValueError(f"Ungültige Textfarbe: {key}")

        values[key] = color.upper()

    for key in (
        "section_column_gap_metal",
        "section_row_gap_metal",
        "section_column_gap_leather",
        "section_row_gap_leather",
    ):
        value = values[key]

        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not 0 <= value <= 50
        ):
            raise ValueError(f"Ungültiger Abstand: {key}")

        values[key] = f"{value:g}px"

    for key in (
        "section_border_color_metal",
        "section_border_color_leather",
    ):
        color = values[key]

        if (
            not isinstance(color, str)
            or not RGBA_PATTERN.fullmatch(color)
        ):
            raise ValueError(
                f"Ungültige Abschnitt-Rahmenfarbe: {key}"
            )

    for group in ("metal", "leather"):
        for mode in ("dark", "light"):
            path_key = f"section_background_{mode}_{group}"
            path_value = values[path_key]
            if (
                not isinstance(path_value, str)
                or not path_value.startswith("/local/wallpaper/")
                or any(char in path_value for char in ('"', "'", "\\", "\n", "\r", "?", "#"))
                or ".." in Path(path_value).parts
            ):
                raise ValueError(f"Ungültiger Abschnitt-Hintergrundpfad: {path_key}")
            color_key = f"section_color_{mode}_{group}"
            color_value = values[color_key]
            if not isinstance(color_value, str) or not _valid_theme_color(color_value):
                raise ValueError(f"Ungültige Abschnitt-Hintergrundfarbe: {color_key}")
            values[color_key] = color_value.strip()
        for switch_name in ("section_background_always_set", "icons_glow", "control_set_background"):
            switch_key = f"{switch_name}_{group}"
            if values[switch_key] not in ("On", "Off"):
                raise ValueError(f"Ungültiger Schalterwert: {switch_key}")

    for group in ("metal", "leather"):
        for size, default in FONT_SIZE_DEFAULTS.items():
            key = f"font_size_{size}_{group}"
            value = values[key]

            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or int(value) != value
                or not 8 <= value <= 46
            ):
                raise ValueError(
                    f"Ungültige Schriftgröße: {key}"
                )

            values[key] = int(value)

    for group in ("metal", "leather"):
        for key, (minimum, maximum, step) in ICON_LIMITS.items():
            option_key = f"{key}_{group}"
            value = values[option_key]
            if (isinstance(value, bool) or not isinstance(value, (int, float))
                    or not minimum <= value <= maximum or int(value) != value):
                raise ValueError(f"Ungültige Icon-Einstellung: {option_key}")
            values[option_key] = int(value)
        for key in ICON_OFF_COLOR_DEFAULTS:
            option_key = f"{key}_{group}"
            value = values[option_key]
            if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value.strip()):
                raise ValueError(f"Ungültige Icon-Farbe: {option_key}")
            values[option_key] = value.strip().upper()

    for group in ("metal", "leather"):
        for key in PRIMARY_COLOR_DEFAULTS:
            option_key = f"{key}_{group}"
            color = values[option_key]
            if (
                not isinstance(color, str)
                or not re.fullmatch(r"#[0-9A-Fa-f]{6}", color.strip())
            ):
                raise ValueError(f"Ungültige Primär-/Akzentfarbe: {option_key}")
            values[option_key] = color.strip().upper()

        radius_key = f"card_border_radius_{group}"
        radius = values[radius_key]
        if (
            isinstance(radius, bool)
            or not isinstance(radius, (int, float))
            or int(radius) != radius
            or not 0 <= radius <= 28
        ):
            raise ValueError(f"Ungültiger Karten-Radius: {radius_key}")
        values[radius_key] = int(radius)

    for group in ("metal", "leather"):
        for defaults in (SIDEBAR_DEFAULTS, TOOLBAR_DEFAULTS):
            for key, default_value in defaults[group].items():
                option_key = f"{key}_{group}"
                value = values[option_key]
                if key.endswith("_title"):
                    if (not isinstance(value, str) or len(value) > 20
                            or any(ord(char) < 32 for char in value)):
                        raise ValueError(f"Ungültiger Titel: {option_key}")
                elif key.endswith("_fontsize"):
                    if (isinstance(value, bool) or not isinstance(value, (int, float))
                            or int(value) != value or not 14 <= value <= 24):
                        raise ValueError(f"Ungültige Schriftgröße: {option_key}")
                    values[option_key] = int(value)
                elif key.endswith("_font_family"):
                    if not isinstance(value, str) or any(ord(c) < 32 for c in value):
                        raise ValueError(f"Invalid font family: {option_key}")
                elif "text_color" in key:
                    if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value.strip()):
                        raise ValueError(f"Ungültige Textfarbe: {option_key}")
                    values[option_key] = value.strip().upper()
                elif key.endswith("_background_dark") or key.endswith("_background_light"):
                    if "color_" not in key and (
                        not isinstance(value, str) or not value.startswith("/local/")
                        or any(char in value for char in ('"', "'", "\\\\", "\\n", "\\r"))
                        or ".." in Path(value).parts or "?" in value or "#" in value
                    ):
                        raise ValueError(f"Ungültiger Hintergrundpfad: {option_key}")
                elif "_background_color_" in key:
                    if not _valid_theme_color(value):
                        raise ValueError(f"Ungültige Hintergrundfarbe: {option_key}")
                    values[option_key] = value.strip()

    return values

def _replace_atc_value(
    content: str,
    marker: str,
    value: str,
) -> tuple[str, int]:
    """
    Replace the value immediately before an ATC marker.

    The CSS variable name is deliberately ignored.
    The property name and ATC comment remain unchanged.
    Supports YAML comments and CSS comments.
    """
    pattern = re.compile(
        r"(?m)^"
        r"([ \t]*[^:\r\n]+:[ \t]*)"
        r".*?"
        r"([ \t]*(?:"
        r"\#[ \t]*"
        r"|/\*[ \t]*"
        r")"
        + re.escape(marker)
        + r"(?:[ \t]*\*/)?"
        r"[^\r\n]*)$"
    )

    return pattern.subn(
        lambda match: (
            f'{match.group(1)}"{value}"{match.group(2)}'
        ),
        content,
    )


def _replace_atc_rgba(
    content: str,
    marker: str,
    value: str,
) -> tuple[str, int]:
    """Replace only the RGBA color before an ATC CSS comment.

    Keep the CSS property and every declaration before the color intact,
    e.g. ``border: 1px solid rgba(...) /* ATC_... */``.
    The replacement is deliberately unquoted.
    """
    pattern = re.compile(
        r"(rgba\([^()\r\n]*\))"
        r"([ \t]*/\*[ \t]*"
        + re.escape(marker)
        + r"[ \t]*\*/)" ,
        re.IGNORECASE,
    )

    return pattern.subn(
        lambda match: f"{value}{match.group(2)}",
        content,
    )


def _replace_atc_gradient(
    content: str,
    marker: str,
    value: str,
) -> tuple[str, int]:
    """
    Replace only the linear-gradient before an ATC marker.

    Preserve the surrounding YAML string, CSS comments
    and any additional CSS declarations on the same line.
    """
    pattern = re.compile(
        r"(linear-gradient\((?:[^()]|\([^()]*\))*\))"
        r"(\s*/\*[ \t]*"
        + re.escape(marker)
        + r"[ \t]*\*/)",
        re.IGNORECASE,
    )

    return pattern.subn(
        lambda match: f"{value}{match.group(2)}",
        content,
    )


def _replace_atc_background(
    content: str,
    marker: str,
    value: str,
) -> tuple[str, int]:
    """
    Replace only the URL inside url() before an ATC marker.

    Preserve url(), its original quote style and the ATC comment.
    """
    pattern = re.compile(
        r"(url\(\s*)(['\"]?)"
        r"[^'\")\r\n]*"
        r"(['\"]?\s*\))"
        r"(\s*/\*[ \t]*"
        + re.escape(marker)
        + r"[ \t]*\*/)"
    )

    return pattern.subn(
        lambda match: (
            f"{match.group(1)}"
            f"{match.group(2)}"
            f"{value}"
            f"{match.group(3)}"
            f"{match.group(4)}"
        ),
        content,
    )


def _validate_sources(
    themes_source: Path,
    wallpaper_source: Path,
) -> None:
    """Validate every required source before changing installed files."""
    if not themes_source.is_dir():
        raise FileNotFoundError(
            f"Theme-Quellverzeichnis fehlt: {themes_source}"
        )

    if not wallpaper_source.is_dir():
        raise FileNotFoundError(
            f"Wallpaper-Quellverzeichnis fehlt: {wallpaper_source}"
        )

    for filename in THEMES.values():
        source = themes_source / (filename.replace("-UIX.yaml", ".yaml") if themes_source.name == "patch" else filename)

        if not source.is_file():
            raise FileNotFoundError(
                f"Theme-Quelldatei fehlt: {source}"
            )

    for filename in WALLPAPERS:
        source = wallpaper_source / filename

        if not source.is_file():
            raise FileNotFoundError(
                f"Wallpaper-Quelldatei fehlt: {source}"
            )

    transparent_source = wallpaper_source / TRANSPARENT_WALLPAPER

    if not transparent_source.is_file():
        raise FileNotFoundError(
            f"Transparentes Wallpaper fehlt: {transparent_source}"
        )


def _specialize_uix(content: str, values: dict[str, Any], group: str, card_design: str) -> str:
    """Resolve ATC's static style queries after all template markers are rendered."""
    switches = {
        "icons-glow": values[f"icons_glow_{group}"],
        "control-set-background": values[f"control_set_background_{group}"],
        "section-background-always": values[f"section_background_always_set_{group}"],
    }
    # These template blocks use a consistent indentation and standalone closing braces.
    # Restrict processing to the two UIX literal blocks that contain ATC queries.
    def specialize_block(match: re.Match) -> str:
        block = match.group(0)
        query = re.compile(r"(?m)^([ ]*)@container style\(--([\w-]+): (On|Off)\) \{\n([\s\S]*?)^\1\}\n")
        def resolve(m: re.Match) -> str:
            if m[2] not in switches:
                return m[0]
            if switches[m[2]] != m[3]:
                return ""
            return re.sub(r"(?m)^" + m[1] + r"  ", m[1], m[4])
        block = query.sub(resolve, block)
        if switches["icons-glow"] == "Off":
            block = re.sub(r"(?m)^      /\* Mushroom: kartenspezifische Glow-Freigabe\. \*/[\s\S]*?(?=^      /\* HATG:UIX:eigene-bubble-controls:START)", "", block)
        if card_design != "SOFT 3D":
            block = re.sub(r"(?m)^      /\* ATC Soft 3D:[\s\S]*?(?=^      :host\(\[class\*=)", "", block)
        # Remove empty CSS rules left by disabled nested glow queries.
        block = re.sub(r"(?m)^      [^\n{},]+(?:,\n      [^\n{},]+)* \{\n      \}\n", "", block)
        # Drop literal shadow paths that contain only whitespace or comments.
        path = re.compile(r'(?m)^    "[^"\n]+": \|\n(?:^      [^\n]*\n|^\n)*')
        def remove_empty(m: re.Match) -> str:
            css = m[0].split("\n", 1)[1]
            return m[0] if re.sub(r"/\*[\s\S]*?\*/", "", css).strip() else ""
        return path.sub(remove_empty, block)
    return re.sub(r"(?m)^  uix-(?:card|view)-yaml: \|\n(?:^    [^\n]*\n|^\n)*", specialize_block, content)


def _render_theme(
    source: Path,
    values: dict[str, Any],
    group: str,
) -> str:
    """Render a theme using ATC markers as the only lookup criteria."""
    if group not in THEME_GROUPS:
        raise ValueError(f"Unbekannter Theme-Bereich: {group}")

    content = source.read_text(encoding="utf-8")
    suffix = group.upper()

    # Hintergrundbilder.
    for key in THEME_GROUPS[group]["background_keys"]:
        marker = f"ATC_{key.upper()}"

        content, count = _replace_atc_background(
            content,
            marker,
            values[key],
        )

        if count > 4:
            raise ValueError(
                f"Der Marker {marker} kommt zu oft in {source.name} vor."
            )

    # Dashboard- und Popup-Farben.
    # Wichtig: Bei kombinierten YAML/CSS-Zeilen nur den Gradient ersetzen.
    for key in THEME_GROUPS[group]["colors"]:
        marker = f"ATC_{key.upper()}"

        content, count = _replace_atc_gradient(
            content,
            marker,
            values[key],
        )

        # Fallback für eigenständige YAML-Farbwerte.
        if count == 0:
            content, count = _replace_atc_value(
                content,
                marker,
                values[key],
            )

        if count > 4:
            raise ValueError(
                f"Der Marker {marker} kommt zu oft in {source.name} vor."
            )

    # Abschnittsabstände.
    gap_keys = (
        f"section_column_gap_{group}",
        f"section_row_gap_{group}",
    )

    for key in gap_keys:
        marker = f"ATC_{key.upper()}"

        content, count = _replace_atc_value(
            content,
            marker,
            values[key],
        )

        if count > 4:
            raise ValueError(
                f"Der Marker {marker} kommt zu oft in {source.name} vor."
            )

    # Abschnitt-Rahmenfarbe.
    key = f"section_border_color_{group}"
    marker = f"ATC_{key.upper()}"

    content, count = _replace_atc_rgba(
        content,
        marker,
        values[key],
    )

    if count > 4:
        raise ValueError(
            f"Der Marker {marker} kommt zu oft in {source.name} vor."
        )

    # Schriftarten: CSS-String und YAML-String separat sicher kodieren.
    for kind in ("primary", "heading"):
        family = values.get(f"font_family_{kind}_{group}", "")
        if not isinstance(family, str) or any(ord(c) < 32 for c in family):
            raise ValueError("Invalid font family")
        stack = (json.dumps(family, ensure_ascii=False) + ", " + FONT_FAMILY_DEFAULT) if family else FONT_FAMILY_DEFAULT
        marker = f"ATC_FONT_FAMILY_{kind.upper()}_{suffix}"
        pattern = re.compile(r'(?m)^([ \t]*custom-font-family-' + kind + r':[ \t]*).*?([ \t]+# ' + marker + r')$')
        content, count = pattern.subn(lambda m: m[1] + json.dumps(stack, ensure_ascii=False) + m[2], content)
        if count != 2:
            raise ValueError(f"Invalid marker count: {marker}")

    # Schriftgrößen.
    for size in FONT_SIZE_DEFAULTS:
        key = f"font_size_{size}_{group}"
        marker = f"ATC_FONT_SIZE_{size.upper()}"

        formatted_value = f"{values[key]}px"

        content, count = _replace_atc_value(
            content,
            marker,
            formatted_value,
        )

        if count > 4:
            raise ValueError(
                f"Der Marker {marker} kommt zu oft in {source.name} vor."
            )

    # Textfarben.
    for key in TEXT_COLOR_DEFAULTS[group]:
        option_key = f"{key}_{group}"
        marker = f"ATC_{key.upper()}_{suffix}"

        content, count = _replace_atc_value(
            content,
            marker,
            values[option_key],
        )

        if count > 4:
            raise ValueError(
                f"Der Marker {marker} kommt zu oft in {source.name} vor."
            )

    # Icon-Größe.
    marker = f"ATC_ICON_SIZE_{suffix}"
    content, count = _replace_atc_value(
        content, marker, f"{values[f'icon_size_{group}']}px"
    )
    if count > 4:
        raise ValueError(f"Der Marker {marker} kommt zu oft in {source.name} vor.")

    # Icon-Farbe (aus/deaktiviert) im jeweiligen Darstellungsmodus.
    for key in ICON_OFF_COLOR_DEFAULTS:
        marker = f"ATC_{key.upper()}_{suffix}"
        content, count = _replace_atc_value(content, marker, values[f"{key}_{group}"])
        if count > 4:
            raise ValueError(f"Der Marker {marker} kommt zu oft in {source.name} vor.")

    # Primär- und Akzentfarben für Hell- und Dunkel-Modus.
    for key in PRIMARY_COLOR_DEFAULTS:
        marker = f"ATC_{key.upper()}_{suffix}"
        content, count = _replace_atc_value(
            content, marker, values[f"{key}_{group}"]
        )
        if count > 4:
            raise ValueError(
                f"Der Marker {marker} kommt zu oft in {source.name} vor."
            )

    # Card design: identical gradients for Metal and Leather.
    card_design = values.get(f"card_design_{group}", "STANDARD")
    if card_design not in ('STANDARD', 'FLAT', 'SOFT 3D', 'STANDARD - INVERS', 'DIAGONAL', 'DIAGONAL - INVERS', 'RADIAL', 'RADIAL - INVERS'):
        card_design = "STANDARD"
    card_gradients = {
        "STANDARD": {
            "LIGHT": "linear-gradient(180deg, rgba(255, 255, 255, 0.9) 0%, rgba(200, 200, 200, 0.9) 40%, rgba(170, 170, 170, 0.9) 100%)",
            "DARK": "linear-gradient(180deg, rgba(60, 64, 73, 0.9) 0%, rgba(42, 45, 52, 0.9) 50%, rgba(22, 25, 28, 0.9) 100%)",
        },
        "FLAT": {
            "LIGHT": "linear-gradient(180deg, rgba(220, 220, 220, 0.9) 0%, rgba(220, 220, 220, 0.9) 40%, rgba(220, 220, 220, 0.9) 100%)",
            "DARK": "linear-gradient(180deg, rgba(40, 44, 55, 0.9) 0%, rgba(40, 44, 55, 0.9) 50%, rgba(40, 44, 55, 0.9) 100%)",
        },
        "SOFT 3D": {
            # Quiet, theme-matched fill; the separate inset contour supplies depth.
            # Existing --custom-card-shadows and --custom-card-border remain intact.
            "LIGHT": "linear-gradient(180deg, rgba(245, 245, 245, 0.96) 0%, rgba(218, 218, 218, 0.96) 52%, rgba(201, 201, 201, 0.96) 100%)",
            "DARK": "linear-gradient(180deg, rgba(57, 61, 70, 0.96) 0%, rgba(43, 46, 54, 0.96) 52%, rgba(34, 37, 43, 0.96) 100%)",
        },
        "STANDARD - INVERS": {
            "LIGHT": "linear-gradient(0deg, rgba(255, 255, 255, 0.9) 0%, rgba(200, 200, 200, 0.9) 40%, rgba(170, 170, 170, 0.9) 100%)",
            "DARK": "linear-gradient(0deg, rgba(60, 64, 73, 0.9) 0%, rgba(42, 45, 52, 0.9) 50%, rgba(22, 25, 28, 0.9) 100%)",
        },
        "DIAGONAL": {
            "LIGHT": "linear-gradient(155deg, rgba(255, 255, 255, 0.9) 0%, rgba(200, 200, 200, 0.9) 40%, rgba(170, 170, 170, 0.9) 100%)",
            "DARK": "linear-gradient(155deg, rgba(60, 64, 73, 0.9) 0%, rgba(42, 45, 52, 0.9) 50%, rgba(22, 25, 28, 0.9) 100%)",
        },
        "DIAGONAL - INVERS": {
            "LIGHT": "linear-gradient(325deg, rgba(255, 255, 255, 0.9) 0%, rgba(200, 200, 200, 0.9) 40%, rgba(170, 170, 170, 0.9) 100%)",
            "DARK": "linear-gradient(325deg, rgba(60, 64, 73, 0.9) 0%, rgba(42, 45, 52, 0.9) 50%, rgba(22, 25, 28, 0.9) 100%)",
        },
        "RADIAL": {
            "LIGHT": "radial-gradient(circle, rgba(255, 255, 255, 0.9) 0%, rgba(220, 220, 220, 0.9) 70%, rgba(185, 185, 185, 0.9) 100%)",
            "DARK": "radial-gradient(circle, rgba(50, 54, 63, 0.9) 0%, rgba(42, 45, 52, 0.9) 70%, rgba(27, 30, 33, 0.9) 100%)",
        },
        "RADIAL - INVERS": {
            "LIGHT": "radial-gradient(circle, rgba(185, 185, 185, 0.9) 0%, rgba(220, 220, 220, 0.9) 70%, rgba(255, 255, 255, 0.9) 100%)",
            "DARK": "radial-gradient(circle, rgba(27, 30, 33, 0.9) 0%, rgba(42, 45, 52, 0.9) 70%, rgba(50, 54, 63, 0.9) 100%)",
        },
    }
    for mode in ("LIGHT", "DARK"):
        marker = f"ATC_CARD_DESIGN_{suffix}_{mode}"
        content, count = _replace_atc_value(content, marker, card_gradients[card_design][mode])
        if count != 1:
            raise ValueError(f"Der Marker {marker} muss genau einmal in {source.name} vorkommen (gefunden: {count}).")

    # Soft 3D inner rim is opt-in; all other designs keep their original appearance.
    for mode in ("LIGHT", "DARK"):
        marker = f"ATC_SOFT3D_OUTLINE_{suffix}_{mode}"
        content, count = _replace_atc_value(
            content, marker, "1" if card_design == "SOFT 3D" else "0"
        )
        if count != 1:
            raise ValueError(f"Der Marker {marker} muss genau einmal in {source.name} vorkommen (gefunden: {count}).")

    # Karten-Radius (ein Marker je Theme-Abschnitt / Design-Modus).
    marker = f"ATC_CARD_BORDER_RADIUS_{suffix}"
    content, count = _replace_atc_value(
        content, marker, f"{values[f'card_border_radius_{group}']}px"
    )
    if count > 4:
        raise ValueError(
            f"Der Marker {marker} kommt zu oft in {source.name} vor."
        )

    # Abschnitt-Hintergrundbilder und -Farben (Hell-/Dunkelmodus).
    for mode in ("dark", "light"):
        path_key = f"section_background_{mode}_{group}"
        color_key = f"section_color_{mode}_{group}"
        path_marker = f"ATC_SECTION_BACKGROUND_{suffix}_{mode.upper()}"
        color_marker = f"ATC_SECTION_COLOR_{suffix}_{mode.upper()}"
        content, path_count = _replace_atc_background(content, path_marker, values[path_key])
        content, color_count = _replace_atc_gradient(content, color_marker, values[color_key])
        if path_count > 4 or color_count > 4:
            raise ValueError(f"Abschnitt-Hintergrundmarker in {source.name} kommen zu oft vor.")

    for option_name, marker_name in (
        ("section_background_always_set", "SECTION_BACKGROUND_ALWAYS_SET"),
        ("icons_glow", "ICONS_GLOW"),
        ("control_set_background", "CONTROL_SET_BACKGROUND"),
    ):
        marker = f"ATC_{marker_name}_{suffix}"
        content, count = _replace_atc_value(content, marker, values[f"{option_name}_{group}"])
        if count > 4:
            raise ValueError(f"Der Marker {marker} kommt zu oft in {source.name} vor.")

    # Sidebar and toolbar titles, typography, colors and backgrounds.
    for area, defaults in (("SIDEBAR", SIDEBAR_DEFAULTS[group]), ("TOOLBAR", TOOLBAR_DEFAULTS[group])):
        for key, default_value in defaults.items():
            option_key = f"{key}_{group}"
            marker = f"ATC_{key.upper()}_{suffix}"
            value = values[option_key]
            if key.endswith("_title"):
                content, count = _replace_atc_value(content, marker, json.dumps(value, ensure_ascii=False)[1:-1])
            elif key.endswith("_fontsize"):
                content, count = _replace_atc_value(content, marker, f"{value}px")
            elif key.endswith("_font_family"):
                stack = (json.dumps(value, ensure_ascii=False) + ", var(--custom-font-family-primary)") if value else "var(--custom-font-family-primary)"
                pattern = re.compile(r'(?m)^([ \t]*' + ('custom-font-family-sidebar' if area == 'SIDEBAR' else 'custom-font-family-header') + r':[ \t]*).*?([ \t]+# ' + marker + r')$')
                content, count = pattern.subn(lambda m: m[1] + json.dumps(stack, ensure_ascii=False) + m[2], content)
                if count != 2:
                    raise ValueError(f"Invalid marker count: {marker}")
            elif "text_color" in key:
                content, count = _replace_atc_value(content, marker, value)
            elif "_background_color_" in key:
                content, count = _replace_atc_gradient(content, marker, value)
            elif key.endswith("_background_dark") or key.endswith("_background_light"):
                content, count = _replace_atc_background(content, marker, value)
            else:
                continue
            if count > 4:
                raise ValueError(f"Der Marker {marker} kommt zu oft in {source.name} vor.")

    if source.parent.name == "patch":
        title = json.dumps(json.dumps(values[f"sidebar_title_{group}"], ensure_ascii=False), ensure_ascii=False)
        content = re.sub(r"(?m)^      atc-sidebar-title:.*$", lambda _: "      atc-sidebar-title: " + title, content)
        return content
    return _specialize_uix(content, values, group, card_design)


@lru_cache(maxsize=32)
def _render_cached(source: Path, source_hash: str, group: str, serialized: str) -> str:
    return _render_theme(source, json.loads(serialized), group)


def _write_content_atomic(target: Path, content: str) -> None:
    """Write generated content atomically."""
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = target.with_suffix(target.suffix + ".tmp")

    try:
        temporary_path.write_text(content, encoding="utf-8")
        temporary_path.replace(target)
    finally:
        if temporary_path.exists():
            temporary_path.unlink()


def _sync_file(
    source: Path,
    target: Path,
    managed: dict[str, str],
    *,
    selected: bool,
    content: str | None = None,
) -> bool:
    """Install, update or safely remove an integration-managed file."""
    filename = target.name
    previous_hash = managed.get(filename)

    if target.is_dir():
        raise OSError(
            f"Installationsziel ist ein Verzeichnis: {target}"
        )

    if not selected:
        if previous_hash is None:
            return False

        if not target.exists():
            managed.pop(filename, None)
            return False

        if not target.is_file():
            raise OSError(
                f"Installationsziel ist keine reguläre Datei: {target}"
            )

        if _file_hash(target) != previous_hash:
            _LOGGER.warning(
                "Datei wurde manuell verändert und wird nicht gelöscht: %s",
                filename,
            )
            managed.pop(filename, None)
            return False

        target.unlink()
        managed.pop(filename, None)
        _LOGGER.info("Verwaltete Datei entfernt: %s", filename)
        return True

    if not source.is_file():
        raise FileNotFoundError(f"Quelldatei fehlt: {source}")

    source_hash = (
        _content_hash(content)
        if content is not None
        else _file_hash(source)
    )

    target.parent.mkdir(parents=True, exist_ok=True)

    if target.exists():
        if not target.is_file():
            raise OSError(
                f"Installationsziel ist keine reguläre Datei: {target}"
            )

        target_hash = _file_hash(target)

        if target_hash == source_hash:
            managed[filename] = source_hash
            return False

        if previous_hash is None:
            _LOGGER.warning(
                "Vorhandene, nicht verwaltete Datei wird nicht "
                "überschrieben: %s",
                filename,
            )
            return False

        if target_hash != previous_hash:
            _LOGGER.warning(
                "Datei wurde manuell verändert und wird nicht "
                "überschrieben: %s",
                filename,
            )
            managed.pop(filename, None)
            return False

        if content is None:
            shutil.copy2(source, target)
        else:
            _write_content_atomic(target, content)

        managed[filename] = source_hash
        _LOGGER.info("Datei aktualisiert: %s", filename)
        return True

    if content is None:
        shutil.copy2(source, target)
    else:
        _write_content_atomic(target, content)

    managed[filename] = source_hash
    _LOGGER.info("Datei installiert: %s", filename)
    return True

def _selected_themes(options: dict[str, Any]) -> set[str]:
    """Return enabled themes, migrating the legacy theme selection."""
    legacy_themes = options.get("themes", list(THEMES))

    if (
        not isinstance(legacy_themes, list)
        or any(not isinstance(key, str) for key in legacy_themes)
    ):
        raise ValueError("Die bisherige Theme-Auswahl ist ungültig.")

    if len(legacy_themes) != len(set(legacy_themes)):
        raise ValueError(
            "Die bisherige Theme-Auswahl enthält Duplikate."
        )

    unknown_legacy = set(legacy_themes) - set(THEMES) - LEGACY_FLAT_THEME_KEYS

    if unknown_legacy:
        raise ValueError(
            f"Unbekannte bisherige Themes: {sorted(unknown_legacy)}"
        )

    selected: set[str] = set()

    for group, config in THEME_GROUPS.items():
        enabled = options.get(config["enabled_key"], True)

        if not isinstance(enabled, bool):
            raise ValueError(
                f"Ungültiger Aktivierungswert: {config['enabled_key']}"
            )

        group_themes = options.get(config["options_key"])

        if group_themes is None:
            group_themes = [
                key
                for key in config["themes"]
                if key in legacy_themes
            ]

        if (
            not isinstance(group_themes, list)
            or any(not isinstance(key, str) for key in group_themes)
        ):
            raise ValueError(
                f"Die Theme-Auswahl für {group} ist ungültig."
            )

        if len(group_themes) != len(set(group_themes)):
            raise ValueError(
                f"Die Theme-Auswahl für {group} enthält Duplikate."
            )

        unknown = set(group_themes) - set(config["themes"]) - LEGACY_FLAT_THEME_KEYS

        if unknown:
            raise ValueError(
                f"Unbekannte Themes für {group}: {sorted(unknown)}"
            )

        if enabled:
            selected.update(key for key in group_themes if key in config["themes"])

    return selected


def _sync_assets(
    themes_source: Path,
    wallpaper_source: Path,
    themes_target: Path,
    wallpaper_target: Path,
    manifest_path: Path,
    options: dict[str, Any],
) -> bool:
    """Synchronize enabled theme groups and their wallpapers."""
    _validate_sources(themes_source, wallpaper_source)
    if options.get("feature_frontend_patch", True):
        _validate_sources(themes_source / "patch", wallpaper_source)

    selected_themes = _selected_themes(options)
    values = _validate_options(options)

    manifest = _load_manifest(manifest_path)
    managed_themes = manifest["themes"]
    managed_wallpapers = manifest["wallpapers"]

    changed = False

    for group, config in THEME_GROUPS.items():
        enabled = options.get(config["enabled_key"], True)

        for key, filename in config["themes"].items():
            source = themes_source / filename
            if options.get("feature_frontend_patch", True):
                source = themes_source / "patch" / filename.replace("-UIX.yaml", ".yaml")
            selected = enabled and key in selected_themes

            rendered_content = (
                _render_cached(source, _file_hash(source), group, json.dumps({k: v for k, v in values.items() if group in k.split("_")}, sort_keys=True))
                if selected
                else None
            )

            changed |= _sync_file(
                source,
                themes_target / filename,
                managed_themes,
                selected=selected,
                content=rendered_content,
            )

    # Remove only old FLAT files still matching the hash we installed.
    # User-edited files remain untouched, as with all managed assets.
    for filename in LEGACY_FLAT_THEME_FILES:
        changed |= _sync_file(
            themes_source / filename,
            themes_target / filename,
            managed_themes,
            selected=False,
        )

    selected_wallpapers: set[str] = {TRANSPARENT_WALLPAPER}

    for config in THEME_GROUPS.values():
        if options.get(config["enabled_key"], True):
            selected_wallpapers.update(config["wallpapers"])

    all_wallpapers = WALLPAPERS | {TRANSPARENT_WALLPAPER}

    for filename in sorted(all_wallpapers):
        source = wallpaper_source / filename

        changed |= _sync_file(
            source,
            wallpaper_target / filename,
            managed_wallpapers,
            selected=filename in selected_wallpapers,
        )

    new_manifest = {"themes": managed_themes, "wallpapers": managed_wallpapers}
    if not manifest_path.exists() or json.loads(manifest_path.read_text(encoding="utf-8")) != new_manifest:
        _save_manifest(manifest_path, new_manifest)

    return changed




async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> bool:
    """Set up Awesome Theme Collection."""
    integration_dir = Path(__file__).parent
    assets_dir = integration_dir / "assets"

    themes_source = assets_dir / "themes"
    wallpaper_source = assets_dir / "wallpaper"

    themes_target = Path(hass.config.path("themes"))
    wallpaper_target = Path(hass.config.path("www", "wallpaper"))

    manifest_path = Path(
        hass.config.path(
            ".storage",
            "awesome_theme_collection_manifest.json",
        )
    )

    options = dict(entry.options)
    try:
        from .extensions.frontend_patch import async_setup_patch
        await async_setup_patch(hass, options.get("feature_frontend_patch", True))
    except Exception:
        _LOGGER.exception("ATC frontend patch registration failed; using UIX templates")
        options["feature_frontend_patch"] = False

    try:
        changed = await hass.async_add_executor_job(
            _sync_assets,
            themes_source,
            wallpaper_source,
            themes_target,
            wallpaper_target,
            manifest_path,
            options,
        )
    except (OSError, ValueError, TypeError) as err:
        _LOGGER.exception(
            "Installation der Awesome Theme Collection fehlgeschlagen"
        )
        raise HomeAssistantError(
            "Die Themes konnten nicht vollständig synchronisiert werden. "
            "Bitte prüfe die Asset-Dateien, Optionen und Schreibrechte."
        ) from err

    try:
        if changed:
            await hass.services.async_call(
                "frontend", "reload_themes", {}, blocking=True,
            )
    except HomeAssistantError:
        _LOGGER.exception(
            "Die Dateien wurden synchronisiert, aber die Themes "
            "konnten nicht neu geladen werden."
        )

    try:
        from .extensions.rendering_notice import async_setup_notice
        await async_setup_notice(hass, options.get("feature_frontend_patch", True))
    except Exception:
        _LOGGER.exception("ATC rendering notice registration failed")

    # Optional feature: failures must never prevent theme installation.
    try:
        from .extensions.design_mode import async_register_design_mode_action

        if options.get("feature_design_mode", True):
            async_register_design_mode_action(hass)
        else:
            from .extensions.design_mode import async_unregister_design_mode_action
            async_unregister_design_mode_action(hass)
    except Exception:
        _LOGGER.exception(
            "Optionale Design-Modus-Aktion konnte nicht registriert werden; "
            "die Theme-Integration bleibt verfügbar."
        )

    # Browser-side naming is isolated: registration failures cannot break themes.
    try:
        from .extensions.ha_naming import async_setup_ha_naming
        await async_setup_ha_naming(hass, options)
    except Exception:
        _LOGGER.exception(
            "Optionale HA-Namensgebung konnte nicht eingerichtet werden; "
            "die Themes bleiben verfügbar."
        )

    # Shared fonts persist independently of either integration.
    try:
        from .extensions.font_library import async_initialize
        await async_initialize(hass)
    except Exception:
        _LOGGER.exception("Shared font library initialization failed")

    selected = _selected_themes(options)

    _LOGGER.info(
        "Awesome Theme Collection eingerichtet: %s von %s Themes. "
        "Dateien geändert: %s",
        len(selected),
        len(THEMES),
        changed,
    )

    return True


def _remove_managed_assets(
    themes_target: Path,
    wallpaper_target: Path,
    manifest_path: Path,
) -> None:
    """Remove unchanged integration-managed files during uninstall."""
    try:
        manifest = _load_manifest(manifest_path)
    except (OSError, ValueError, TypeError):
        _LOGGER.exception(
            "Die Dateiverwaltung konnte bei der Deinstallation nicht "
            "gelesen werden. Themes und Wallpaper bleiben daher erhalten."
        )
        # The manifest belongs to this integration and must not be left in
        # .storage, even if it is corrupt. Without valid hashes, deleting
        # asset files would not be safe.
        try:
            manifest_path.unlink(missing_ok=True)
        except OSError:
            _LOGGER.exception(
                "Die Manifest-Datei konnte nicht entfernt werden: %s",
                manifest_path,
            )
        return

    for category, target_dir in (
        ("themes", themes_target),
        ("wallpapers", wallpaper_target),
    ):
        for filename, expected_hash in manifest[category].items():
            target = target_dir / filename

            # _load_manifest validates that each entry is a plain filename.
            if not target.exists():
                continue

            if target.is_dir() or not target.is_file():
                _LOGGER.warning(
                    "Verwaltete Datei ist kein reguläres File und wird "
                    "nicht entfernt: %s",
                    target,
                )
                continue

            try:
                if _file_hash(target) != expected_hash:
                    _LOGGER.warning(
                        "Datei wurde manuell verändert und bleibt bei "
                        "der Deinstallation erhalten: %s",
                        target,
                    )
                    continue

                target.unlink()
                _LOGGER.info(
                    "Verwaltete Datei bei der Deinstallation entfernt: %s",
                    target,
                )
            except OSError:
                _LOGGER.exception(
                    "Verwaltete Datei konnte nicht entfernt werden: %s",
                    target,
                )

    try:
        manifest_path.unlink(missing_ok=True)
        _LOGGER.debug("Dateiverwaltung entfernt: %s", manifest_path)
    except OSError:
        _LOGGER.exception(
            "Die Manifest-Datei konnte nicht entfernt werden: %s",
            manifest_path,
        )


async def async_remove_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> None:
    """Remove unchanged files managed by this integration on uninstall."""
    themes_target = Path(hass.config.path("themes"))
    wallpaper_target = Path(hass.config.path("www", "wallpaper"))
    manifest_path = Path(
        hass.config.path(
            ".storage",
            "awesome_theme_collection_manifest.json",
        )
    )

    await hass.async_add_executor_job(
        _remove_managed_assets,
        themes_target,
        wallpaper_target,
        manifest_path,
    )

    try:
        await hass.services.async_call(
            "frontend",
            "reload_themes",
            {},
            blocking=True,
        )
    except HomeAssistantError:
        _LOGGER.exception(
            "Die Integration wurde entfernt, aber die Themes konnten "
            "nicht neu geladen werden."
        )


async def async_unload_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
) -> bool:
    """Unload the integration."""
    from .extensions.frontend_patch import async_disable_patch
    async_disable_patch(hass)
    try:
        from .extensions.rendering_notice import async_disable_notice
        async_disable_notice(hass)
    except Exception:
        _LOGGER.exception("ATC rendering notice removal failed")
    try:
        from .extensions.design_mode import async_unregister_design_mode_action

        async_unregister_design_mode_action(hass)
    except Exception:
        _LOGGER.exception(
            "Optionale Design-Modus-Aktion konnte nicht entfernt werden."
        )
    try:
        from .extensions.ha_naming import async_disable_ha_naming
        async_disable_ha_naming(hass)
    except Exception:
        _LOGGER.exception("Optionale HA-Namensgebung konnte nicht deaktiviert werden.")
    return True
