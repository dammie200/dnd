import json
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional

from dnd_data import ABILITY_NAMES, STANDARD_ARRAY, CLASS_DATA, SPECIES_DATA, BACKGROUND_DATA


@dataclass
class Character:
    name: str
    character_class: str
    species: str
    background: str
    level: int = 1
    skills: List[str] = field(default_factory=list)
    abilities: Dict[str, int] = field(default_factory=dict)
    languages: List[str] = field(default_factory=list)
    tools: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, object]:
        return asdict(self)


class CharacterBuilder:
    def __init__(self, auto_fill: bool = False):
        self.auto_fill = auto_fill

    def build_character(
        self,
        name: str,
        character_class: Optional[str],
        species: Optional[str],
        background: Optional[str],
        level: int,
        provided_skills: Optional[List[str]] = None,
        bonus_languages: Optional[List[str]] = None,
    ) -> Character:
        cls_name = self._resolve_choice("class", CLASS_DATA, character_class)
        species_name = self._resolve_choice("species", SPECIES_DATA, species)
        background_name = self._resolve_choice("background", BACKGROUND_DATA, background)

        abilities = self._assign_abilities(cls_name)
        skills = self._pick_skills(cls_name, background_name, provided_skills)
        languages = self._collect_languages(species_name, background_name, bonus_languages)
        tools = list(BACKGROUND_DATA[background_name].get("tools", []))

        return Character(
            name=name,
            character_class=cls_name,
            species=species_name,
            background=background_name,
            level=level,
            skills=skills,
            abilities=abilities,
            languages=languages,
            tools=tools,
        )

    def _resolve_choice(self, label: str, options: Dict[str, object], value: Optional[str]) -> str:
        if value and value in options:
            return value
        if not self.auto_fill:
            print(f"Available {label} options: {', '.join(sorted(options))}")
            while True:
                user_choice = input(f"Select a {label}: ")
                if user_choice in options:
                    return user_choice
                print(f"{user_choice} is not a valid {label} choice.")
        fallback = sorted(options)[0]
        print(f"Auto-selecting {label}: {fallback}")
        return fallback

    def _assign_abilities(self, cls_name: str) -> Dict[str, int]:
        primary = CLASS_DATA[cls_name]["primary"]
        secondary = CLASS_DATA[cls_name]["secondary"]
        scores = sorted(STANDARD_ARRAY, reverse=True)
        abilities: Dict[str, int] = {}
        preference = primary + [s for s in secondary if s not in primary]
        remaining = [a for a in ABILITY_NAMES if a not in preference]
        ordered = preference + remaining
        for ability, score in zip(ordered, scores + [8] * (len(ordered) - len(scores))):
            abilities[ability] = score
        return abilities

    def _pick_skills(
        self, cls_name: str, background_name: str, provided_skills: Optional[List[str]]
    ) -> List[str]:
        class_info = CLASS_DATA[cls_name]
        allowed_skills: List[str] = class_info["skills"]  # type: ignore[index]
        num_choices: int = class_info["skill_choices"]  # type: ignore[assignment]
        background_skills = BACKGROUND_DATA[background_name]["skills"]  # type: ignore[index]

        chosen = set(background_skills)
        if provided_skills:
            for skill in provided_skills:
                if len(chosen) >= len(background_skills) + num_choices:
                    break
                if skill not in allowed_skills:
                    continue
                if skill in chosen:
                    continue
                chosen.add(skill)
        elif not self.auto_fill:
            print(f"Background grants: {', '.join(background_skills)}")
            print(
                f"Pick {num_choices} class skills (cannot duplicate background). Allowed: {', '.join(allowed_skills)}"
            )
            while len(chosen) < len(background_skills) + num_choices:
                skill = input("Choose a skill: ")
                if skill not in allowed_skills:
                    print("Skill not permitted by class.")
                    continue
                if skill in chosen:
                    print("Skill already selected.")
                    continue
                chosen.add(skill)
        if len(chosen) < len(background_skills) + num_choices:
            for skill in allowed_skills:
                if len(chosen) >= len(background_skills) + num_choices:
                    break
                if skill in chosen:
                    continue
                chosen.add(skill)
        return sorted(chosen)

    def _collect_languages(
        self, species_name: str, background_name: str, bonus_languages: Optional[List[str]]
    ) -> List[str]:
        languages: List[str] = []
        species_data = SPECIES_DATA[species_name]
        languages.extend(species_data.get("languages", []))

        background_data = BACKGROUND_DATA[background_name]
        remaining = background_data.get("languages", 0)
        if remaining:
            provided = bonus_languages or []
            for lang in provided:
                if len(languages) >= len(species_data.get("languages", [])) + remaining:
                    break
                if lang not in languages:
                    languages.append(lang)
            while len(languages) < len(species_data.get("languages", [])) + remaining:
                choice_label = f"Choice {len(languages) - len(species_data.get('languages', [])) + 1}"
                languages.append("Choice" if self.auto_fill else input(f"Choose bonus language {choice_label}: "))
        return languages


def render_character(character: Character, output_format: str) -> str:
    if output_format == "json":
        return json.dumps(character.to_dict(), indent=2)
    lines = [
        f"Name: {character.name}",
        f"Class: {character.character_class} (Level {character.level})",
        f"Species: {character.species}",
        f"Background: {character.background}",
        "",
        "Abilities:",
    ]
    for ability in ABILITY_NAMES:
        score = character.abilities.get(ability, 10)
        lines.append(f"  {ability}: {score}")
    lines.append("")
    lines.append("Skills:")
    for skill in character.skills:
        lines.append(f"  - {skill}")
    lines.append("")
    lines.append("Languages:")
    for language in character.languages:
        lines.append(f"  - {language}")
    if character.tools:
        lines.append("")
        lines.append("Tools:")
        for tool in character.tools:
            lines.append(f"  - {tool}")
    return "\n".join(lines)
