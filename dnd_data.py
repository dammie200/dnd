ABILITY_NAMES = [
    "Strength",
    "Dexterity",
    "Constitution",
    "Intelligence",
    "Wisdom",
    "Charisma",
]

STANDARD_ARRAY = [15, 14, 13, 12, 10, 8]

CLASS_DATA = {
    "Barbarian": {
        "hit_die": 12,
        "primary": ["Strength"],
        "secondary": ["Constitution"],
        "skills": [
            "Animal Handling",
            "Athletics",
            "Intimidation",
            "Nature",
            "Perception",
            "Survival",
        ],
        "skill_choices": 2,
    },
    "Bard": {
        "hit_die": 8,
        "primary": ["Charisma"],
        "secondary": ["Dexterity"],
        "skills": ABILITY_NAMES
        + ["Acrobatics", "Arcana", "History", "Insight", "Performance"],
        "skill_choices": 3,
    },
    "Cleric": {
        "hit_die": 8,
        "primary": ["Wisdom"],
        "secondary": ["Constitution"],
        "skills": ["History", "Insight", "Medicine", "Persuasion", "Religion"],
        "skill_choices": 2,
    },
    "Druid": {
        "hit_die": 8,
        "primary": ["Wisdom"],
        "secondary": ["Constitution"],
        "skills": ["Arcana", "Animal Handling", "Insight", "Medicine", "Nature", "Perception", "Religion", "Survival"],
        "skill_choices": 2,
    },
    "Fighter": {
        "hit_die": 10,
        "primary": ["Strength", "Dexterity"],
        "secondary": ["Constitution"],
        "skills": ["Acrobatics", "Animal Handling", "Athletics", "History", "Insight", "Intimidation", "Perception", "Survival"],
        "skill_choices": 2,
    },
    "Monk": {
        "hit_die": 10,
        "primary": ["Dexterity", "Wisdom"],
        "secondary": ["Constitution"],
        "skills": ["Acrobatics", "Athletics", "History", "Insight", "Religion", "Stealth"],
        "skill_choices": 2,
    },
    "Paladin": {
        "hit_die": 10,
        "primary": ["Charisma", "Strength"],
        "secondary": ["Constitution"],
        "skills": ["Athletics", "Insight", "Intimidation", "Medicine", "Persuasion", "Religion"],
        "skill_choices": 2,
    },
    "Ranger": {
        "hit_die": 10,
        "primary": ["Dexterity", "Wisdom"],
        "secondary": ["Constitution"],
        "skills": ["Animal Handling", "Athletics", "Insight", "Investigation", "Nature", "Perception", "Stealth", "Survival"],
        "skill_choices": 3,
    },
    "Rogue": {
        "hit_die": 8,
        "primary": ["Dexterity"],
        "secondary": ["Intelligence", "Wisdom"],
        "skills": ["Acrobatics", "Athletics", "Deception", "Insight", "Intimidation", "Investigation", "Perception", "Performance", "Persuasion", "Sleight of Hand", "Stealth"],
        "skill_choices": 4,
    },
    "Sorcerer": {
        "hit_die": 6,
        "primary": ["Charisma"],
        "secondary": ["Constitution"],
        "skills": ["Arcana", "Deception", "Insight", "Intimidation", "Persuasion", "Religion"],
        "skill_choices": 2,
    },
    "Warlock": {
        "hit_die": 8,
        "primary": ["Charisma"],
        "secondary": ["Constitution"],
        "skills": ["Arcana", "Deception", "History", "Intimidation", "Investigation", "Nature", "Religion"],
        "skill_choices": 2,
    },
    "Wizard": {
        "hit_die": 6,
        "primary": ["Intelligence"],
        "secondary": ["Constitution"],
        "skills": ["Arcana", "History", "Insight", "Investigation", "Medicine", "Religion"],
        "skill_choices": 2,
    },
}

SPECIES_DATA = {
    "Human": {
        "ability_flex": 3,
        "languages": ["Common", "Choice"],
        "traits": ["Resourceful", "Skilled"],
    },
    "Dwarf": {
        "ability_flex": 2,
        "languages": ["Common", "Dwarvish"],
        "traits": ["Darkvision", "Dwarven Resilience", "Stonecunning"],
    },
    "Elf": {
        "ability_flex": 2,
        "languages": ["Common", "Elvish"],
        "traits": ["Darkvision", "Keen Senses", "Fey Ancestry"],
    },
    "Halfling": {
        "ability_flex": 2,
        "languages": ["Common", "Halfling"],
        "traits": ["Brave", "Halfling Nimbleness", "Lucky"],
    },
    "Dragonborn": {
        "ability_flex": 2,
        "languages": ["Common", "Draconic"],
        "traits": ["Breath Weapon", "Damage Resistance"],
    },
    "Gnome": {
        "ability_flex": 2,
        "languages": ["Common", "Gnomish"],
        "traits": ["Darkvision", "Gnomish Cunning"],
    },
    "Orc": {
        "ability_flex": 2,
        "languages": ["Common", "Orc"],
        "traits": ["Adrenaline Rush", "Powerful Build"],
    },
    "Tiefling": {
        "ability_flex": 2,
        "languages": ["Common", "Infernal"],
        "traits": ["Darkvision", "Hellish Resistance", "Fiendish Legacy"],
    },
}

BACKGROUND_DATA = {
    "Acolyte": {"skills": ["Insight", "Religion"], "tools": [], "languages": 2},
    "Criminal": {"skills": ["Deception", "Stealth"], "tools": ["Thieves' Tools"], "languages": 0},
    "Entertainer": {"skills": ["Acrobatics", "Performance"], "tools": ["Disguise Kit", "Musical Instrument"], "languages": 0},
    "Noble": {"skills": ["History", "Persuasion"], "tools": [], "languages": 1},
    "Sage": {"skills": ["Arcana", "History"], "tools": [], "languages": 2},
    "Soldier": {"skills": ["Athletics", "Intimidation"], "tools": ["Gaming Set"], "languages": 0},
    "Urchin": {"skills": ["Sleight of Hand", "Stealth"], "tools": ["Disguise Kit", "Thieves' Tools"], "languages": 0},
}

KNOWN_LANGUAGES = sorted({
    lang
    for data in SPECIES_DATA.values()
    for lang in data.get("languages", [])
    if isinstance(lang, str)
}) + ["Choice"]
