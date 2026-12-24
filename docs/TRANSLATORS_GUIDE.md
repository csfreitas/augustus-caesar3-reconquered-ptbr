# Translate a campaign with Claudius

## 1. Start with the campaign manager

Download [Claudius Beta 1 for Windows x64](https://github.com/csfreitas/claudius/releases/tag/v0.1.0-beta.1).
Extract the entire ZIP and open `Claudius.exe`. Check the installation, then locate
your Caesar III data if prompted. Back up existing saves before testing.

1. Get a clean copy of the campaign. For this example, use
   [Reconquered](https://caesar3.heavengames.com/downloads/showfile.php?fileid=2243).
   Choose **Add campaign** and select `Settings.xml` or the `.campaign` file.
2. Select the campaign and choose **New translation**. Enter a locale such as
   `fr` for French. Start with one briefing. Preserve formatting codes and
   message variables. Blank fields fall back to the campaign text.
3. Use **Save ZIP** to keep an editable project or **Save and install** to try
   it. **Continue from ZIP** reopens a project for the same campaign version.
4. Add your own WAV files to the corresponding messages if you have permission
   to share them. Test text, voice and music independently.

These steps also work for other custom campaigns. Each project belongs to a
particular campaign template. Start from that campaign's own text and identifiers.
See the [Claudius translation guide](https://github.com/csfreitas/claudius/blob/main/doc/custom_campaign_localization.md)
for the general workflow.

## 2. Bring an existing XML translation into the editor

Use **Import XML text** and choose the locale's `campaign.xml`. Keep the
`messages` and `empire` directories next to it. The editor imports matching text
only. Attach the recordings separately. Save a new ZIP and reopen it to check it.

Sections 3–8 describe the older source XML format for maintainers. Skip to
[sharing a pack](#9-share-a-manager-zip) when working entirely in the editor.
The PT-BR build script, filename aliases and hashes are specific to Reconquered.

## 3. Create a locale folder

These examples use **`fr` as an example**, not a required language. Replace it
with the locale you actually support. Inside the existing campaign:

```text
Reconquered Campaign/
  Settings.xml                         original; unchanged
  scenario/                            original; unchanged
  localization/
    locales.xml                        optional, shared registry
    fr/
      campaign.xml
      messages/RC01 Ostia.xml
      media/RC01 Ostia.xml              optional speech/music references
      audio/RC01_intro_fr.wav           your own optional narration
      audio/RC01_briefing_fr.wav        your own optional music
      empire/RC01 Ostia.xml             optional imperial display names
```

`fr` works directly when the selected directory is `fr`, or the default game
language is detected as French and no other default mapping applies. For aliases
or an explicit default mapping, merge this entry into `localization/locales.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<locales version="1">
    <locale id="fr" aliases="fr-fr|fr_FR|french" default-for="fr"/>
</locales>
```

**Do not overwrite another pack's `locales.xml`.** Preserve its other entries;
resolve conflicting aliases/defaults with the other pack's author. If no registry
exists, create it using the complete example above. For a regional folder such
as `fr-FR`, change the ID, directory and examples consistently rather than keeping
competing entries.

An explicit language selection tries the directory, its supported normalization,
then matching aliases. With no directory selected, `default-for` uses the detected
base language; without a mapping, the neutral language code is tried. There is no
general regional fallback such as `fr-CA` automatically using `fr`. The `language`
attribute below is descriptive: actual paths and locale resolution select the pack.

## 4. Translate messages

Read the public original message XMLs for the existing UIDs and meaning. Create
`localization/fr/messages/RC01 Ostia.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<localization version="1" language="fr">
    <message uid="intro">
        <title>Première colonie romaine - test FR</title>
        <subtitle>Fondation d'Ostie</subtitle>
        <text>Bienvenue à Ostie. @L Ceci est un test de traduction.</text>
    </message>
</localization>
```

This is a **small authoring example**, not a complete French translation.
`intro` is a real RC01 UID. Add your own translations while keeping every UID
exactly as in the source, including case and spaces. Only `title`, `subtitle`
and `text` belong here. A canonical/editor export with a `<messages>` root is a
different format; do not copy it wholesale as an overlay or modify event triggers.

Omitted or empty fields keep the original text. Duplicate UIDs or malformed XML
can reject the whole overlay. An invalid file already found does not trigger a
retry in another locale folder. Translations are not merged field-by-field
between languages. Inspect the game log when fallback is unexpected.

Write UTF-8 with literal accented characters. The game converts text to its active
encoding: this does **not** add font glyphs or unrestricted Unicode support.
Check large titles and body text. Use explicit opening and closing root tags,
even for an empty overlay.

Preserve markup such as `@H`, `@L`, `@P` and `@G[image.png]`, including the original
image identifiers. Use `@0word` for highlights; a highlighted number needs a space,
such as `@0 32`, not `@032` (a link ID). Avoid accidentally turning translated
word prefixes into control codes.

The current game XML reader does not generally decode entities into display
characters. Do not encode accents as numeric entities. For text containing `&`
or `<`, use CDATA instead of relying on entity decoding:

```xml
<text><![CDATA[Texte de test : A & B. @L Deuxième ligne.]]></text>
```

## 5. Translate campaign and scenario metadata

Create `localization/fr/campaign.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<campaign_localization version="1" language="fr">
    <name>Reconquered - test FR</name>
    <description>Traduction française en cours de validation.</description>
    <mission first-scenario="RC01 Ostia">
        <title>Première colonie romaine</title>
    </mission>
    <scenario file="RC01 Ostia">
        <name>Ostie - test FR</name>
        <description>Établissez votre première colonie.</description>
    </scenario>
</campaign_localization>
```

Add entries for other missions/scenarios. `first-scenario` identifies the actual
first scenario of the mission, not its list position. `file` is the exact scenario
filename stem, without directory or extension. Read these keys from `Settings.xml`;
both `.mapx` and `.svx` are supported. Matching is case-sensitive.
Do not translate these keys or rename maps/the campaign directory. Author, rank,
progression and save identities are not translated by this schema.

## 6. Add narration and music

First make the matching text overlay work. Then create
`localization/fr/media/RC01 Ostia.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<media_localization version="1" language="fr">
    <message uid="intro">
        <speech filename="RC01_intro_fr.wav"/>
        <background_music filename="RC01_briefing_fr.wav"/>
    </message>
</media_localization>
```

Put those files in `localization/fr/audio/`. Use recordings/music you created or
have permission to distribute. Start with ordinary PCM WAV files and test playback
in the target build; changing an extension is not conversion. Keep voice and music
separate so their volume controls remain useful. Check clipping, music masking
speech, pronunciation and correspondence with the translated text.

Use short ASCII filenames with exact matching case. No subdirectories, drive
letters, leading/trailing dots or spaces, Windows reserved names, or
`< > : " / \ | ? *`. Each reference is a filename, not a path.

An event may provide only `<speech .../>`; omit `<background_music>` unless you
intend a specific track. Start with briefing/victory music and test events and
fanfares separately. This format covers **speech and background music**, not
translated images or videos.

Media follows the locale of the **valid message XML actually loaded for the same
scenario**. A media companion alone is insufficient. Keeping a textual entry for
each narrated UID is a useful authoring convention. Missing speech/music falls
back independently to the canonical media. Invalid media XML does not discard
valid translated text. A present but corrupt audio file is not guaranteed to fall
back: listen to the recordings, not just check their names.

## 7. Optional imperial city names

Create `localization/fr/empire/RC01 Ostia.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<empire_localization version="1">
    <city object-id="13" source="Ostia">
        <name>Ostie</name>
    </city>
</empire_localization>
```

This ID/name pair belongs to the supported RC01 baseline. For other cities/maps,
obtain the actual empire object ID and original name from scenario data or the
author. Do not guess from the city's position in a list. Keep `object-id` and
`source` unchanged; translate only `<name>`. A source mismatch keeps the original.
This changes runtime presentation, not trade logic, editor data or serialized
save names. Revalidate the guards when a campaign changes.

## 8. Match Reconquered's scenario filenames

The overlay filename follows the selected scenario in `Settings.xml`, **not** the
name of a source XML ending in `corrected.xml`. In the supported public baseline:

| Source overlay stem | Also required for the selected scenario |
|---|---|
| `RC08 Mediolanum` | `RC08 Mediolanum SAVE` |
| `RC10 Carthago` | `RC10 Carthago SAVE` |
| `RC11 Tarsus` | `RC11 Tarsus SAVE` |
| `RC13 Valentia` | `RC13 Valencia` |
| `RC14 Lutetia` | `RC14 Lutetia SAVE` |
| `RC17 Londinium` | `RC17 Londinium SAVE` |
| `RC19 Lindum` | `RC19 Lindum SAVE` |

Copy your corresponding message/media overlays to the required filenames and
keep them synchronized. Imperial overlays need the six `SAVE` aliases too; RC13's
imperial overlay already uses `Valencia`. Metadata keys also match the actual
scenario. The PT-BR alias generator is hardcoded to its locale: do not run it
unchanged to generate another language's files.

## 9. Share a manager ZIP

Share the ZIP saved by the editor. Keep release notes, checksums and your rights
notice alongside it. The manager expects `pack.xml` at the root and only the
referenced `audio/<sha256>.wav` files. Do not repackage the campaign, original
maps, game assets or saves. Respect the [PT-BR rights notice](../LICENSE-NOTICE.md).

Beta 1 replaces the entire previous pack for a locale. If you offer separate
downloads, make each one self-contained. For example, include the same French
text in both a text-only ZIP and a ZIP with French text and narration.
State the exact campaign version, tested engine, locale and coverage.
A WAV may be up to 96 MiB, with at most 1 GiB of uncompressed audio per ZIP.

## 10. Install, update and remove a pack

Select the matching campaign and use **Install or update ZIP**. Open the ZIP
directly. Set **Text**, **Voice** and **Music** and choose **Apply languages**.
**Follow text** uses the chosen language when that channel is available.
Choose **Original** to keep the campaign's audio. Test the same way after an update.

Select the installed text language and choose **Remove pack** to remove it.
The manager keeps the previous version in the profile history. Keep a separate
copy of your editable ZIP. If the campaign version changed, export a new project
and review the affected messages before publishing another build.

## 11. Validate before sharing

- Parse XML; check exact locale folders, scenario stems, UIDs and aliases. Syntax
  validation alone does not check the game schema, encoding, fonts or rendering.
- Check metadata keys and imperial guards against the exact campaign baseline.
- Check filenames/hashes for all media, and listen to the delivered recordings.
- Check selection, metadata, messages, large/body fonts and language changes.
  Verify fallback with a language for which the pack has no translation.
- Test briefing, events and victory: fanfare before narration, closing during
  fanfare/speech, and no sound leaking after leaving a message.
- Load an existing save in a copied profile. One successful load is not proof for
  all saves. Test folder and `.campaign` separately if both are advertised.
- Test installation/update/removal with another language already present;
  originals, saves and the other locale must remain intact.
- Publish OS, engine release/commit, campaign baseline, tested missions and known
  gaps. Automated checks do not replace full in-game linguistic/audiovisual QA.

If nothing loads, inspect the log for `Loaded custom message localization`,
`Loaded custom message media localization` and `Unable to load ...`. Check the
active user directory, selected campaign and exact `.mapx`/`.svx` filename stem.

### Technical reference

The legacy XML examples refer to engine commit `26e050892`.
The [engine format reference](https://github.com/csfreitas/augustus/blob/26e0508921bcb1c01166fc683a59fb1917fa2426/doc/custom_campaign_localization.md)
contains additional examples and schema details. The [PT-BR coverage report](../TRANSLATION_COVERAGE.md)
and [QA checklist](../COMMUNITY_QA_CHECKLIST.md) illustrate scope/evidence tracking;
they do not validate a newly created translation.
