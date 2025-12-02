# D&D 2024 Character Sheet Helper

Deze repository bevat twee manieren om snel een 2024-stijl Dungeons & Dragons-karakterblad te vullen:

1. **CLI-helper** (`dnd_tool.py`): automatiseer of begeleid keuzes via de terminal.
2. **Interactieve web-app** (`web_app.py` + `templates/`): visueel formulier met geldige class/background skill-selecties, taleninputs en live preview.

## Installatie
1. Zorg voor Python 3.10+.
2. Installeer dependencies (voor de web-app):
   ```bash
   pip install -r requirements.txt
   ```

## Web-app gebruiken
Start de server en open de interface (standaard op http://127.0.0.1:5000):
```bash
python web_app.py
```
De pagina toont een visuele builder met:
- Selecties voor class, subclass, species en background.
- Geldige class-skill checkboxes (background skills staan vast; extra keuzes worden begrensd).
- Ability scores via standaard array of eigen rolls; modifiers en berekeningen worden getoond.
- Inputs voor eventuele background-languages en automatische species-talen.
- Keuzes voor startwapens, proficiencies per class/background en species traits.
- Cantrip- en spellselecties per class.
- Live preview met AC, initiative, speed, size, hit points, proficiencies, wapens, cantrips, spells en traits.

## CLI gebruiken
Voer de tool rechtstreeks uit met Python. Voor een snelle, slimme invulling met standaardwaarden kun je `--auto-fill` gebruiken:

```bash
python dnd_tool.py --name "Aric" --class Fighter --species Human --background Soldier --auto-fill
```

Zonder `--auto-fill` vraagt de tool om keuzes wanneer invoer ontbreekt:

```bash
python dnd_tool.py --name "Lyra" --class Bard --species Elf --background Entertainer
```

Je kunt ook JSON-uitvoer krijgen voor verdere verwerking:

```bash
python dnd_tool.py --auto-fill --format json
```

Bonusopties:
- Vergrendel class skills vooraf met `--skills Acrobatics Stealth`.
- Voeg extra background-talen toe met `--bonus-languages Elvish Dwarvish`.
