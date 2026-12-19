"""Check the editorial timeline against the order and copy players actually see."""
import csv
from pathlib import Path

# Short anchors for intentional flashbacks and simultaneous events. Review both
# translations when changing a cue. Years alone miss overlaps across long scenes.
CUES = {
    61: ("вернёмся", "go back"),
    84: ("три года назад", "back three years"),
    94: ("на год назад", "a year earlier"),
    137: ("вернёмся", "still overseas"),
    159: ("за год до", "a year before"),
    172: ("в тот же день", "that same day"),
    173: ("ещё при его отце", "under his father"),
    215: ("ещё до собора", "before the council"),
    234: ("вспомним", "think back"),
}

def check_timeline(levels, catalogs):
    with Path(__file__).with_name("chronology.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert [f"rr_{row['episode']}" for row in rows] == levels, "timeline order"
    previous = None
    reversals = []
    assert len(catalogs) == 2
    for lid, row in zip(levels, rows):
        number = int(row["episode"])
        assert None not in row and row["event"].strip() and row["note"], lid
        if row["year"] == "?":
            assert row["note"] != "-", (lid, "explain undated event")
        else:
            year = int(row["year"])
            assert year != 0, lid
            if previous is not None and year < previous:
                assert number in CUES, (lid, previous, year, "unmarked flashback")
                reversals.append(number)
            previous = year
        if number in CUES:
            assert row["note"] != "-", (lid, "explain overlap")
            for catalog, cue in zip(catalogs, CUES[number]):
                assert cue in catalog[f"level.{lid}.intro"].casefold(), (lid, cue)
    print(len(levels)-1, "transitions, earlier anchor years at", reversals)
