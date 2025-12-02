import json
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Sequence

from dnd_data import (
    ABILITY_NAMES,
    STANDARD_ARRAY,
    BACKGROUND_DATA,
    CANTRIPS,
    CLASS_DATA,
    SPECIES_DATA,
    SPELLS,
)


@dataclass
class Character:
    name: str
    character_class: str
    subclass: str
    species: str
    background: str
    level: int = 1
    skills: List[str] = field(default_factory=list)
    abilities: Dict[str, int] = field(default_factory=dict)
    ability_modifiers: Dict[str, int] = field(default_factory=dict)
    ability_breakdown: List[str] = field(default_factory=list)
    languages: List[str] = field(default_factory=list)
    tools: List[str] = field(default_factory=list)
    proficiency_bonus: int = 2
    initiative: int = 0
    speed: int = 0
    size: str = "Medium"
    armor_class: int = 10
    hit_points: int = 0
    proficiencies: Dict[str, List[str]] = field(default_factory=dict)
    weapons: List[str] = field(default_factory=list)
    cantrips: List[str] = field(default_factory=list)
    spells: List[str] = field(default_factory=list)
    traits: List[str] = field(default_factory=list)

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
        ability_scores: Optional[Dict[str, int] | Sequence[int]] = None,
        subclass: Optional[str] = None,
        weapons: Optional[List[str]] = None,
        cantrips: Optional[List[str]] = None,
        spells: Optional[List[str]] = None,
    ) -> Character:
        cls_name = self._resolve_choice("class", CLASS_DATA, character_class)
        subclass_name = self._resolve_subclass(cls_name, subclass)
        species_name = self._resolve_choice("species", SPECIES_DATA, species)
        background_name = self._resolve_choice("background", BACKGROUND_DATA, background)

        abilities = self._prepare_abilities(cls_name, ability_scores)
        ability_modifiers = {key: self._modifier(score) for key, score in abilities.items()}
        ability_breakdown = [
            f"{ability}: {score} ⇒ floor(({score} - 10) / 2) = {ability_modifiers[ability]}"
            for ability, score in abilities.items()
        ]
        skills = self._pick_skills(cls_name, background_name, provided_skills)
        languages = self._collect_languages(species_name, background_name, bonus_languages)
        tools = list(BACKGROUND_DATA[background_name].get("tools", []))
        proficiencies = self._collect_proficiencies(cls_name, tools)
        chosen_weapons = self._choose_from_options(
            CLASS_DATA[cls_name].get("weapon_options", []),
            weapons,
            max(1, min(2, len(CLASS_DATA[cls_name].get("weapon_options", [])))),
        )
        chosen_cantrips = self._pick_magic(
            source=CANTRIPS.get(cls_name, []),
            requested=cantrips,
            count=CLASS_DATA[cls_name].get("cantrip_choices", 0),
        )
        chosen_spells = self._pick_magic(
            source=SPELLS.get(cls_name, []),
            requested=spells,
            count=CLASS_DATA[cls_name].get("spell_choices", 0),
        )

        proficiency_bonus = 2 + (max(1, level) - 1) // 4
        con_mod = ability_modifiers.get("Constitution", 0)
        dex_mod = ability_modifiers.get("Dexterity", 0)
        hit_die = CLASS_DATA[cls_name]["hit_die"]
        hit_points = max(1, hit_die + con_mod * level)
        armor_class = max(10 + dex_mod, 10)
        speed = SPECIES_DATA[species_name].get("speed", 30)
        size = SPECIES_DATA[species_name].get("size", "Medium")

        return Character(
            name=name,
            character_class=cls_name,
            subclass=subclass_name,
            species=species_name,
            background=background_name,
            level=level,
            skills=skills,
            abilities=abilities,
            ability_modifiers=ability_modifiers,
            ability_breakdown=ability_breakdown,
            languages=languages,
            tools=tools,
            proficiency_bonus=proficiency_bonus,
            initiative=dex_mod,
            speed=speed,
            size=size,
            armor_class=armor_class,
            hit_points=hit_points,
            proficiencies=proficiencies,
            weapons=chosen_weapons,
            cantrips=chosen_cantrips,
            spells=chosen_spells,
            traits=list(SPECIES_DATA[species_name].get("traits", [])),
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

    def _prepare_abilities(
        self, cls_name: str, ability_scores: Optional[Dict[str, int] | Sequence[int]]
    ) -> Dict[str, int]:
        if isinstance(ability_scores, dict):
            normalized = {k.title(): int(v) for k, v in ability_scores.items() if k.title() in ABILITY_NAMES}
            if normalized:
                return self._fill_missing_scores(normalized)
        if isinstance(ability_scores, Sequence) and not isinstance(ability_scores, (str, bytes)):
            ability_list = list(ability_scores)[:6]
            if ability_list:
                mapping = {name: int(score) for name, score in zip(ABILITY_NAMES, ability_list)}
                return self._fill_missing_scores(mapping)

        primary = CLASS_DATA[cls_name]["primary"]
        secondary = CLASS_DATA[cls_name]["secondary"]
        scores = sorted(STANDARD_ARRAY, reverse=True)
        abilities: Dict[str, int] = {}
        preference = primary + [s for s in secondary if s not in primary]
        remaining = [a for a in ABILITY_NAMES if a not in preference]
        ordered = preference + remaining
        for ability, score in zip(ordered, scores + [8] * (len(ordered) - len(scores))):
            abilities[ability] = score
        return self._fill_missing_scores(abilities)

    def _fill_missing_scores(self, scores: Dict[str, int]) -> Dict[str, int]:
        completed = {name: int(scores.get(name, 10)) for name in ABILITY_NAMES}
        return completed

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

    def _collect_proficiencies(self, cls_name: str, background_tools: List[str]) -> Dict[str, List[str]]:
        class_data = CLASS_DATA[cls_name]
        return {
            "armor": list(class_data.get("armor_proficiencies", [])),
            "weapons": list(class_data.get("weapon_proficiencies", [])),
            "tools": sorted(set(background_tools + class_data.get("tool_proficiencies", []))),
        }

    def _choose_from_options(
        self, options: List[str], requested: Optional[List[str]], count: int
    ) -> List[str]:
        if requested:
            picks = [item for item in requested if item in options]
            if len(picks) >= count:
                return picks[:count]
        chosen: List[str] = []
        for option in options:
            if len(chosen) >= count:
                break
            chosen.append(option)
        return chosen

    def _pick_magic(self, source: List[str], requested: Optional[List[str]], count: int) -> List[str]:
        if count <= 0:
            return []
        selected: List[str] = []
        if requested:
            for spell in requested:
                if spell in source and spell not in selected:
                    selected.append(spell)
                if len(selected) >= count:
                    return selected
        for spell in source:
            if len(selected) >= count:
                break
            if spell not in selected:
                selected.append(spell)
        return selected

    def _resolve_subclass(self, cls_name: str, requested: Optional[str]) -> str:
        available = CLASS_DATA[cls_name].get("subclasses", [])
        if requested and requested in available:
            return requested
        if not available:
            return ""
        if not self.auto_fill:
            print(f"Available subclasses for {cls_name}: {', '.join(available)}")
            while True:
                choice = input("Select a subclass: ")
                if choice in available:
                    return choice
                print("Not a valid subclass choice.")
        return available[0]

    def _modifier(self, score: int) -> int:
        return (int(score) - 10) // 2


def render_character(character: Character, output_format: str) -> str:
    if output_format == "json":
        return json.dumps(character.to_dict(), indent=2)
    lines = [
        f"Name: {character.name}",
        f"Class: {character.character_class} ({character.subclass}) (Level {character.level})",
        f"Species: {character.species}",
        f"Background: {character.background}",
        f"Size: {character.size} | Speed: {character.speed} ft | Initiative: {character.initiative:+d}",
        f"Armor Class: {character.armor_class} | Hit Points: {character.hit_points}",
        f"Proficiency Bonus: +{character.proficiency_bonus}",
        "",
        "Abilities:",
    ]
    for ability in ABILITY_NAMES:
        score = character.abilities.get(ability, 10)
        mod = character.ability_modifiers.get(ability, 0)
        lines.append(f"  {ability}: {score} (mod {mod:+d})")
    lines.append("")
    lines.append("Ability math:")
    for detail in character.ability_breakdown:
        lines.append(f"  {detail}")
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
    if character.proficiencies:
        lines.append("")
        lines.append("Proficiencies:")
        for category, entries in character.proficiencies.items():
            pretty = ", ".join(entries) if entries else "-"
            lines.append(f"  {category.title()}: {pretty}")
    if character.weapons:
        lines.append("")
        lines.append("Weapons:")
        for weapon in character.weapons:
            lines.append(f"  - {weapon}")
    if character.cantrips:
        lines.append("")
        lines.append("Cantrips:")
        for cantrip in character.cantrips:
            lines.append(f"  - {cantrip}")
    if character.spells:
        lines.append("")
        lines.append("Spells:")
        for spell in character.spells:
            lines.append(f"  - {spell}")
    if character.traits:
        lines.append("")
        lines.append("Traits:")
        for trait in character.traits:
            lines.append(f"  - {trait}")
    return "\n".join(lines)
