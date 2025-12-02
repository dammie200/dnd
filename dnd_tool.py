import argparse

from dnd_core import CharacterBuilder, render_character


def main():
    parser = argparse.ArgumentParser(
        description="Smart helper for building a 2024-style D&D character sheet.",
    )
    parser.add_argument("--name", default="New Hero", help="Character name")
    parser.add_argument("--class", dest="character_class", help="Class name")
    parser.add_argument("--species", help="Species choice")
    parser.add_argument("--background", help="Background choice")
    parser.add_argument("--level", type=int, default=1, help="Character level")
    parser.add_argument(
        "--skills",
        nargs="*",
        help="Optional class skills to lock in (background skills are always included).",
    )
    parser.add_argument(
        "--bonus-languages",
        nargs="*",
        help="Optional bonus languages to add on top of the species defaults.",
    )
    parser.add_argument(
        "--auto-fill",
        action="store_true",
        help="Fill all missing choices with optimized defaults without prompting.",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format",
    )

    args = parser.parse_args()

    builder = CharacterBuilder(auto_fill=args.auto_fill)
    character = builder.build_character(
        name=args.name,
        character_class=args.character_class,
        species=args.species,
        background=args.background,
        level=args.level,
        provided_skills=args.skills,
        bonus_languages=args.bonus_languages,
    )

    output = render_character(character, args.format)
    print(output)


if __name__ == "__main__":
    main()
