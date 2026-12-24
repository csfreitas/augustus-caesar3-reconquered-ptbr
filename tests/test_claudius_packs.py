import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import build_claudius_packs as packs


class ClaudiusPackTests(unittest.TestCase):
    def test_only_campaign_name_can_change_in_the_template(self):
        model = b'<project version="1" campaign="Reconquered Campaign"><row /></project>'
        with patch.object(packs, "TEMPLATE_SHA", hashlib.sha256(model).hexdigest()):
            for name in (b"Reconquered Campaign", b"Reconquered Campaign.campaign", b"Test &amp; QA"):
                self.assertEqual(len(packs.read_template(model.replace(b"Reconquered Campaign", name))), 1)
            with self.assertRaises(ValueError):
                packs.read_template(model.replace(b"<row />", b"<row /><row />"))

    def test_release_variants_are_alternatives_with_the_same_text(self):
        version = json.loads((packs.ROOT / "VERSION.json").read_text(encoding="utf-8"))
        self.assertEqual(set(version["pack_variants"]), set(packs.VARIANTS))
        # Plain marker bytes exercise ZIP selection without requiring any recordings.
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for filename in ("line.wav", "track.wav"):
                (folder / filename).write_bytes(filename.encode())
            hashes = {f.name: packs.digest(f) for f in folder.glob("*.wav")}
            texts = {0: "Praça Liberada", 1: "Vinho e Saúde"}
            links = {(0, "speech"): "line.wav", (0, "background_music"): "track.wav",
                     (1, "background_music"): "track.wav"}
            for label, counts in (("texto", (0, 0)), ("texto-vozes", (1, 0)),
                                  ("texto-musicas", (0, 2)), ("completo", (1, 2))):
                with self.subTest(label=label):
                    path = folder / f"{label}.zip"
                    packs.write_pack(path, texts, links, packs.VARIANTS[label], folder, hashes)
                    with ZipFile(path) as archive:
                        pack = ET.fromstring(archive.read("pack.xml"))
                        self.assertEqual(pack.attrib, {"version": "1", "locale": "pt-BR",
                                                       "baseline": packs.BASELINE})
                        self.assertEqual({int(n.get("index")): n.text for n in pack.findall("row")}, texts)
                        refs = pack.findall("audio")
                        channels = [n.get("channel") for n in refs]
                        self.assertEqual((channels.count("speech"), channels.count("background_music")), counts)
                        self.assertEqual(len(archive.namelist()), 1 + sum(bool(n) for n in counts))
                        for item in refs:
                            key = int(item.get("index")), item.get("channel")
                            self.assertEqual(item.get("file"), hashes[links[key]] + ".wav")
                            self.assertEqual(archive.read("audio/" + item.get("file")), links[key].encode())

    def test_wrong_template_leaves_no_artifact(self):
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "model.xml"
            file.write_text("<project/>", encoding="utf-8")
            output = file.parent / "release"
            with self.assertRaises(ValueError):
                packs.build(file, None, output)
            self.assertFalse(output.exists())
