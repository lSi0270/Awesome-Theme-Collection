"""Shared persistent webfont library (schema 1)."""
import asyncio
import hashlib
import json
import os
import re
import unicodedata
import shutil
from pathlib import Path
from io import BytesIO
from fontTools.ttLib import TTFont
from homeassistant.components.file_upload import process_uploaded_file
from homeassistant.components.frontend import add_extra_js_url

ROOT = ('www', 'fonts')
MAX_SIZE = 12 * 1024 * 1024


def root(hass):
    return Path(hass.config.path(*ROOT))


def read_library(hass):
    path = root(hass) / 'loader' / 'fonts.json'
    return json.loads(path.read_text('utf-8')) if path.exists() else []


def write_library(hass, entries):
    path = root(hass) / 'loader' / 'fonts.json'
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(entries, ensure_ascii=False), encoding='utf-8')
    os.replace(tmp, path)


def friendly_name(entry, digest, folder):
    family = unicodedata.normalize('NFKD', entry['family']).encode('ascii', 'ignore').decode()
    family = re.sub(r'[^A-Za-z0-9]+', '', family)[:100] or 'Font'
    weight = entry['weight']
    cut = {'100':'Thin','200':'ExtraLight','300':'Light','400':'Regular','500':'Medium','600':'SemiBold','700':'Bold','800':'ExtraBold','900':'Black'}.get(weight, 'Weight' + re.sub(r'[^0-9]+', '-', weight))
    if entry['style'] == 'italic':
        cut = 'Italic' if cut == 'Regular' else cut + 'Italic'
    ext = Path(entry['file']).suffix.lower()
    stem = f'{family}-{cut}'
    name = stem + ext
    index = 0
    while (folder / name).exists():
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest:
            break
        index += 1
        name = f'{stem}-{digest[:12]}' + (f'-{index}' if index > 1 else '') + ext
    return name


def migrate_names(hass):
    folder = root(hass)
    entries = read_library(hass)
    old_files = []
    changed = False
    for entry in entries:
        name = entry['file']
        if not re.fullmatch(r'[a-f0-9]{64}\.(?:woff2?|ttf|otf)', name):
            continue
        source = folder / name
        if not source.is_file():
            continue
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        target = friendly_name(entry, digest, folder)
        if not (folder / target).exists():
            shutil.copyfile(source, folder / target)
        entry.update(file=target, sha256=digest)
        old_files.append(source)
        changed = True
    if changed:
        write_library(hass, entries)
        for source in old_files:
            if not any(e['file'] == source.name for e in entries):
                source.unlink(missing_ok=True)


def initialize(hass):
    folder = root(hass)
    loader = folder / 'loader'
    loader.mkdir(parents=True, exist_ok=True)
    old = Path(hass.config.path('www', 'awesome-fonts'))
    old_index = old / 'fonts.json'
    if not (loader / 'fonts.json').exists():
        entries = []
        if old_index.exists():
            for entry in json.loads(old_index.read_text('utf-8')):
                name = entry['file']
                if Path(name).name != name:
                    raise ValueError('Invalid legacy font path')
                source = old / 'fonts' / name
                digest = hashlib.sha256(source.read_bytes()).hexdigest()
                target = friendly_name(entry, digest, folder)
                if not (folder / target).exists():
                    shutil.copyfile(source, folder / target)
                entries.append(dict(entry, file=target, sha256=digest))
        write_library(hass, entries)
    target = loader / 'font-loader.js'
    source = Path(__file__).with_name('font-loader.js').read_bytes()
    # Preserve unknown or newer shared loaders. The original ACC v4 is identical.
    if not target.exists():
        tmp = target.with_suffix('.tmp')
        tmp.write_bytes(source)
        os.replace(tmp, target)
    migrate_names(hass)
    # Keep legacy files as a rollback backup; never delete unrelated user fonts.


async def async_initialize(hass):
    async with hass.data.setdefault('awesome_fonts_lock', asyncio.Lock()):
        await hass.async_add_executor_job(initialize, hass)
    if not hass.data.get('awesome_fonts_loader_registered'):
        add_extra_js_url(hass, '/local/fonts/loader/font-loader.js?v=4')
        hass.data['awesome_fonts_loader_registered'] = True


def inspect_upload(hass, upload_id):
    with process_uploaded_file(hass, upload_id) as path:
        with path.open('rb') as stream:
            data = stream.read(MAX_SIZE + 1)
    if len(data) > MAX_SIZE:
        raise ValueError('too_large')
    ext = {b'wOF2': 'woff2', b'wOFF': 'woff', b'OTTO': 'otf', b'\x00\x01\x00\x00': 'ttf'}.get(data[:4])
    if not ext:
        raise ValueError('invalid_font')
    try:
        with TTFont(BytesIO(data)) as font:
            family = font['name'].getBestFamilyName()
            if not family or len(family) > 120 or any(ord(c)<32 for c in family):
                raise ValueError('invalid_font')
            os2 = font['OS/2']
            weight = str(max(1, min(1000, os2.usWeightClass)))
            style = 'italic' if os2.fsSelection & 1 else 'normal'
            if 'fvar' in font:
                for axis in font['fvar'].axes:
                    if axis.axisTag == 'wght':
                        weight = f'{axis.minValue:g} {axis.maxValue:g}'
            font.getGlyphOrder()
    except Exception as exc:
        raise ValueError('invalid_font') from exc
    filename = hashlib.sha256(data).hexdigest() + '.' + ext
    return {'family': family, 'weight': weight, 'style': style, 'file': filename}, data


def save_font(hass, entry, data, replace=False):
    entries = read_library(hass)
    same = lambda e: (e['family'].casefold(),e['weight'],e['style']) == (entry['family'].casefold(),entry['weight'],entry['style'])
    if any(map(same, entries)) and not replace:
        return False
    folder = root(hass)
    entry = dict(entry)
    digest = hashlib.sha256(data).hexdigest()
    entry['sha256'] = digest
    entry['file'] = friendly_name(entry, digest, folder)
    (folder / entry['file']).write_bytes(data)
    old = [e for e in entries if same(e)]
    entries = [e for e in entries if not same(e)] + [entry]
    write_library(hass, entries)
    for e in old:
        if not any(x['file']==e['file'] for x in entries):
            (root(hass)/e['file']).unlink(missing_ok=True)
    return True


def delete_font(hass, filename):
    entries = read_library(hass)
    if not any(e['file']==filename for e in entries):
        return
    write_library(hass, [e for e in entries if e['file']!=filename])
    (root(hass)/Path(filename).name).unlink(missing_ok=True)
