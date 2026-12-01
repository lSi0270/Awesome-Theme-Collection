"""Validate and install user-owned wallpaper uploads."""
from io import BytesIO
from pathlib import Path
import os
import re
import tempfile
import unicodedata

from PIL import Image
from homeassistant.components.file_upload import process_uploaded_file

FORMATS = {'JPEG': '.jpg', 'PNG': '.png', 'WEBP': '.webp', 'GIF': '.gif', 'BMP': '.bmp', 'AVIF': '.avif'}
MAX_SIZE = 20 * 1024 * 1024


def inspect_upload(hass, upload_id):
    with process_uploaded_file(hass, upload_id) as path:
        filename = path.name
        with path.open('rb') as stream:
            data = stream.read(MAX_SIZE + 1)
    if len(data) > MAX_SIZE:
        raise ValueError('wallpaper_too_large')
    try:
        with Image.open(BytesIO(data)) as img:
            ext = FORMATS[img.format]
            if img.width * img.height > 40_000_000:
                raise ValueError('wallpaper_too_large')
            img.verify()
        with Image.open(BytesIO(data)) as img:
            img.load()
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError('invalid_wallpaper') from exc
    stem = unicodedata.normalize('NFKD', Path(filename).stem).encode('ascii', 'ignore').decode()
    stem = re.sub(r'[^A-Za-z0-9_-]+', '_', stem).strip('_-')[:100]
    if not stem:
        raise ValueError('invalid_wallpaper_name')
    return stem + ext, data


def save_wallpaper(hass, filename, data, replace=False):
    folder = Path(hass.config.path('www', 'wallpaper'))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / filename
    bundled = Path(__file__).parent.parent / 'assets' / 'wallpaper'
    if target.is_symlink() or any(p.name.casefold() == filename.casefold() for p in bundled.iterdir()):
        raise ValueError('reserved_wallpaper')
    if target.exists() and not replace:
        return False
    fd, temp = tempfile.mkstemp(prefix='.wallpaper-', dir=folder)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
        os.replace(temp, target)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)
    return True


def list_wallpapers(hass):
    """List only user-owned image files, including manual uploads."""
    folder = Path(hass.config.path('www', 'wallpaper'))
    bundled = Path(__file__).parent.parent / 'assets' / 'wallpaper'
    reserved = {path.name.casefold() for path in bundled.iterdir()}
    extensions = set(FORMATS.values()) | {'.jpeg'}
    if not folder.is_dir():
        return []
    return sorted((path.name for path in folder.iterdir()
                   if not path.is_symlink() and path.is_file()
                   and path.suffix.lower() in extensions
                   and path.name.casefold() not in reserved), key=str.casefold)


def delete_wallpaper(hass, filename):
    """Recheck ownership and filename before deleting a user image."""
    if filename not in list_wallpapers(hass):
        raise ValueError('reserved_wallpaper')
    target = Path(hass.config.path('www', 'wallpaper')) / filename
    if target.is_symlink():
        raise ValueError('reserved_wallpaper')
    target.unlink()
