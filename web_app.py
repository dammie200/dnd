from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from flask import Flask, jsonify, render_template, request

from dnd_core import CharacterBuilder
from dnd_data import ABILITY_NAMES, BACKGROUND_DATA, CLASS_DATA, KNOWN_LANGUAGES, SPECIES_DATA, STANDARD_ARRAY

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/options")
def options():
    return jsonify(
        {
            "abilities": ABILITY_NAMES,
            "standardArray": STANDARD_ARRAY,
            "classes": CLASS_DATA,
            "species": SPECIES_DATA,
            "backgrounds": BACKGROUND_DATA,
            "languages": KNOWN_LANGUAGES,
        }
    )


@app.route("/api/build", methods=["POST"])
def build_character():
    payload: Dict[str, object] = request.get_json(force=True)
    builder = CharacterBuilder(auto_fill=bool(payload.get("autoFill", True)))
    character = builder.build_character(
        name=str(payload.get("name", "New Hero")),
        character_class=_get_optional_str(payload, "characterClass"),
        species=_get_optional_str(payload, "species"),
        background=_get_optional_str(payload, "background"),
        level=int(payload.get("level", 1)),
        provided_skills=_get_optional_list(payload, "skills"),
        bonus_languages=_get_optional_list(payload, "bonusLanguages"),
    )
    return jsonify(character.to_dict())


def _get_optional_str(data: Dict[str, object], key: str) -> Optional[str]:
    value = data.get(key)
    return str(value) if value else None


def _get_optional_list(data: Dict[str, object], key: str) -> Optional[List[str]]:
    value = data.get(key)
    if value is None:
        return None
    if isinstance(value, list):
        return [str(item) for item in value]
    return [str(value)]


if __name__ == "__main__":
    template_path = Path(__file__).parent / "templates"
    app.run(debug=True, extra_files=[str(template_path)])
