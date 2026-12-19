#!/usr/bin/env python3
"""Read-only QA of History Teller i18n/*.json. Exit 1 for blockers, 2 for bad input.

Run python3 tools/i18n/audit_release.py dist/chapters-source/i18n --report /tmp/qa.jsonl
Use --langs en ru vi for a partial check. English is always the reference, Russian
keys must match it when included. Sources may retain the original publication
language. Counts, dates and length are editorial warnings, not layout tests.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from contextlib import nullcontext
from pathlib import Path

LANGUAGES = ('en', 'ru', 'vi', 'de', 'es', 'fr', 'it', 'nl', 'pl', 'pt')
FORMAT = re.compile(r'%(?:\d+\$)?(?:\d+)?(?:\.\d+)?(?:ld|lld|[@sdfiu%])|\{[\w.]+\}')
CYRILLIC = re.compile(r'[\u0400-\u052f]')
MODEL_GARBAGE = re.compile(r'<0x[0-9a-fA-F]{2}>|City in New Jersey USA|us_counties[.]kgm|<unk>|>>[a-zA-Z_-]+<<|▁|</?s>|<pad>')
# Greedy decoders can get stuck emitting the same sequence until the length cap.
WORD = re.compile(r"[\w’'-]+")


def repeated(text):
    words = WORD.findall(text.casefold())
    if len(words) < 4 or len(words) - len(set(words)) < 3:
        return False
    # Five single words or four repeated runs with up to eight words per run.
    for width in range(1, min(8, len(words) // 4) + 1):
        run = 0
        for i in range(width, len(words)):
            run = run + 1 if words[i] == words[i - width] else 0
            if run >= max(4, width * 3):
                return True
    return False


DIGIT = re.compile(r'\d')
GROUPING = re.compile(r'(?<=\d)[\u00a0\u202f .,\u2019\'](?=\d{3}(?!\d))')
NEW_LEVEL = re.compile(r'^(?:level|event|scene|char)\.(?:rr|vr|gb|us|ru|it|fr|pl|bz)_')
NARRATIVE = re.compile(r'^(ui\.|event\.|level\.[^.]+\.(?:fact|epilogue|intro|goal|prompt|place|shot))')
# Approximate review limits for modern cards only. Legacy text has different UI.
LIMITS = dict(title=48, goal=100, intro=320, epilogue=78, fact=420, prompt=85,
              place=110, cast=130, shot=100, hint=340, move=65)


def numbers(s):
    return sorted(re.findall(r'\d+', GROUPING.sub('', s)))


def read(path):
    def unique(pairs):
        table = {}
        for key, value in pairs:
            if key in table:
                raise ValueError(f'{path}: duplicate {key}')
            table[key] = value
        return table
    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)
    if not isinstance(data, dict) or not data:
        raise ValueError(f'{path}: expected a nonempty JSON object')
    return data


def issues(lang, reference, table):
    for key in sorted(reference.keys() - table.keys()):
        yield 'error', 'missing', key, ''
    for key in sorted(table.keys() - reference.keys()):
        yield 'error', 'extra', key, ''
    for key, value in table.items():
        if not isinstance(value, str) or not value.strip():
            yield 'error', 'blank', key, ''
            continue
        if '\ufffd' in value or '\0' in value:
            yield 'error', 'corrupt', key, ''
        source = reference.get(key)
        if not isinstance(source, str):
            continue
        # Both clients pass arguments in a fixed order. Do not compare sets.
        if FORMAT.findall(source) != FORMAT.findall(value):
            yield 'error', 'format', key, f'{FORMAT.findall(source)} -> {FORMAT.findall(value)}'
        if key.endswith('.source'):
            continue
        if lang != 'ru' and CYRILLIC.search(value):
            yield 'error', 'cyrillic', key, value[:100]
        if MODEL_GARBAGE.search(value):
            yield 'error', 'model_token', key, value[:100]
        if lang != 'en':
            if len(value) >= 20 and repeated(value) and not repeated(source):
                yield 'error', 'repetition', key, value[:100]
            # Narrow comparisons to narrative text. Short cards can be names and
            # date abbreviations, with a much wider legitimate length ratio.
            if NARRATIVE.match(key) and len(source) >= 65 and len(value) < .57 * len(source):
                yield 'warning', 'short', key, f'{len(source)} -> {len(value)}'
            if len(value) > max(65, 2.5 * len(source)):
                yield 'warning', 'expansion', key, f'{len(source)} -> {len(value)}'
            if (len(source) >= 40 and NARRATIVE.match(key)
                    and source.strip().casefold() == value.strip().casefold()):
                yield 'error', 'english_copy', key, value[:100]
            if DIGIT.search(source) or DIGIT.search(value):
                a, b = numbers(source), numbers(value)
                if a != b:
                    yield 'warning', 'numbers', key, f'{a} -> {b}'
        if NEW_LEVEL.match(key):
            limit = LIMITS.get(key.rsplit('.', 1)[-1].rstrip('0123456789'))
            if limit and len(value) > limit:
                yield 'warning', 'length', key, f'{len(value)} > {limit}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--langs', '--languages', nargs='+', choices=LANGUAGES, default=LANGUAGES)
    parser.add_argument('--report', type=Path, help='optional .jsonl details, one issue per line')
    parser.add_argument('--samples', type=int, default=2, help='examples per issue type')
    args = parser.parse_args()
    if args.report and args.report.suffix != '.jsonl':
        parser.error('Report must be a .jsonl file')
    failed = False
    try:
        en = read(args.folder / 'en.json')
        with (args.report.open('w', encoding='utf-8') if args.report else nullcontext()) as report:
            for lang in dict.fromkeys(('en', *args.langs)):
                table = en if lang == 'en' else read(args.folder / f'{lang}.json')
                counts = Counter()
                for severity, code, key, detail in issues(lang, en, table):
                    counts[severity, code] += 1
                    failed |= severity == 'error'
                    if report:
                        report.write(json.dumps(dict(lang=lang, severity=severity, code=code,
                                                    key=key, detail=detail), ensure_ascii=False) + '\n')
                    if counts[severity, code] <= args.samples:
                        print(lang, severity, code, key, detail)
                stats = ' '.join(f'{s}.{c}={v}' for (s, c), v in sorted(counts.items()))
                print(f'{lang}: {len(table)} keys, {stats or "OK"}', flush=True)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
