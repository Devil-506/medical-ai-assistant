"""Small hand-written examples for a controlled spelling robustness comparison."""
from search import Search
import json

CASES = [
    ("Où lire le numéro d’inventaire ?", "EQ-01"),
    ("Prochaine maintenance préventive", "EQ-02"),
    ("Comment emprunter du matériel ?", "EQ-03"),
    ("Où archiver le rapport PDF ?", "EQ-04"),
    ("Planning des formations", "EQ-05"),
    ("Comment signaler une panne ?", "EQ-06"),
    ("inventare", "EQ-01"), ("formatons", "EQ-05"),
    ("archivr le raport", "EQ-04"), ("empruntr", "EQ-03"),
    ("Recette de cuisine", None), ("", None), ("Quel est le dosage ?", None),
    ("Météo demain", None),
]


def evaluate(mode):
    search = Search(mode)
    rows = []
    for query, expected in CASES:
        result = search.find(query)
        actual = result["id"] if result else None
        rows.append(dict(query=query, expected=expected, actual=actual, correct=actual==expected))
    return dict(mode=mode, correct=sum(r["correct"] for r in rows), total=len(rows), cases=rows)


if __name__ == "__main__":
    print(json.dumps([evaluate(mode) for mode in ("word", "char_wb")], ensure_ascii=False, indent=2))
