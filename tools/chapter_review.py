"""Export blind and full editorial passes from generated History Teller content."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def cards(level, strings):
    key = level["id"]
    prefix = f"level.{key}."

    def label(name):
        text = strings.get(name)
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Missing text {name}")
        return text.strip()

    def actors(ids):
        return ", ".join(label("char." + x) for x in ids)

    def scene(x):
        return label("scene." + x)

    blind = [label(prefix + field) for field in ("title", "intro", "goal")]
    blind.extend([" / ".join(map(scene, level["scenes"])), actors(level["characters"])])
    answer = blind.copy()
    for i, move in enumerate(level["solution"]):
        if (move["scene"] not in level["scenes"] or
                not set(move["characters"]).issubset(level["characters"])):
            raise ValueError(f"{key} panel {i+1} requires an unavailable card")
        answer.extend([f'{i+1}. {scene(move["scene"])} — {actors(move["characters"])}',
                       label(prefix + f"prompt{i}"), label(f"event.{key}_win{i}")])
    answer.extend(label(prefix + field) for field in ("epilogue", "fact", "source"))
    return blind, answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter")
    parser.add_argument("--languages", nargs="+", required=True)
    parser.add_argument("--content", type=Path, default=ROOT / "Content")
    args = parser.parse_args()
    for name in [args.chapter, *args.languages]:
        if not name.replace("_", "").replace("-", "").isalnum():
            parser.error(f"Invalid name {name}")
    content = args.content
    levels = sorted(map(read, (content / args.chapter / "levels").glob("*.json")),
                    key=lambda level: level["order"])
    if not levels or any(len({l[field] for l in levels}) != len(levels)
                         for field in ("id", "order")):
        parser.error("Empty chapter or duplicate id/order")
    output = {}
    for lang in args.languages:
        strings = read(content / "i18n" / (lang + ".json"))
        blind, full = [], []
        for n, level in enumerate(levels, 1):
            if level["epoch"] != args.chapter or len(level["solution"]) != level["panels"]:
                parser.error(f"Check chapter or panel count for {level['id']}")
            try:
                pair = cards(level, strings)
            except ValueError as exc:
                parser.error(f"{lang}: {exc}")
            for pages, lines in zip((blind, full), pair):
                pages.append(f"#{n} · {level['id']}\n" + "\n".join(lines))
        output[f"blind-{lang}.txt"] = blind
        output[f"full-{lang}.txt"] = full
    folder = ROOT / "dist" / "review" / args.chapter
    folder.mkdir(parents=True, exist_ok=True)
    for name, pages in output.items():
        (folder / name).write_text("\n\n".join(pages) + "\n", encoding="utf-8")
    print(f"{len(levels)} levels, {len(output)} files in {folder}")


if __name__ == "__main__":
    main()
