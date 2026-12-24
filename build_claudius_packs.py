#!/usr/bin/env python3
"""Build Reconquered PT-BR ZIPs for the Claudius Beta 1 campaign manager."""

import argparse
import hashlib
import re
from pathlib import Path
import shutil
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import generate_native_media_overlays as media
import generate_scenario_aliases as aliases

ROOT = Path(__file__).resolve().parent
LOCALE = ROOT / "Reconquered Campaign" / "localization" / "pt-BR"
# Beta 1 template with the original folder name, and the manager's baseline.
# Never apply row indexes to a different campaign model.
TEMPLATE_SHA = "3e4ce814e11b953215459fd5958575344ea0625cf904e6b2d4c17598b6a7ed85"
BASELINE = "c8989a9df3ba72991eb07d5b65e8e8887530c6691ee45ac653a13cbb1b205704"
VARIANTS = {
    "texto": (),
    "texto-vozes": ("speech",),
    "texto-musicas": ("background_music",),
    "completo": ("speech", "background_music"),
}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def translations(rows):
    campaign = ET.parse(LOCALE / "campaign.xml").getroot()
    messages, cities, sounds = {}, {}, {}
    for scenario in campaign.findall("scenario"):
        stem = scenario.attrib["file"]
        for kind, items, key in (("messages", messages, "uid"), ("media", sounds, "uid"),
                                 ("empire", cities, "object-id")):
            for node in ET.parse(LOCALE / kind / f"{stem}.xml").getroot():
                items[stem, node.attrib[key]] = node

    texts, links = {}, {}
    for index, row in enumerate(rows):
        kind, stem, key, uid = (row.attrib[k] for k in ("kind", "scenario", "key", "id"))
        if kind == "message":
            node = messages[stem, uid]
            for sound in sounds.pop((stem, uid), ()):
                links[index, sound.tag] = sound.attrib["filename"]
        elif kind == "city":
            node = cities.get((stem, uid))
            if node is None:
                continue
            if node.attrib["source"] != row.findtext("source"):
                raise ValueError(f"Unexpected city in {stem}: {uid}")
        elif kind == "campaign":
            node = campaign
        else:
            attr = "first-scenario" if kind == "mission" else "file"
            node = next(n for n in campaign.findall(kind) if n.attrib[attr] == stem)
        text = node.findtext(key, "").strip()
        if not text or "]]>" in text:
            raise ValueError(f"Invalid text at row {index}")
        texts[index] = text

    counts = tuple(sum(channel == c for _, channel in links) for c in VARIANTS["completo"])
    if sounds or len(texts) != 709 or len(links) != 237 or counts != (197, 40):
        raise ValueError("Incomplete Reconquered localization")
    return texts, links


def audio_hashes(folder, names):
    plan = media.load_json(media.SPEECH_PLAN_PATH)
    tracks = [line for m in plan["missions"] for line in m["speech"]]
    tracks += media.load_json(media.MUSIC_PLAN_PATH)["assets"]
    hashes = {track["file"]: track["sha256"].lower() for track in tracks}
    if names != set(hashes) or len(set(hashes.values())) != 207:
        raise ValueError("Audio inventory differs from the approved plans")
    for name, expected in hashes.items():
        if not media.is_simple_filename(name) or digest(folder / name) != expected:
            raise ValueError(f"Unexpected recording: {name}")
    return hashes


def entry(name):
    info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    info.compress_type = ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    return info


def write_pack(path, texts, links, channels, audio, hashes):
    pack = ET.Element("pack", version="1", locale="pt-BR", baseline=BASELINE)
    included = {}
    for index, text in texts.items():
        ET.SubElement(pack, "row", index=str(index)).text = text
        for channel in channels:
            name = links.get((index, channel))
            if not name:
                continue
            filename = hashes[name] + ".wav"
            ET.SubElement(pack, "audio", index=str(index), channel=channel, file=filename)
            included[filename] = name
    with ZipFile(path, "x") as archive:
        archive.writestr(entry("pack.xml"), ET.tostring(pack, encoding="utf-8"))
        for filename, name in sorted(included.items()):
            with (audio / name).open("rb") as source, archive.open(entry("audio/" + filename), "w") as out:
                shutil.copyfileobj(source, out, length=1024 * 1024)


def read_template(raw):
    # A folder, a renamed copy and a .campaign share the same row indexes.
    normalized = re.sub(rb'<project version="1" campaign="[^"]*">',
                        b'<project version="1" campaign="Reconquered Campaign">', raw, count=1)
    if hashlib.sha256(normalized).hexdigest() != TEMPLATE_SHA:
        raise ValueError("Use the Beta 1 template for the public Reconquered campaign (fileid=2243)")
    return ET.fromstring(normalized)


def build(template, audio, output):
    rows = read_template(template.read_bytes())
    media.generate(check=True)
    aliases.generate(check=True)
    texts, links = translations(rows)
    hashes = audio_hashes(audio, set(links.values())) if audio else {}
    version = media.load_json(ROOT / "VERSION.json")["version"]
    if output.exists():
        raise FileExistsError(f"Choose a new output directory: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        stage = Path(tmp) / "packs"
        stage.mkdir()
        checksums = []
        for label, channels in VARIANTS.items():
            if channels and not audio:
                continue
            path = stage / f"Reconquered-PTBR-v{version}-{label}.zip"
            write_pack(path, texts, links, channels, audio, hashes)
            checksums.append(f"{digest(path)}  {path.name}\n")
            print(path.name, path.stat().st_size, flush=True)
        (stage / "SHA256SUMS.txt").write_text("".join(checksums), encoding="ascii", newline="\n")
        stage.rename(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", type=Path, required=True, help="Unmodified Beta 1 campaign template")
    parser.add_argument("--audio", type=Path, help="Directory with the 207 original PT-BR WAVs. Omit for text only.")
    parser.add_argument("--output", type=Path, required=True, help="New directory for the release files")
    args = parser.parse_args()
    build(args.template, args.audio, args.output)
